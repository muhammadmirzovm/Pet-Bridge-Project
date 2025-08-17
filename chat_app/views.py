from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from .models import Message

# ✅ PRIVATE CHAT VIEW
@login_required
@login_required
def private_chat(request, user_id):
    other_user = get_object_or_404(User, id=user_id)

    # Get all messages between current user and other_user
    messages = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).order_by('timestamp')

    # ✅ Mark unread messages received from other_user as read
    Message.objects.filter(sender=other_user, receiver=request.user, is_read=False).update(is_read=True)

    return render(request, 'chat_app/private_chat.html', {
        'other_user': other_user,
        'messages': messages,
    })
# ✅ OPTIONAL: ALL CHATS PAGE — show all users the current user has chatted with
@login_required
def chat_list(request):
    users = User.objects.filter(
        Q(sent_messages__receiver=request.user) |
        Q(received_messages__sender=request.user)
    ).distinct().exclude(pk=request.user.pk)

    # Dictionary of {user: unread_count}
    unread_counts = {
        user: Message.objects.filter(sender=user, receiver=request.user, is_read=False).count()
        for user in users
    }

    return render(request, 'chat_app/chat_list.html', {
        'message_users': users,
        'unread_counts': unread_counts,
    })
    
@login_required
def send_message(request, user_id):
    if request.method == 'POST':
        content = request.POST.get('content')
        receiver = get_object_or_404(User, id=user_id)
        if content:
            Message.objects.create(sender=request.user, receiver=receiver, content=content)
        return redirect('private_chat', user_id=user_id)