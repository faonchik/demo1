from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('register/', views.register, name='register'),
    path('cabinet/', views.cabinet, name='cabinet'),
    path('apply/', views.apply, name='apply'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
]
