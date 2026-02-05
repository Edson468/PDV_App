from django.db import models
from django.core.validators import MinValueValidator
from datetime import date

class Produto(models.Model):
    """Modelo de Produto com controle de estoque e validade"""
    
    CATEGORIA_CHOICES = (
        ('padaria', 'Padaria'),
        ('mercearia', 'Mercearia'),
        ('frios', 'Frios'),
        ('bebidas', 'Bebidas'),
        ('limpeza', 'Limpeza'),
        ('higiene', 'Higiene Pessoal'),
        ('outros', 'Outros'),
    )
    
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    codigo_barras = models.CharField(max_length=50, unique=True, blank=True, null=True)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES, default='outros')
    
    # Preços
    preco_custo = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0)],
        blank=True, 
        null=True
    )
    preco_venda = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0)]
    )
    
    # Estoque
    estoque_atual = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    estoque_minimo = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    
    # Validade (opcional)
    data_validade = models.DateField(blank=True, null=True)
    
    # Imagem
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    
    # Controle
    ativo = models.BooleanField(default=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.nome} - R$ {self.preco_venda}"
    
    @property
    def estoque_baixo(self):
        """Retorna True se estoque estiver abaixo do mínimo"""
        return self.estoque_atual <= self.estoque_minimo
    
    @property
    def vencido(self):
        """Retorna True se produto estiver vencido"""
        if self.data_validade:
            return self.data_validade < date.today()
        return False
    
    @property
    def proximo_vencimento(self):
        """Retorna True se produto vencer nos próximos 7 dias"""
        if self.data_validade:
            dias_para_vencer = (self.data_validade - date.today()).days
            return 0 <= dias_para_vencer <= 7
        return False
    
    @property
    def margem_lucro(self):
        """Calcula margem de lucro em %"""
        if self.preco_custo and self.preco_custo > 0:
            return round(((self.preco_venda - self.preco_custo) / self.preco_custo) * 100, 2)
        return None
    
    def adicionar_estoque(self, quantidade):
        """Adiciona quantidade ao estoque"""
        self.estoque_atual += quantidade
        self.save()
    
    def remover_estoque(self, quantidade):
        """Remove quantidade do estoque"""
        if self.estoque_atual >= quantidade:
            self.estoque_atual -= quantidade
            self.save()
            return True
        return False