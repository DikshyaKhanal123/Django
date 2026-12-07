from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.contrib.auth.models import User


def signup_user(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")

        elif not username or not password:
            messages.error(request, "Username and password are required")

        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")

        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")

        else:
            user = User(
                first_name=first_name,
                last_name=last_name,
                email=email,
                username=username
            )

            try:
                validate_password(password, user)
                user.set_password(password)
                user.save()

            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)

            except IntegrityError:
                messages.error(request, "Username already exists")

            else:
                messages.success(request, "Account created successfully")
                return redirect("login")

            
         
    return render(request, "user/signup.html")