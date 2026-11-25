
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='parlor_home'),

    path('album/<int:album_id>/', views.album_detail_view, name='album_detail'),

    path('book/', views.book_view, name='book'),

    path('admin-login/', views.admin_login_view, name='admin_login'),

    path('admin-logout/', views.admin_logout_view, name='admin_logout'),

    path('upload/', views.upload_image_view, name='upload_image'),
]
