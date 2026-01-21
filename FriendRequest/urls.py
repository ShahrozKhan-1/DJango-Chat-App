from django.contrib import admin
from django.urls import path, include
from FriendRequest.views import *


app_name = 'FriendRequest'

urlpatterns = [
    path("display_friend/", display_friend, name="display_friend"),
    path("add_friend/<int:user_id>", add_friend, name="add_friend"),
    path("friend_request/", friend_request, name="friend_request"),
    path("accept_request/<int:request_id>", accept_request, name="accept_request"),
]
