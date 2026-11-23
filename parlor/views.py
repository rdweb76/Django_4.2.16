
import base64
import requests

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.shortcuts import redirect, render

from .forms import GalleryImageForm
from .models import GalleryImage


# 1. Main Website Home Page
def home_view(request):
    images = GalleryImage.objects.all().order_by('-uploaded_at')

    category = request.GET.get('category')

    if category:
        images = images.filter(category__iexact=category)

    context = {
        'images': images,
        'selected_category': category,
    }

    return render(request, 'parlor/index.html', context)


# 2. Booking Page
def book_view(request):
    if request.method == 'POST':
        return render(request, 'parlor/book_success.html')

    return render(request, 'parlor/book.html')


# 3. Admin Login Page
def admin_login_view(request):

    # Already logged-in admin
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


# 4. Admin Logout
@require_POST
def admin_logout_view(request):

    logout(request)

    messages.success(request, 'You have been logged out successfully.')

    return redirect('admin_login')


# 5. Secure Photo Upload Page
@staff_member_required(login_url='admin_login')
def upload_image_view(request):

    if request.method == 'POST':

        form = GalleryImageForm(request.POST, request.FILES)

        if form.is_valid():

            title = form.cleaned_data['title']
            category = form.cleaned_data['category']
            address = form.cleaned_data['address']

            uploaded_file = request.FILES['image_file']

            # Convert image into Base64
            file_content = base64.b64encode(
                uploaded_file.read()
            ).decode('utf-8')
            print("Image size:", len(file_content) / (1024 * 1024), "MB")

            payload = {
                'fileName': uploaded_file.name,
                'mimeType': uploaded_file.content_type,
                'fileData': file_content,
                'category': category,
            }

            # Google Apps Script Web App URL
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

                    image_url = result.get('url')

                    GalleryImage.objects.create(
                        title=title,
                        image_url=image_url,
                        category=category,
                        address=address,
                    )

                    messages.success(
                        request,
                        'Photo uploaded successfully!'
                    )

                    # Stay on Upload Page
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

    else:

        form = GalleryImageForm()

    return render(
        request,
        'parlor/upload.html',
        {'form': form}
    )
