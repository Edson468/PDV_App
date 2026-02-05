from django.db import models
from django.core.validators import MinValueValidator
from apps.core.models import Usuario

class FechamentoCaixa(models.Model):
    """Modelo para registro de fechamento de caixa"""
    
    STATUS_CHOICES = (
        ('aberto', 'Caixa Aberto'),
        ('fechado', 'Caixa Fechado'),
    )
    
    # Dados do fechamento
    data_fechamento = models.DateTimeField(auto_now_add=True)
    data_referencia = models.DateField()  # Data das vendas (geralmente hoje)
    responsavel = models.ForeignKey(Usuario, on_delete=models.PROTECT, related_name='fechamentos')
    
    # Valores totais
    total_vendas = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    total_dinheiro = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    total_cartao = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    total_pix = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    total_outros = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    
    # Troco
    total_troco = models.DecimalField(max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    
    # Observações
    observacoes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='fechado')
    
    class Meta:
        verbose_name = 'Fechamento de Caixa'
        verbose_name_plural = 'Fechamentos de Caixa'
        ordering = ['-data_fechamento']
        unique_together = ['data_referencia', 'responsavel']  # Um fechamento por dia por responsável
    
    def __str__(self):
        return f"Fechamento {self.data_referencia} - {self.responsavel.username}"
    
    @property
    def total_nao_dinheiro(self):
        """Total de vendas que não são em dinheiro"""
        return self.total_cartao + self.total_pix + self.total_outros