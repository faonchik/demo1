from django.contrib import admin
from .models import Profile, Application, Review

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'birth_date', 'phone')
    search_fields = ('user__username', 'full_name', 'phone')

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'transport_type', 'start_date', 'payment_method', 'status', 'created_at')
    list_filter = ('status', 'transport_type', 'created_at')
    search_fields = ('user__username', 'user__profile__full_name')
    list_editable = ('status',)  # Разрешает изменять статус прямо из списка
    ordering = ('-created_at',)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'application', 'created_at')
    search_fields = ('user__username', 'text')
