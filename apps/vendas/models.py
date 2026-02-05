from django.db import models
from django.core.validators import MinValueValidator
from apps.core.models import Usuario
from apps.produtos.models import Produto


class FormaPagamento(models.Model):
    """Formas de pagamento disponíveis"""
    
    TIPO_CHOICES = (
        ('dinheiro', 'Dinheiro'),
        ('debito', 'Cartão de Débito'),
        ('credito', 'Cartão de Crédito'),
        ('pix', 'PIX'),
        ('boleto', 'Boleto'),
        ('outros', 'Outros'),
    )
    
    nome = models.CharField(max_length=50, choices=TIPO_CHOICES, unique=True)
    ativo = models.BooleanField(default=True)
    permite_troco = models.BooleanField(default=False)
    ordem_exibicao = models.IntegerField(default=0)
    
    class Meta:
        verbose_name = 'Forma de Pagamento'
        verbose_name_plural = 'Formas de Pagamento'
        ordering = ['ordem_exibicao', 'nome']
    
    def __str__(self):
        return self.get_nome_display()
    
    def save(self, *args, **kwargs):
        if self.nome == 'dinheiro':
            self.permite_troco = True
        else:
            self.permite_troco = False
        super().save(*args, **kwargs)


class Venda(models.Model):
    """Modelo de Venda com campos fiscais preparatórios"""
    
    STATUS_CHOICES = (
        ('finalizada', 'Finalizada'),
        ('cancelada', 'Cancelada'),
        ('com_nota', 'Com Nota Fiscal'),
    )
    
    data_venda = models.DateTimeField(auto_now_add=True)
    caixa = models.ForeignKey(
        Usuario, 
        on_delete=models.PROTECT, 
        limit_choices_to={'perfil__in': ['caixa', 'gerente', 'administrador']}
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='finalizada')
    
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    valor_pago = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    valor_troco = models.DecimalField(max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    
    forma_pagamento = models.ForeignKey(FormaPagamento, on_delete=models.PROTECT)
    
    cliente_nome = models.CharField(max_length=200, blank=True)
    cliente_cpf_cnpj = models.CharField(max_length=18, blank=True)
    cliente_endereco = models.TextField(blank=True)
    
    numero_nota_fiscal = models.CharField(max_length=50, blank=True, null=True)
    serie_nota_fiscal = models.CharField(max_length=10, blank=True, null=True)
    xml_nota_fiscal = models.TextField(blank=True, null=True)
    data_emissao_fiscal = models.DateTimeField(blank=True, null=True)
    chave_acesso_nfe = models.CharField(max_length=44, blank=True, null=True)
    
    observacoes = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Venda'
        verbose_name_plural = 'Vendas'
        ordering = ['-data_venda']
    
    def __str__(self):
        return f"Venda #{self.id} - {self.data_venda.strftime('%d/%m/%Y %H:%M')}"
    
    @property
    def tem_nota_fiscal(self):
        return bool(self.numero_nota_fiscal)
    
    @property
    def valor_liquido(self):
        return self.valor_total
    
    def cancelar_venda(self):
        if self.status == 'cancelada':
            return False
        
        for item in self.itens.all():
            item.produto.adicionar_estoque(item.quantidade)
        
        self.status = 'cancelada'
        self.save()
        return True


class ItemVenda(models.Model):
    """Itens de uma venda"""
    
    venda = models.ForeignKey(Venda, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    
    nome_produto = models.CharField(max_length=200)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.IntegerField(validators=[MinValueValidator(1)])
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        verbose_name = 'Item da Venda'
        verbose_name_plural = 'Itens da Venda'
        ordering = ['id']
    
    def __str__(self):
        return f"{self.quantidade}x {self.nome_produto}"
    
    def save(self, *args, **kwargs):
        self.subtotal = self.preco_unitario * self.quantidade
        
        if not self.nome_produto and self.produto:
            self.nome_produto = self.produto.nome
        
        super().save(*args, **kwargs)