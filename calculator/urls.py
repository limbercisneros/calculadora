from django.urls import path

from .views import CalculateView, CalculatorView, HistoryClearView, HistoryListView

app_name = 'calculator'

urlpatterns = [
    path('', CalculatorView.as_view(), name='index'),
    path('operar/', CalculateView.as_view(), name='calculate'),
    path('historial/', HistoryListView.as_view(), name='history'),
    path('historial/limpiar/', HistoryClearView.as_view(), name='history_clear'),
]
