from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import redirect
from django.views import View
from django.views.generic import ListView, TemplateView

from .forms import CalculationForm
from .models import CalculationHistory
from .services import ExpressionEvaluationError, evaluate_expression


class CalculatorView(TemplateView):
    """Vista principal de la calculadora."""

    template_name = 'calculator/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if not self.request.user.is_authenticated:
            context['login_form'] = AuthenticationForm(self.request)
            context['register_form'] = UserCreationForm()
        return context


class CalculateView(View):
    """Evalúa una expresión matemática por POST y guarda el historial del usuario."""

    def post(self, request, *args, **kwargs):
        form = CalculationForm(request.POST)
        if not form.is_valid():
            return JsonResponse({'error': 'Expresión inválida.'}, status=400)

        expression = form.cleaned_data['expression']
        try:
            result = evaluate_expression(expression)
        except ExpressionEvaluationError as exc:
            return JsonResponse({'error': str(exc)}, status=400)

        if request.user.is_authenticated:
            CalculationHistory.objects.create(
                user=request.user,
                expression=expression,
                result=result,
            )

        return JsonResponse({'expression': expression, 'result': result})


class HistoryListView(LoginRequiredMixin, ListView):
    """Lista paginada del historial de operaciones del usuario autenticado."""

    model = CalculationHistory
    template_name = 'calculator/history.html'
    context_object_name = 'history_items'
    paginate_by = 20

    def get_queryset(self):
        return CalculationHistory.objects.filter(user=self.request.user)


class HistoryClearView(LoginRequiredMixin, View):
    """Elimina todo el historial de operaciones del usuario autenticado."""

    def post(self, request, *args, **kwargs):
        deleted_count, _ = CalculationHistory.objects.filter(user=request.user).delete()
        if deleted_count:
            messages.success(request, 'Historial limpiado correctamente.')
        else:
            messages.info(request, 'Tu historial ya estaba vacío.')
        return redirect('calculator:history')
