from django import forms


class CalculationForm(forms.Form):
    """Formulario para validar expresiones enviadas a la calculadora."""

    expression = forms.CharField(max_length=300, strip=True)
