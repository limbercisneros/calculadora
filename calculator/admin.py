from django.contrib import admin

from .models import CalculationHistory


@admin.register(CalculationHistory)
class CalculationHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'expression', 'result', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('user__username', 'expression', 'result')
    readonly_fields = ('created_at',)
