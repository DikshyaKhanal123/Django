from django.shortcuts import render, redirect

def login_user(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "ramit" and password == "1234":
            return redirect("/user/login/?message=Login+successful!")

        else:
            return redirect("/user/login/?message=Invalid+username+or+password!")

    message = request.GET.get("message")

    return render(request, "user/login.html", {
        "message": message
    })