from django.urls import path
from .views import home_view , manage_slides 
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('manage/', views.manage_slides, name='slide_manage'),
    path('add/', views.add_slide, name='add_slide'),
    path('delete/<int:slide_id>/', views.delete_slide, name='delete_slide'),
    path('about/', views.about_page, name='about'),
]
