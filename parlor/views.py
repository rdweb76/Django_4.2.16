import base64
import json
import requests
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .forms import GalleryImageForm
from .models import GalleryImage


# 1. मुख्य वेबसाइट पेज (कैटगरी और गैलरी के साथ)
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


# 2. बुकिंग पेज
def book_view(request):
  if request.method == 'POST':
    # यहाँ बुकिंग डेटा सेव करने का लॉजिक लिख सकते हैं
    return render(request, 'parlor/book_success.html')
  return render(request, 'parlor/book.html')


# 3. कस्टम लॉगिन पेज (एडमिन के लिए)
def admin_login_view(request):
  if request.method == 'POST':
    u_name = request.POST.get('username')
    u_pass = request.POST.get('password')
    user = authenticate(request, username=u_name, password=u_pass)
    if user is not None and user.is_staff:
      login(request, user)
      # यहाँ सीधा पक्का पाथ दे दिया है ताकि कोई गलती न हो
      return redirect('/parlor/upload/')
    else:
      error = 'गलत यूजरनेम या पासवर्ड, या आप एडमिन नहीं हैं!'
      return render(request, 'parlor/login.html', {'error': error})
  return render(request, 'parlor/login.html')

# 4. सुरक्षित फोटो अपलोड पेज (Google Drive API इंटीग्रेशन के साथ)
@login_required(login_url='admin_login')
def upload_image_view(request):
  if request.method == 'POST':
    form = GalleryImageForm(request.POST, request.FILES)
    if form.is_valid():
      title = form.cleaned_data['title']
      category = form.cleaned_data['category']
      address = form.cleaned_data['address']
      uploaded_file = request.FILES['image_file']

      # फाइल को base64 में बदलना ताकि Google Apps Script पढ़ सके
      file_content = base64.b64encode(uploaded_file.read()).decode('utf-8')
      payload = {
          'fileName': uploaded_file.name,
          'mimeType': uploaded_file.content_type,
          'fileData': file_content,
          'category': category,
      }

      # यहाँ अपना Google Apps Script वाला Web App URL डालें
      script_url = 'https://script.google.com/macros/s/AKfycbwEkg3suGSECKezqgO_6j1P4pgzZn7tMNyqVvYQQjsqfFe7DZ5aA_ge4UoB0E1KXF64qQ/exec'

      try:
        response = requests.post(script_url, json=payload)
        result = response.json()

        if result.get('status') == 'success':
          image_url = result.get('url')
          GalleryImage.objects.create(
              title=title,
              image_url=image_url,
              category=category,
              address=address,
          )
          return redirect('home')  # अपलोड होने के बाद होमपेज पर भेज देगा
      except Exception as e:
        print('Error:', str(e))
  else:
    form = GalleryImageForm()

  return render(request, 'parlor/upload.html', {'form': form})