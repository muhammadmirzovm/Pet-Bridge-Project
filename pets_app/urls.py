from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.pet_create, name='pet_create'),
    path('<int:pk>/edit/', views.pet_update, name='pet_update'),
    path('<int:pk>/delete/', views.pet_delete, name='pet_delete'),
    path('<int:pk>/', views.pet_detail, name='pet_detail'),
    path('breeding/', views.breeding_list, name='breeding_list'),
    path('selling/', views.selling_list, name='selling_list'), 
    path('photo/<int:photo_id>/edit/', views.update_pet_photo, name='update_pet_photo'),
    path('pets/<int:pet_id>/toggle-favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('pets/<int:pet_id>/like/', views.add_to_favorites, name='add_to_favorites'),
    path('pets/<int:pet_id>/unlike/', views.remove_from_favorites, name='remove_from_favorites'),
    path('photo/delete/<int:photo_id>/', views.delete_pet_photo, name='delete_pet_photo'),


]
   
   