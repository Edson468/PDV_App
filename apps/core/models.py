from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    """Modelo de usuário customizado com perfis para PDV"""
    
    PERFIL_CHOICES = (
        ('administrador', 'Administrador'),
        ('gerente', 'Gerente'),
        ('caixa', 'Caixa'),
        ('estoquista', 'Estoquista'),
    )
    
    perfil = models.CharField(max_length=20, choices=PERFIL_CHOICES, default='caixa')
    cpf = models.CharField(max_length=14, blank=True, null=True)
    telefone = models.CharField(max_length=15, blank=True, null=True)
    ativo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} - {self.get_perfil_display()}"
    
    @property
    def pode_acessar_caixa(self):
        return self.perfil in ['caixa', 'gerente', 'administrador']
    
    @property
    def pode_editar_produtos(self):
        return self.perfil in ['estoquista', 'gerente', 'administrador']