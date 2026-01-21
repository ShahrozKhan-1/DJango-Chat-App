from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import *
from FriendRequest.models import *
from django.db.models import Q
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.models import User

# Create your views here.


@login_required
def home(request):
    if request.method == "GET":
        current_user = request.user
        accepted_requests = FriendRequest.objects.filter(
            Q(sender=current_user) |
            Q(reciever=current_user), 
            accepted=True
        )
        friends = [
            request.reciever if request.sender == current_user else request.sender 
            for request in accepted_requests
        ]
        return render(request, "home.html", {"friends":friends})


# @login_required
# def find_friend(request):
#     if request.method == "POST":
#         q = request.POST.get("search")
#         friends = User.objects.filter(
#             username__icontains=q
#         ).exclude(
#             id=request.user.id
#         )
#         return render(request, "add_friend.html", {"friends":friends})
#     return render(request, "add_friend.html")


@login_required
def get_create_room(request, user_id):
    current_user = request.user
    other_user = User.objects.get(id=user_id)

    is_friend = FriendRequest.objects.filter(
        Q(sender=current_user, reciever=other_user) |
        Q(sender=other_user, reciever=current_user),
        accepted=True
    )
    if not is_friend:
        messages.add_message(request, messages.ERROR, "This user is not a friend")
        return redirect("/home/")

    ids = sorted([current_user.id, other_user.id])
    room_name = f"chat_{ids[0]}_{ids[1]}"
    chat_room, created = ChatRoom.objects.get_or_create(
        room_name = room_name
    )
    chat_room.participants.add(current_user, other_user)

    messages_data = [
        {
            "sender": msg.sender.username,
            "content": msg.content,
            "timestamp": msg.timestamp.strftime("%H:%M %p, %b %d")
        }
        for msg in chat_room.message_set.all()
    ]
    data = {
        "chat_room": {"id": chat_room.id, "room_name": chat_room.room_name},
        "other_user": {"id": other_user.id, "username": other_user.username},
        "messages": messages_data
    }

    return JsonResponse(data)



# @login_required
# def get_create_room(request, user_id):
#     current_user = request.user
#     other_user = User.objects.get(id=user_id)

#     is_friend = FriendRequest.objects.filter(
#         Q(sender=current_user, reciever=other_user) |
#         Q(sender=other_user, reciever=current_user),
#         accepted=True
#     )
#     if not is_friend:
#         messages.add_message(request, messages.ERROR, "This user is not a friend")
#         return redirect("/home/")

#     ids = sorted([current_user.id, other_user.id])
#     room_name = f"chat_{ids[0]}_{ids[1]}"
#     chat_room, created = ChatRoom.objects.get_or_create(
#         room_name = room_name
#     )
#     chat_room.participants.add(current_user, other_user)

#     messages = [
#         {"sender": msg.sender.username, "content": msg.content, "timestamp": msg.timestamp.strftime("%H:%M %p, %b %d")}
#         for msg in chat_room.message_set.all()
#     ]
    
#     return render(request, "home.html", {"chat_room":chat_room, "other_user":other_user, "chat_messages":messages})

