from django.conf import settings
from django.db import models


class CalculationHistory(models.Model):
    """Registro de una operación matemática realizada por un usuario."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='calculations',
        verbose_name='usuario',
    )
    expression = models.CharField('expresión', max_length=300)
    result = models.CharField('resultado', max_length=200)
    created_at = models.DateTimeField('fecha', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'operación'
        verbose_name_plural = 'historial de operaciones'

    def __str__(self) -> str:
        return f'{self.user.username}: {self.expression} = {self.result}'
