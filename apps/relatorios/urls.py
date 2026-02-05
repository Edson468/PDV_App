from django.urls import path
from . import views

app_name = 'relatorios'

urlpatterns = [
    path('financeiro/', views.relatorio_financeiro, name='financeiro'),
    path('exportar/csv/', views.exportar_relatorio_csv, name='exportar_csv'),
]