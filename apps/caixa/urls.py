from django.urls import path
from . import views

app_name = 'caixa'

urlpatterns = [
    path('', views.index, name='index'),
    path('finalizar/', views.finalizar_venda, name='finalizar_venda'),
    path('api/produtos-recentes/', views.get_produtos_recentes, name='produtos_recentes'),
    path('api/categorias/', views.get_categorias, name='categorias'),
    path('api/alertas/', views.alertas_estoque, name='alertas_estoque'),
    
    # URLs de fechamento de caixa
    path('fechar/', views.fechar_caixa, name='fechar_caixa'),
    path('relatorio/<int:fechamento_id>/', views.relatorio_fechamento, name='relatorio_fechamento'),
]