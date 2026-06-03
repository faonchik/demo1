from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib.auth.forms import UserCreationForm

def index(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('index')
        else:
            error = "Неверный логин или пароль"
    return render(request, 'login.html', {'error': error})

def logout(request):
    auth_logout(request)
    return redirect('index')
def profile(request):
    return render(request, 'index.html')

def  admin_panel(request):
    return render(request, 'index.html')

def cabinet(request):
    return render(request, 'index.html')

def apply (request):
    return render(request, 'index.html')
# Create your views here.
