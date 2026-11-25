
import base64
import requests

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.shortcuts import redirect, render, get_object_or_404

from .models import Album, GalleryImage
from .forms import GalleryImageForm, AlbumForm


# 1. Main Website Home Page
def home_view(request):

    albums = Album.objects.prefetch_related('images').all().order_by('-created_at')

    category = request.GET.get('category')

    if category:
        albums = albums.filter(
            images__category__iexact=category
        ).distinct()

    context = {
        'albums': albums,
        'selected_category': category,
    }

    return render(request, 'parlor/index.html', context)


# 2. Album Detail Page
def album_detail_view(request, album_id):

    album = get_object_or_404(Album, id=album_id)

    images = album.images.all().order_by('-uploaded_at')

    context = {
        'album': album,
        'images': images,
    }

    return render(request, 'parlor/album_detail.html', context)


# 3. Booking Page
def book_view(request):

    if request.method == 'POST':
        return render(request, 'parlor/book_success.html')

    return render(request, 'parlor/book.html')


# 4. Admin Login Page
def admin_login_view(request):

    if request.user.is_authenticated and request.user.is_staff:
        return redirect('upload_image')

    if request.method == 'POST':

        u_name = request.POST.get('username')
        u_pass = request.POST.get('password')

        user = authenticate(
            request,
            username=u_name,
            password=u_pass
        )

        if user is not None and user.is_staff:

            login(request, user)

            messages.success(request, 'Login successful!')

            return redirect('upload_image')

        else:

            error = 'Invalid username or password, or you are not an admin!'

            return render(
                request,
                'parlor/login.html',
                {'error': error}
            )

    return render(request, 'parlor/login.html')


# 5. Admin Logout
@require_POST
def admin_logout_view(request):

    logout(request)

    messages.success(request, 'You have been logged out successfully.')

    return redirect('admin_login')


# 6. Photo Upload and Album Management
@staff_member_required(login_url='admin_login')
def upload_image_view(request):

    album_form = AlbumForm()
    form = GalleryImageForm()

    if request.method == 'POST' and 'upload_photo' in request.POST:

        album_id = request.POST.get('album')

        # Existing Album or New Album
        if album_id:
            album = get_object_or_404(Album, id=album_id)
            album_form = AlbumForm(request.POST, instance=album)
        else:
            album = None
            album_form = AlbumForm(request.POST)

        form = GalleryImageForm(request.POST, request.FILES)

        if form.is_valid() and album_form.is_valid():

            uploaded_file = request.FILES['image_file']

            file_content = base64.b64encode(
                uploaded_file.read()
            ).decode('utf-8')

            payload = {
                'fileName': uploaded_file.name,
                'mimeType': uploaded_file.content_type,
                'fileData': file_content,
                'category': album_form.cleaned_data['category'],
            }

            script_url = 'https://script.google.com/macros/s/AKfycbwEkg3suGSECKezqgO_6j1P4pgzZn7tMNyqVvYQQjsqfFe7DZ5aA_ge4UoB0E1KXF64qQ/exec'

            try:

                response = requests.post(
                    script_url,
                    json=payload,
                    timeout=(30, 300)
                )

                response.raise_for_status()

                result = response.json()

                if result.get('status') == 'success':

                    # Save New Album or Update Existing Album
                    saved_album = album_form.save()

                    # Save Photo Details
                    image = form.save(commit=False)

                    image.album = saved_album
                    image.image_url = result.get('url')
                    image.category = saved_album.category

                    image.save()

                    messages.success(
                        request,
                        'Album details saved and photo uploaded successfully!'
                    )

                    return redirect('upload_image')

                else:

                    messages.error(
                        request,
                        'Google Drive upload failed!'
                    )

            except Exception as e:

                print('Upload Error:', str(e))

                messages.error(
                    request,
                    'Something went wrong while uploading the photo.'
                )

    context = {
        'form': form,
        'album_form': album_form,
        'albums': Album.objects.all().order_by('-created_at'),
    }

    return render(
        request,
        'parlor/upload.html',
        context
    )
