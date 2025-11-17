from django.shortcuts import render,redirect

from django.http import HttpResponse

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

def whatwedo(request):
    return render(request,'whatwedo.html')

def privacy(request):
    return render(request,'privacy.html')

