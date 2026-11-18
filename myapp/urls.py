from django.urls import path
from . import views
from django.contrib.auth import views as auth_views  # इसे इम्पोर्ट करें

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact , name='contact'),
    path('service/' , views.service , name='service'),
    path('about/', views.about, name='about'),
    path('signup/', views.signup_view, name='signup'),
    path('content/' , views.content , name='content'),
    
    # यहाँ लॉगिन का यूआरएल जोड़ें
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]