from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import UserCreationForm
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView


class UserLoginView(SuccessMessageMixin, auth_views.LoginView):
    """Vista de inicio de sesión basada en Django LoginView."""

    template_name = 'registration/login.html'
    redirect_authenticated_user = True
    success_message = 'Bienvenido, %(username)s!'


class UserRegisterView(SuccessMessageMixin, CreateView):
    """Vista de registro usando el UserCreationForm estándar de Django."""

    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('accounts:login')
    success_message = 'Registro exitoso. Ahora inicia sesión.'
