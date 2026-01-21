from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from FriendRequest.models import FriendRequest
from django.db.models import Q
from django.contrib import messages


# Create your views here.


@login_required
def display_friend(request):
    if request.method == "POST":
        q = request.POST.get("search")
        friends = User.objects.filter(
            username__icontains=q
        ).exclude(
            id=request.user.id
        )
        return render(request, "add_friend.html", {"users":friends})
    current_user = request.user
    all_user = User.objects.exclude(
        Q(sent_request__reciever=current_user) |
        Q(recieve_request__sender=current_user) |
        Q(id=current_user.id)
    )

    return render(request, "add_friend.html", {"users":all_user})


@login_required
def add_friend(request, user_id):
    if request.method =="POST":
        user = request.user
        reciever = User.objects.filter(id=user_id).first()
        friend_request = FriendRequest(
            sender = user,
            reciever = reciever
        )
        messages.add_message(request, messages.SUCCESS, "Request Send Successfully!")
        friend_request.save()
        return redirect("/display_friend/")


@login_required
def friend_request(request):
    if request.method == "GET":
        current_user = request.user
        request_user = User.objects.filter(
            sent_request__reciever = current_user,
            sent_request__accepted = False
        )
        return render(request, "friend_request.html", {"users":request_user})
    

@login_required
def accept_request(request, request_id):
    if request.method == "POST":
        current_user = request.user
        pending_request = FriendRequest.objects.get(
            reciever = current_user,
            sender = request_id
        )
        pending_request.accepted = True
        pending_request.save()
        messages.add_message(request, messages.SUCCESS, "User Request Accepted Successfully!")
        return redirect("/friend_request/")