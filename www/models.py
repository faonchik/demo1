from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=255, verbose_name="ФИО")
    birth_date = models.DateField(verbose_name="Дата рождения")
    phone = models.CharField(max_length=20, verbose_name="Контактный номер телефона")

    def __str__(self):
        return self.full_name

class Application(models.Model):
    TRANSPORT_CHOICES = [
        ('bus', 'Автобус'),
        ('electric_bus', 'Электробус'),
        ('tram', 'Трамвай'),
    ]
    
    PAYMENT_CHOICES = [
        ('cash', 'Наличные'),
        ('card', 'Банковская карта'),
        ('online', 'Онлайн-оплата'),
    ]

    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('training', 'Идет обучение'),
        ('completed', 'Обучение завершено'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    transport_type = models.CharField(max_length=20, choices=TRANSPORT_CHOICES, verbose_name="Вид транспорта")
    start_date = models.DateField(verbose_name="Дата начала обучения")
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, verbose_name="Способ оплаты")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Заявка #{self.id} ({self.get_transport_type_display()}) - {self.user.username}"

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True)
    text = models.TextField(verbose_name="Текст отзыва")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Отзыв от {self.user.username} (Заявка #{self.application.id if self.application else '—'})"
