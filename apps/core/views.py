from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Sum, F
from django.utils import timezone
from datetime import date

# Import necessário para o formulário de cadastro
from .forms import CadastroUsuarioForm

from apps.produtos.models import Produto
from apps.vendas.models import Venda


def login_view(request):
    """Tela de login"""
    if request.user.is_authenticated:
        # Redirecionar com base no perfil
        if request.user.perfil == 'caixa':
            return redirect('caixa:index')
        else:
            return redirect('core:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, f'Bem-vindo, {user.get_full_name() or user.username}!')
                
                # Redirecionar com base no perfil
                if user.perfil == 'caixa':
                    return redirect('caixa:index')
                else:
                    return redirect('core:dashboard')
            else:
                messages.error(request, 'Usuário inativo. Contate o administrador.')
        else:
            messages.error(request, 'Usuário ou senha inválidos.')
    
    return render(request, 'login.html')


def cadastro_view(request):
    """Tela de cadastro de novos usuários"""
    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Conta criada com sucesso! Bem-vindo, {user.first_name}!')
            return redirect('core:login')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = CadastroUsuarioForm()
    
    return render(request, 'core/cadastro.html', {'form': form})


@login_required
def logout_view(request):
    """Logout do sistema"""
    logout(request)
    messages.info(request, 'Você saiu do sistema.')
    return redirect('core:login')


@login_required
def check_auth(request):
    """API para verificar se usuário está autenticado"""
    return JsonResponse({
        'authenticated': request.user.is_authenticated,
        'username': request.user.username,
        'full_name': request.user.get_full_name(),
        'perfil': request.user.perfil,
    })


@login_required
def dashboard(request):
    """
    Dashboard principal com base no perfil do usuário
    """
    user = request.user
    
    # Verificar perfil e redirecionar se necessário
    if user.perfil == 'caixa':
        # Caixa só pode acessar o PDV
        return redirect('caixa:index')
    
    # Dados para administrador/gerente
    hoje = date.today()
    inicio_mes = hoje.replace(day=1)
    
    # Estatísticas
    vendas_hoje = Venda.objects.filter(
        data_venda__date=hoje,
        status='finalizada'
    )
    
    vendas_hoje_total = vendas_hoje.aggregate(total=Sum('valor_total'))['total'] or 0
    vendas_hoje_count = vendas_hoje.count()
    
    vendas_mes = Venda.objects.filter(
        data_venda__date__gte=inicio_mes,
        status='finalizada'
    )
    
    vendas_mes_total = vendas_mes.aggregate(total=Sum('valor_total'))['total'] or 0
    vendas_mes_count = vendas_mes.count()
    
    # Produtos
    total_produtos = Produto.objects.filter(ativo=True).count()
    produtos_baixo_estoque = Produto.objects.filter(
        ativo=True,
        estoque_atual__lte=F('estoque_minimo')
    ).count()
    
    # Estoque total
    estoque_total = Produto.objects.filter(ativo=True).aggregate(
        total=Sum('estoque_atual')
    )['total'] or 0
    
    context = {
        'vendas_hoje_total': vendas_hoje_total,
        'vendas_hoje_count': vendas_hoje_count,
        'vendas_mes_total': vendas_mes_total,
        'vendas_mes_count': vendas_mes_count,
        'total_produtos': total_produtos,
        'produtos_baixo_estoque': produtos_baixo_estoque,
        'estoque_total': estoque_total,
    }
    
    return render(request, 'dashboard.html', context)