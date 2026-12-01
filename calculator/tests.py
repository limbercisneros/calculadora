from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import CalculationHistory
from .services import ExpressionEvaluationError, evaluate_expression

User = get_user_model()


class EvaluateExpressionTests(TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(evaluate_expression('2 + 3 * 4'), '14')
        self.assertEqual(evaluate_expression('(2 + 3) * 4'), '20')
        self.assertEqual(evaluate_expression('10 / 4'), '2.5')
        self.assertEqual(evaluate_expression('10 % 3'), '1')
        self.assertEqual(evaluate_expression('0.1 + 0.2'), '0.3')
        self.assertEqual(evaluate_expression('-5 + 8'), '3')

    def test_rejects_division_by_zero_and_unsafe_expressions(self):
        with self.assertRaises(ExpressionEvaluationError):
            evaluate_expression('10 / 0')

        with self.assertRaises(ExpressionEvaluationError):
            evaluate_expression('__import__("os").system("dir")')

        with self.assertRaises(ExpressionEvaluationError):
            evaluate_expression('')


class CalculatorViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='limber', password='StrongPassword123!')

    def test_index_renders(self):
        response = self.client.get(reverse('calculator:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'LIMBER LO RESUELVE')

    def test_calculate_anonymous_does_not_save_history(self):
        response = self.client.post(reverse('calculator:calculate'), {'expression': '5 + 7'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'expression': '5 + 7', 'result': '12'})
        self.assertEqual(CalculationHistory.objects.count(), 0)

    def test_calculate_authenticated_saves_history(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('calculator:calculate'), {'expression': '9 * 9'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'expression': '9 * 9', 'result': '81'})
        self.assertEqual(CalculationHistory.objects.filter(user=self.user).count(), 1)

    def test_calculate_invalid_expression_returns_400(self):
        response = self.client.post(reverse('calculator:calculate'), {'expression': '10 / 0'})
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.json())

    def test_history_requires_login_and_isolates_users(self):
        other_user = User.objects.create_user(username='other', password='StrongPassword123!')
        CalculationHistory.objects.create(user=self.user, expression='1+1', result='2')
        CalculationHistory.objects.create(user=other_user, expression='2+2', result='4')

        anon_resp = self.client.get(reverse('calculator:history'))
        self.assertRedirects(anon_resp, f"{reverse('accounts:login')}?next={reverse('calculator:history')}")

        self.client.force_login(self.user)
        auth_resp = self.client.get(reverse('calculator:history'))
        self.assertEqual(auth_resp.status_code, 200)
        self.assertContains(auth_resp, '1+1')
        self.assertNotContains(auth_resp, '2+2')

    def test_history_clear_deletes_only_current_user_items(self):
        other_user = User.objects.create_user(username='other', password='StrongPassword123!')
        CalculationHistory.objects.create(user=self.user, expression='1+1', result='2')
        CalculationHistory.objects.create(user=other_user, expression='2+2', result='4')

        self.client.force_login(self.user)
        resp = self.client.post(reverse('calculator:history_clear'))
        self.assertRedirects(resp, reverse('calculator:history'))
        self.assertEqual(CalculationHistory.objects.filter(user=self.user).count(), 0)
        self.assertEqual(CalculationHistory.objects.filter(user=other_user).count(), 1)
