from django.contrib import admin
from django.urls import path, include
from myapp.views import *


app_name = 'myapp'

urlpatterns = [
    path("", login_view, name="login_view"),
    path("register/", register, name="register"),
    path("logout/", logout_view, name="logout_view"),
    path("profile/", profile, name="profile"),
]
