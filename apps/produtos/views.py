from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import F
from .models import Produto

@login_required
def listar_produtos(request):
    """Lista de produtos com filtros"""
    produtos = Produto.objects.filter(ativo=True).order_by('nome')
    
    # Aplicar filtros
    categoria = request.GET.get('categoria', '')
    estoque = request.GET.get('estoque', '')
    
    if categoria:
        produtos = produtos.filter(categoria=categoria)
    
    if estoque == 'baixo':
        produtos = produtos.filter(estoque_atual__lte=F('estoque_minimo'))
    
    if estoque == 'vazio':
        produtos = produtos.filter(estoque_atual=0)
    
    context = {
        'produtos': produtos,
    }
    
    return render(request, 'produtos/lista.html', context)


@login_required
def adicionar_produto(request):
    """Adicionar novo produto"""
    if request.method == 'POST':
        # Capturar dados do formulário
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        codigo_barras = request.POST.get('codigo_barras')
        categoria = request.POST.get('categoria')
        preco_custo = request.POST.get('preco_custo') or 0
        preco_venda = request.POST.get('preco_venda')
        estoque_atual = request.POST.get('estoque_atual') or 0
        estoque_minimo = request.POST.get('estoque_minimo') or 0
        data_validade = request.POST.get('data_validade')
        
        # Criar produto
        produto = Produto.objects.create(
            nome=nome,
            descricao=descricao,
            codigo_barras=codigo_barras,
            categoria=categoria,
            preco_custo=preco_custo,
            preco_venda=preco_venda,
            estoque_atual=estoque_atual,
            estoque_minimo=estoque_minimo,
            data_validade=data_validade if data_validade else None
        )
        
        return redirect('produtos:lista')
    
    return render(request, 'produtos/form.html', {'title': 'Adicionar Produto'})


@login_required
def editar_produto(request, produto_id):
    """Editar produto existente"""
    produto = get_object_or_404(Produto, id=produto_id, ativo=True)
    
    if request.method == 'POST':
        # Atualizar dados do produto
        produto.nome = request.POST.get('nome')
        produto.descricao = request.POST.get('descricao')
        produto.codigo_barras = request.POST.get('codigo_barras')
        produto.categoria = request.POST.get('categoria')
        produto.preco_custo = request.POST.get('preco_custo') or 0
        produto.preco_venda = request.POST.get('preco_venda')
        produto.estoque_atual = request.POST.get('estoque_atual') or 0
        produto.estoque_minimo = request.POST.get('estoque_minimo') or 0
        produto.data_validade = request.POST.get('data_validade') or None
        
        produto.save()
        return redirect('produtos:lista')
    
    return render(request, 'produtos/form.html', {'produto': produto, 'title': 'Editar Produto'})


@login_required
def excluir_produto(request, produto_id):
    """Excluir produto (soft delete)"""
    produto = get_object_or_404(Produto, id=produto_id, ativo=True)
    produto.ativo = False
    produto.save()
    return redirect('produtos:lista')