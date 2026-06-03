from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class AuthViewsTestCase(TestCase):
    def setUp(self):
        # Create a test user for login verification
        self.username = 'testuser'
        self.password = 'testpass123'
        self.user = User.objects.create_user(username=self.username, password=self.password)

    def test_register_view_get(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')
        self.assertIn('form', response.context)

    def test_register_view_post_valid(self):
        # UserCreationForm expects username, password, password confirmation
        # Since it is a new user, let's use a different username
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'full_name': 'Тестовый Пользователь',
            'birth_date': '1995-05-15',
            'phone': '+79999999999',
            'password1': 'newpass123',
            'password2': 'newpass123'
        }
        response = self.client.post(reverse('register'), data)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('index'))
        # Check that user was created
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_login_view_get(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')

    def test_login_view_post_valid(self):
        data = {
            'username': self.username,
            'password': self.password
        }
        response = self.client.post(reverse('login'), data)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('index'))
        
        # Verify user is logged in
        self.assertEqual(int(self.client.session['_auth_user_id']), self.user.pk)

    def test_login_view_post_invalid(self):
        data = {
            'username': self.username,
            'password': 'wrongpassword'
        }
        response = self.client.post(reverse('login'), data)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')
        self.assertContains(response, 'Неверный логин или пароль')

    def test_logout_view(self):
        # First log in
        self.client.login(username=self.username, password=self.password)
        
        # Then hit logout
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('index'))
        
        # Verify user is logged out (session auth user id should be gone/different)
        self.assertNotIn('_auth_user_id', self.client.session)
