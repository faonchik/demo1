from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.core.paginator import Paginator
from .forms import RegistrationForm, ApplicationForm
from .models import Application, Review

def index(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('index')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})

def login(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            if username == 'Admin26':
                return redirect('admin_panel')
            return redirect('index')
        else:
            error = "Неверный логин или пароль"
    return render(request, 'login.html', {'error': error})

def logout(request):
    auth_logout(request)
    return redirect('index')

@login_required
def cabinet(request):
    if request.user.username == 'Admin26':
        return redirect('admin_panel')
        
    applications = request.user.applications.all().order_by('-created_at')
    
    # Handle review submission
    if request.method == 'POST' and 'submit_review' in request.POST:
        app_id = request.POST.get('application_id')
        review_text = request.POST.get('review_text')
        try:
            app = Application.objects.get(id=app_id, user=request.user)
            # Review is only allowed if status is not 'new'
            if app.status != 'new' and review_text:
                Review.objects.create(user=request.user, application=app, text=review_text)
                messages.success(request, "Отзыв успешно добавлен!")
        except Application.DoesNotExist:
            pass
        return redirect('cabinet')
        
    return render(request, 'cabinet.html', {'applications': applications})

@login_required
def apply(request):
    if request.user.username == 'Admin26':
        return redirect('admin_panel')
        
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, "Заявка успешно отправлена на согласование администратору!")
            return redirect('cabinet')
    else:
        form = ApplicationForm()
    return render(request, 'apply.html', {'form': form})

@login_required
def admin_panel(request):
    if request.user.username != 'Admin26':
        return HttpResponseForbidden("Доступ запрещен. Данный раздел только для администратора.")
        
    # Handle status update
    if request.method == 'POST' and 'update_status' in request.POST:
        app_id = request.POST.get('application_id')
        new_status = request.POST.get('status')
        if new_status in ['new', 'training', 'completed']:
            try:
                app = Application.objects.get(id=app_id)
                old_status = app.get_status_display()
                app.status = new_status
                app.save()
                messages.success(request, f"Статус заявки #{app_id} успешно изменен с '{old_status}' на '{app.get_status_display()}'.")
            except Application.DoesNotExist:
                messages.error(request, "Заявка не найдена.")
        return redirect('admin_panel')
        
    # Get all applications
    app_list = Application.objects.all()
    
    # Filter
    status_filter = request.GET.get('status_filter')
    if status_filter in ['new', 'training', 'completed']:
        app_list = app_list.filter(status=status_filter)
        
    transport_filter = request.GET.get('transport_filter')
    if transport_filter in ['bus', 'electric_bus', 'tram']:
        app_list = app_list.filter(transport_type=transport_filter)
        
    # Sort
    sort_by = request.GET.get('sort_by', '-created_at')
    if sort_by in ['created_at', '-created_at', 'status', '-status', 'transport_type', '-transport_type']:
        app_list = app_list.order_by(sort_by)
    else:
        app_list = app_list.order_by('-created_at')
        
    # Pagination (5 applications per page)
    paginator = Paginator(app_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'admin_panel.html', {
        'page_obj': page_obj,
        'status_filter': status_filter,
        'transport_filter': transport_filter,
        'sort_by': sort_by,
    })
