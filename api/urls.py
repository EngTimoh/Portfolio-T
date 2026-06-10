from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects_view, name='projects'),
    path('profile/', views.profile, name='profile'),
    path('message/', views.message_view, name='message'),
]