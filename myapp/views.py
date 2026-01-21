from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages



def login_view(request):
    if request.method=="POST":
        password = request.POST.get("password")
        username = request.POST.get("username")
        if not password or not username:
            messages.add_message(request, messages.ERROR, "Username or password is empty")
            return redirect("/")
        
        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.add_message(request, messages.ERROR, "Invalid Credentials")
            return redirect("/")
        login(request, user)
        return redirect("/home/")
    return render(request, "login.html")


def register(request):
    if request.method=="POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        if not username or not password or not email:
            messages.add_message(request, messages.ERROR, "Username, Email or Password is empty")
            return redirect("/register/")
        
        user = User.objects.filter(email=email).exists()
        if user:
            messages.add_message(request, messages.ERROR, "User already exists")
            return redirect("/register/")
        User.objects.create_user(username=username, email=email, password=password)
        return redirect('/')
    return render(request, "register.html")



def logout_view(request):
    logout(request)
    return redirect("/")



def profile(request):
    return render(request, "profile.html")

# @login_required
# def home(request):
#     user = request.user
#     return render(request, "home.html", {"user":user})