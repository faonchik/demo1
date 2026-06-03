from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def register (request):
    return render(request, 'register.html')

def login(request):
    return render(request, 'login.html')

def logout(request):
    return render(request, 'index.html')
def profile(request):
    return render(request, 'index.html')

def  admin_panel(request):
    return render(request, 'index.html')

def cabinet(request):
    return render(request, 'index.html')

def apply (request):
    return render(request, 'index.html')
# Create your views here.
