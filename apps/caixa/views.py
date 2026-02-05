from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db import transaction
from django.utils import timezone
from django.db.models import Sum, F
from django.contrib import messages  # IMPORTANTE: messages importado
from datetime import date, datetime, timedelta
import json

from apps.produtos.models import Produto
from apps.vendas.models import Venda, ItemVenda, FormaPagamento
from apps.caixa.models import FechamentoCaixa


@login_required
def index(request):
    """
    Tela principal do PDV (Caixa)
    """
    if not request.user.pode_acessar_caixa:
        return render(request, 'caixa/acesso_negado.html', status=403)
    
    formas_pagamento = FormaPagamento.objects.filter(ativo=True).order_by('ordem_exibicao')
    
    context = {
        'formas_pagamento': formas_pagamento,
        'usuario': request.user,
        'data_hora': datetime.now(),
    }
    
    return render(request, 'caixa/index.html', context)


@login_required
@transaction.atomic
def finalizar_venda(request):
    """
    API para finalizar uma venda
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Método não permitido'}, status=405)
    
    try:
        data = json.loads(request.body)
        
        itens = data.get('itens', [])
        forma_pagamento_id = data.get('forma_pagamento_id')
        valor_total = data.get('valor_total')
        valor_recebido = data.get('valor_recebido', 0)
        troco = data.get('troco', 0)
        parcelas = data.get('parcelas', 1)
        cliente_nome = data.get('cliente_nome', '')
        cliente_cpf = data.get('cliente_cpf', '')
        
        if not itens:
            return JsonResponse({'error': 'Carrinho vazio'}, status=400)
        
        if not forma_pagamento_id:
            return JsonResponse({'error': 'Forma de pagamento não selecionada'}, status=400)
        
        forma_pagamento = get_object_or_404(FormaPagamento, id=forma_pagamento_id)
        
        venda = Venda.objects.create(
            caixa=request.user,
            forma_pagamento=forma_pagamento,
            valor_total=valor_total,
            valor_pago=valor_recebido,
            valor_troco=troco,
            cliente_nome=cliente_nome,
            cliente_cpf_cnpj=cliente_cpf,
            status='finalizada'
        )
        
        for item_data in itens:
            produto_id = item_data.get('produto_id')
            quantidade = item_data.get('quantidade')
            preco_unitario = item_data.get('preco_unitario')
            
            produto = get_object_or_404(Produto, id=produto_id)
            
            if produto.estoque_atual < quantidade:
                transaction.set_rollback(True)
                return JsonResponse({
                    'error': f'Estoque insuficiente para o produto: {produto.nome}'
                }, status=400)
            
            ItemVenda.objects.create(
                venda=venda,
                produto=produto,
                nome_produto=produto.nome,
                preco_unitario=preco_unitario,
                quantidade=quantidade,
                subtotal=preco_unitario * quantidade
            )
            
            produto.estoque_atual -= quantidade
            produto.save()
        
        return JsonResponse({
            'success': True,
            'venda_id': venda.id,
            'data_venda': venda.data_venda.strftime('%d/%m/%Y %H:%M:%S'),
            'valor_total': str(venda.valor_total),
            'forma_pagamento': forma_pagamento.get_nome_display(),
            'troco': str(venda.valor_troco),
            'parcelas': parcelas,
            'itens': [{
                'nome': item.nome_produto,
                'quantidade': item.quantidade,
                'preco_unitario': str(item.preco_unitario),
                'subtotal': str(item.subtotal)
            } for item in venda.itens.all()]
        })
        
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Dados inválidos'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required
def get_produtos_recentes(request):
    """
    API para obter produtos recentes (últimos 20)
    """
    produtos = Produto.objects.filter(ativo=True).order_by('-data_atualizacao')[:20]
    
    data = [{
        'id': p.id,
        'nome': p.nome,
        'preco_venda': str(p.preco_venda),
        'estoque': p.estoque_atual,
        'categoria': p.get_categoria_display(),
        'imagem': p.imagem.url if p.imagem else None
    } for p in produtos]
    
    return JsonResponse({'produtos': data})


@login_required
def get_categorias(request):
    """
    API para obter todas as categorias de produtos
    """
    categorias = [
        {'value': value, 'label': label}
        for value, label in Produto.CATEGORIA_CHOICES
    ]
    
    return JsonResponse({'categorias': categorias})


@login_required
def alertas_estoque(request):
    """
    API para obter alertas de estoque baixo e produtos próximos do vencimento
    """
    from apps.produtos.models import Produto
    from datetime import date, timedelta
    
    alertas = []
    
    produtos_baixo = Produto.objects.filter(
        ativo=True,
        estoque_atual__lte=F('estoque_minimo')
    )[:10]
    
    for produto in produtos_baixo:
        alertas.append({
            'tipo': 'estoque',
            'mensagem': f'Estoque baixo: {produto.nome} ({produto.estoque_atual} unidades)',
            'produto_id': produto.id
        })
    
    hoje = date.today()
    proximos_vencimento = Produto.objects.filter(
        ativo=True,
        data_validade__isnull=False,
        data_validade__gte=hoje,
        data_validade__lte=hoje + timedelta(days=7)
    )[:10]
    
    for produto in proximos_vencimento:
        dias = (produto.data_validade - hoje).days
        alertas.append({
            'tipo': 'vencimento',
            'mensagem': f'Vence em {dias} dias: {produto.nome}',
            'produto_id': produto.id
        })
    
    vencidos = Produto.objects.filter(
        ativo=True,
        data_validade__isnull=False,
        data_validade__lt=hoje
    )[:10]
    
    for produto in vencidos:
        alertas.append({
            'tipo': 'vencimento',
            'mensagem': f'VENCIDO: {produto.nome}',
            'produto_id': produto.id
        })
    
    return JsonResponse({'alertas': alertas[:20]})


@login_required
def fechar_caixa(request):
    """
    Fechar o caixa do dia atual
    """
    hoje = date.today()
    
    fechamento_existente = FechamentoCaixa.objects.filter(
        data_referencia=hoje,
        responsavel=request.user
    ).first()
    
    if fechamento_existente:
        messages.warning(request, 'O caixa já foi fechado hoje.')
        return redirect('caixa:relatorio_fechamento', fechamento_id=fechamento_existente.id)
    
    vendas_dia = Venda.objects.filter(
        data_venda__date=hoje,
        status='finalizada',
        caixa=request.user
    )
    
    total_vendas = vendas_dia.aggregate(total=Sum('valor_total'))['total'] or 0
    total_dinheiro = vendas_dia.filter(forma_pagamento__nome='dinheiro').aggregate(total=Sum('valor_total'))['total'] or 0
    total_cartao = vendas_dia.filter(forma_pagamento__nome__in=['debito', 'credito']).aggregate(total=Sum('valor_total'))['total'] or 0
    total_pix = vendas_dia.filter(forma_pagamento__nome='pix').aggregate(total=Sum('valor_total'))['total'] or 0
    total_outros = vendas_dia.filter(forma_pagamento__nome='outros').aggregate(total=Sum('valor_total'))['total'] or 0
    total_troco = vendas_dia.aggregate(total=Sum('valor_troco'))['total'] or 0
    
    fechamento = FechamentoCaixa.objects.create(
        data_referencia=hoje,
        responsavel=request.user,
        total_vendas=total_vendas,
        total_dinheiro=total_dinheiro,
        total_cartao=total_cartao,
        total_pix=total_pix,
        total_outros=total_outros,
        total_troco=total_troco,
        status='fechado'
    )
    
    messages.success(request, 'Caixa fechado com sucesso!')
    return redirect('caixa:relatorio_fechamento', fechamento_id=fechamento.id)


@login_required
def relatorio_fechamento(request, fechamento_id):
    """
    Visualizar relatório de fechamento de caixa - CORRIGIDO
    """
    fechamento = get_object_or_404(FechamentoCaixa, id=fechamento_id, responsavel=request.user)
    
    vendas = Venda.objects.filter(
        data_venda__date=fechamento.data_referencia,
        status='finalizada',
        caixa=request.user
    ).order_by('-data_venda')
    
    # Calcular porcentagens no backend (CORREÇÃO PRINCIPAL)
    total_vendas = fechamento.total_vendas
    percent_dinheiro = (fechamento.total_dinheiro / total_vendas * 100) if total_vendas > 0 else 0
    percent_cartao = (fechamento.total_cartao / total_vendas * 100) if total_vendas > 0 else 0
    percent_pix = (fechamento.total_pix / total_vendas * 100) if total_vendas > 0 else 0
    percent_outros = (fechamento.total_outros / total_vendas * 100) if total_vendas > 0 else 0
    
    context = {
        'fechamento': fechamento,
        'vendas': vendas,
        'percent_dinheiro': percent_dinheiro,
        'percent_cartao': percent_cartao,
        'percent_pix': percent_pix,
        'percent_outros': percent_outros,
    }
    
    return render(request, 'caixa/relatorio_fechamento.html', context)