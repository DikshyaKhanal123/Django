from django.shortcuts import render, redirect
from django.contrib.auth.models import User

def login_user(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        print(username)
        print(password)

        
        User.objects.create_user(username = username, password = password)
        

    message = request.GET.get("message")

    

    return render(request, "user/login.html", {
        "message": message
    })



