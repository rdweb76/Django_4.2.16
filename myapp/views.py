from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Student_data

# Create your views here.
def home(request):
    return render(request, 'index.html')

def contact(request):
    if request.method == "POST":
        student_name = request.POST.get('name')
        student_country = request.POST.get('Country')
        if student_country:
            Student_data.objects.create(
                Country=student_country,
                Name=student_name,
            )
            messages.success(request, 'name save ho gaya hai')
        
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def content(request):
    Data = Student_data.objects.all()
    return render(request , 'content.html' , {'show_data': Data })

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username} You can now login.')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'signup.html', {'form': form})