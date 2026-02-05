from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.http import HttpResponse
import csv
from datetime import date, timedelta
from decimal import Decimal  # IMPORTANTE: Para trabalhar com Decimals
from apps.vendas.models import Venda, ItemVenda
from apps.produtos.models import Produto


@login_required
def relatorio_financeiro(request):
    """
    Relatório financeiro com filtros - CORRIGIDO PARA EVITAR ERRO DE TIPOS
    """
    # Filtros
    periodo = request.GET.get('periodo', 'dia')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')
    
    # Definir datas com base no período
    hoje = date.today()
    
    if periodo == 'dia':
        data_inicio = hoje
        data_fim = hoje
    elif periodo == 'semana':
        data_inicio = hoje - timedelta(days=7)
        data_fim = hoje
    elif periodo == 'mes':
        data_inicio = hoje.replace(day=1)
        data_fim = hoje
    elif periodo == 'ano':
        data_inicio = hoje.replace(month=1, day=1)
        data_fim = hoje
    elif periodo == 'personalizado' and data_inicio and data_fim:
        data_inicio = date.fromisoformat(data_inicio)
        data_fim = date.fromisoformat(data_fim)
    else:
        data_inicio = hoje
        data_fim = hoje
    
    # Buscar vendas no período
    vendas = Venda.objects.filter(
        data_venda__date__gte=data_inicio,
        data_venda__date__lte=data_fim,
        status='finalizada'
    ).order_by('-data_venda')
    
    # Estatísticas
    total_vendas = vendas.count()
    valor_total = vendas.aggregate(total=Sum('valor_total'))['total'] or Decimal('0.00')
    valor_pago = vendas.aggregate(total=Sum('valor_pago'))['total'] or Decimal('0.00')
    valor_troco = vendas.aggregate(total=Sum('valor_troco'))['total'] or Decimal('0.00')
    
    # Calcular custo total e lucro - USANDO DECIMAL CORRETAMENTE
    custo_total = Decimal('0.00')
    for venda in vendas:
        for item in venda.itens.all():
            if item.produto.preco_custo:
                # Multiplicação Decimal x Inteiro = Decimal
                custo_total += item.produto.preco_custo * item.quantidade
    
    lucro_liquido = valor_total - custo_total
    
    # Vendas por forma de pagamento com porcentagem
    vendas_por_pagamento = vendas.values('forma_pagamento__nome').annotate(
        count=Count('id'),
        total=Sum('valor_total')
    )
    
    # Calcular porcentagem para cada forma de pagamento
    for pagamento in vendas_por_pagamento:
        if valor_total > 0:
            pagamento['porcentagem'] = (pagamento['total'] / valor_total) * 100
        else:
            pagamento['porcentagem'] = 0
    
    # Produtos mais vendidos
    produtos_mais_vendidos = ItemVenda.objects.filter(
        venda__data_venda__date__gte=data_inicio,
        venda__data_venda__date__lte=data_fim,
        venda__status='finalizada'
    ).values('produto__nome', 'produto__preco_custo', 'produto__preco_venda').annotate(
        quantidade_total=Sum('quantidade'),
        valor_total=Sum('subtotal')
    ).order_by('-quantidade_total')[:10]
    
    # Calcular margem de lucro para cada produto
    for produto in produtos_mais_vendidos:
        if produto['produto__preco_custo']:
            produto['margem_lucro'] = ((produto['produto__preco_venda'] - produto['produto__preco_custo']) / produto['produto__preco_custo']) * 100
        else:
            produto['margem_lucro'] = 0
    
    # Dados para gráfico (últimos 7 dias)
    datas_grafico = []
    valores_grafico = []
    for i in range(6, -1, -1):
        dia = hoje - timedelta(days=i)
        valor_dia = Venda.objects.filter(
            data_venda__date=dia,
            status='finalizada'
        ).aggregate(total=Sum('valor_total'))['total'] or 0
        datas_grafico.append(dia.strftime('%d/%m'))
        valores_grafico.append(float(valor_dia))
    
    context = {
        'vendas': vendas,
        'total_vendas': total_vendas,
        'valor_total': valor_total,
        'valor_pago': valor_pago,
        'valor_troco': valor_troco,
        'custo_total': custo_total,
        'lucro_liquido': lucro_liquido,
        'vendas_por_pagamento': vendas_por_pagamento,
        'produtos_mais_vendidos': produtos_mais_vendidos,
        'data_inicio': data_inicio,
        'data_fim': data_fim,
        'periodo': periodo,
        'datas_grafico': datas_grafico,
        'valores_grafico': valores_grafico,
    }
    
    return render(request, 'relatorios/financeiro.html', context)


@login_required
def exportar_relatorio_csv(request):
    """
    Exportar relatório para CSV
    """
    periodo = request.GET.get('periodo', 'dia')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')
    
    hoje = date.today()
    
    if periodo == 'dia':
        data_inicio = hoje
        data_fim = hoje
    elif periodo == 'semana':
        data_inicio = hoje - timedelta(days=7)
        data_fim = hoje
    elif periodo == 'mes':
        data_inicio = hoje.replace(day=1)
        data_fim = hoje
    elif periodo == 'ano':
        data_inicio = hoje.replace(month=1, day=1)
        data_fim = hoje
    elif periodo == 'personalizado' and data_inicio and data_fim:
        data_inicio = date.fromisoformat(data_inicio)
        data_fim = date.fromisoformat(data_fim)
    else:
        data_inicio = hoje
        data_fim = hoje
    
    vendas = Venda.objects.filter(
        data_venda__date__gte=data_inicio,
        data_venda__date__lte=data_fim,
        status='finalizada'
    ).order_by('-data_venda')
    
    # Criar resposta CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="relatorio_{data_inicio}_a_{data_fim}.csv"'
    
    writer = csv.writer(response)
    
    # Cabeçalho
    writer.writerow([
        'Data/Hora',
        'ID Venda',
        'Caixa',
        'Forma Pagamento',
        'Valor Total',
        'Valor Pago',
        'Troco',
        'Status'
    ])
    
    # Dados
    for venda in vendas:
        writer.writerow([
            venda.data_venda.strftime('%d/%m/%Y %H:%M:%S'),
            venda.id,
            venda.caixa.get_full_name() or venda.caixa.username,
            venda.forma_pagamento.get_nome_display(),
            venda.valor_total,
            venda.valor_pago,
            venda.valor_troco,
            venda.get_status_display()
        ])
    
    return response