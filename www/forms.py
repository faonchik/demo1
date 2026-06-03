import re
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import Profile, Application

class RegistrationForm(UserCreationForm):
    full_name = forms.CharField(
        max_length=255, 
        required=True, 
        label="ФИО",
        widget=forms.TextInput(attrs={'placeholder': 'Иванов Иван Иванович'})
    )
    birth_date = forms.DateField(
        required=True, 
        label="Дата рождения",
        widget=forms.DateInput(attrs={'type': 'date', 'placeholder': 'ДД.ММ.ГГГГ'})
    )
    phone = forms.CharField(
        max_length=20, 
        required=True, 
        label="Контактный номер телефона",
        widget=forms.TextInput(attrs={'placeholder': '+7 (999) 999-99-99'})
    )
    email = forms.EmailField(
        required=True, 
        label="E-mail",
        widget=forms.EmailInput(attrs={'placeholder': 'email@example.com'})
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def clean_username(self):
        username = self.cleaned_data.get("username")
        
        # 1. Логин должен быть длиной минимум 6 символов
        if len(username) < 6:
            raise ValidationError("Логин должен быть длиной минимум 6 символов.")
            
        # 2. Логин должен содержать только латинские буквы и цифры
        if not re.match(r'^[a-zA-Z0-9]+$', username):
            raise ValidationError("Логин должен содержать только латинские буквы и цифры.")
            
        return username

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise ValidationError("Этот e-mail уже зарегистрирован.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            Profile.objects.create(
                user=user,
                full_name=self.cleaned_data["full_name"],
                birth_date=self.cleaned_data["birth_date"],
                phone=self.cleaned_data["phone"]
            )
        return user


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['transport_type', 'start_date', 'payment_method']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
        }
