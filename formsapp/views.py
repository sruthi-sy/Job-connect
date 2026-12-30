from django.shortcuts import render, redirect
from django.contrib import messages

def register(request):
    if request.method == "POST":
        messages.success(request, "Registration Successful!")
        return redirect('register')

    return render(request, 'formsapp/register.html')


def login(request):
    return render(request, 'formsapp/login.html')