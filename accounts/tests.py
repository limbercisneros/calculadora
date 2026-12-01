from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AccountsViewsTests(TestCase):
    def test_user_can_register_login_and_logout(self):
        register_resp = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'nuevo_usuario',
                'password': 'StrongPassword123!',
                'password2': 'StrongPassword123!',
            },
        )
        # UserCreationForm uses password1/password2
        self.assertEqual(register_resp.status_code, 200)

        register_resp_valid = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'nuevo_usuario',
                'password1': 'StrongPassword123!',
                'password2': 'StrongPassword123!',
            },
        )
        self.assertRedirects(register_resp_valid, reverse('accounts:login'))
        self.assertTrue(User.objects.filter(username='nuevo_usuario').exists())

        login_resp = self.client.post(
            reverse('accounts:login'),
            {'username': 'nuevo_usuario', 'password': 'StrongPassword123!'},
        )
        self.assertRedirects(login_resp, reverse('calculator:index'))

        logout_resp = self.client.post(reverse('accounts:logout'))
        self.assertRedirects(logout_resp, reverse('calculator:index'))
