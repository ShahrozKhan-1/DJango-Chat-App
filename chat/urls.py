from django.urls import path

from .views import *


app_name = 'chat'

urlpatterns = [
    path("home/", home, name="home"),
    path("chat/<int:user_id>/", get_create_room, name="chatroom")
]