
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='portfolio_home'),
    path('portfolio-login/', views.portfolio_login, name='portfolio_login'),
    path('portfolio-logout/', views.portfolio_logout, name='portfolio_logout'),
    path('portfolio-skills/', views.portfolio_skills, name='portfolio_skills'),
    path('portfolio-skill-delete/<int:skill_id>/', views.portfolio_skill_delete, name='portfolio_skill_delete'),
    path('portfolio-projects/', views.portfolio_projects, name='portfolio_projects'),
    path('portfolio-project-delete/<int:project_id>/', views.portfolio_project_delete, name='portfolio_project_delete'),
    path('contact/', views.contact, name='portfolio_contact'),
]
