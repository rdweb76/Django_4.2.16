from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('book/', views.book_view, name='book'),
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('upload/', views.upload_image_view, name='upload_image'),
]