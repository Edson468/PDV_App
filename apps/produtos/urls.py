from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    path('', views.listar_produtos, name='lista'),  # Corrigido para listar_produtos
    path('adicionar/', views.adicionar_produto, name='adicionar'),
    path('editar/<int:produto_id>/', views.editar_produto, name='editar'),
    path('excluir/<int:produto_id>/', views.excluir_produto, name='excluir'),
]