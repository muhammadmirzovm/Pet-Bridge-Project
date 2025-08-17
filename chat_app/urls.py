from django.urls import path
from . import views

urlpatterns = [
    path('chat/<int:user_id>/', views.private_chat, name='private_chat'),
    path('send/<int:user_id>/', views.send_message, name='send_message'),  # ✅ This must exist!
    path('all/', views.chat_list, name='chat_list'),
]
