# 🛒 PDV System - Sistema de Ponto de Venda em Django

![Django](https://img.shields.io/badge/Django-4.2-092e20?logo=django)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952b3?logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-green)

Sistema completo de Ponto de Venda (PDV) desenvolvido em Django, com interface moderna, controle de estoque, relatórios financeiros e fechamento de caixa diário.

## 📖 Descrição

PDV System é um sistema de ponto de venda completo para pequenos e médios negócios, desenvolvido com Django e Bootstrap. O sistema permite gerenciar vendas, estoque, usuários e relatórios financeiros de forma simples e eficiente.

## ✨ Funcionalidades

### 🎯 PDV (Ponto de Venda)
- ✅ Interface moderna e responsiva
- ✅ Busca rápida de produtos
- ✅ Carrinho de compras com edição de quantidades
- ✅ Múltiplas formas de pagamento (Dinheiro, Cartão, PIX)
- ✅ Parcelamento em cartão de crédito
- ✅ Comprovante de venda
- ✅ Teclado numérico virtual
- ✅ Alertas de estoque baixo em tempo real

### 👥 Gerenciamento de Usuários
- ✅ Sistema de autenticação com perfis
- ✅ Permissões por perfil (Caixa, Gerente, Administrador)
- ✅ Dashboard personalizado por perfil
- ✅ Controle de acesso às funcionalidades

### 📦 Controle de Estoque
- ✅ Cadastro e edição de produtos
- ✅ Controle de estoque automático
- ✅ Alertas de estoque baixo
- ✅ Controle de validade de produtos
- ✅ Categorias de produtos
- ✅ Imagens de produtos

### 💰 Relatórios Financeiros
- ✅ Relatório de vendas por período (dia, semana, mês, ano)
- ✅ Filtros personalizados por data
- ✅ Estatísticas de vendas
- ✅ Vendas por forma de pagamento
- ✅ Produtos mais vendidos
- ✅ Cálculo de lucro líquido
- ✅ Exportação para CSV
- ✅ Gráficos de vendas

### 📊 Fechamento de Caixa
- ✅ Fechamento diário automático
- ✅ Relatório detalhado de fechamento
- ✅ Totalização por forma de pagamento
- ✅ Cálculo de troco total
- ✅ Lista de vendas do dia
- ✅ Impressão de relatório

### 🎨 Interface
- ✅ Design responsivo (mobile, tablet, desktop)
- ✅ Tema moderno com Bootstrap 5
- ✅ Ícones Font Awesome
- ✅ Gráficos interativos com Chart.js

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.12**
- **Django 4.2** - Framework web
- **SQLite** - Banco de dados (pode ser alterado para PostgreSQL/MySQL)

### Frontend
- **HTML5** - Estrutura das páginas
- **CSS3** - Estilização
- **Bootstrap 5** - Framework CSS responsivo
- **JavaScript** - Interatividade
- **jQuery** - Manipulação do DOM
- **Chart.js** - Gráficos
- **Font Awesome** - Ícones

### Outros
- **Pillow** - Processamento de imagens
- **CSV** - Exportação de relatórios

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- ✅ Python 3.12 ou superior
- ✅ pip (gerenciador de pacotes Python)
- ✅ Git (para versionamento)
- ✅ Navegador web moderno (Chrome, Firefox, Edge)

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/pdv_app.git
cd pdv_app
```

### 2. Crie um ambiente virtual

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados

```bash
python manage.py migrate
```

### 5. Crie um superusuário

```bash
python manage.py createsuperuser
```

Siga as instruções para criar seu usuário administrador.

### 6. Crie formas de pagamento iniciais

Acesse o Django Admin (http://127.0.0.1:8000/admin/) e crie as formas de pagamento:
- Dinheiro
- Cartão de Débito
- Cartão de Crédito
- PIX
- Outros

### 7. Execute o servidor

```bash
python manage.py runserver
```

Acesse o sistema em http://127.0.0.1:8000/

## 📱 Como Usar

### Login
1. Acesse http://127.0.0.1:8000/
2. Insira seu usuário e senha
3. Será redirecionado conforme seu perfil:
   - **Caixa**: Direto para o PDV
   - **Gerente/Administrador**: Para o Dashboard

### PDV (Caixa)
1. Selecione produtos clicando nos cards ou usando a busca
2. Ajuste quantidades com os botões + e -
3. Remova itens com o botão X
4. Selecione a forma de pagamento
5. Para dinheiro, insira o valor recebido
6. Clique em "Finalizar Venda"
7. Imprima o comprovante se necessário

### Dashboard
- Visualize estatísticas do dia
- Acesse o PDV
- Gerencie produtos
- Visualize relatórios financeiros

### Gerenciamento de Produtos
1. Clique em "Produtos" no Dashboard
2. Clique em "Adicionar Produto"
3. Preencha os dados:
   - Nome do produto
   - Código de barras (opcional)
   - Categoria
   - Preço de custo e venda
   - Estoque atual e mínimo
   - Data de validade (opcional)
4. Salve o produto

### Relatórios Financeiros
1. Clique em "Relatórios" no Dashboard
2. Selecione o período desejado:
   - Hoje
   - Últimos 7 dias
   - Mês atual
   - Ano atual
   - Personalizado (selecione datas)
3. Visualize as estatísticas e gráficos
4. Exporte para CSV se necessário

### Fechamento de Caixa
1. No PDV, clique em "Fechar Caixa"
2. Confirme o fechamento
3. Visualize o relatório detalhado
4. Imprima o relatório para arquivar

## 📁 Estrutura do Projeto

```
pdv_app/
├── apps/                          # Aplicativos Django
│   ├── core/                      # Autenticação e usuários
│   │   ├── models.py              # Modelo Usuario
│   │   ├── views.py               # Login, Dashboard
│   │   ├── urls.py
│   │   └── admin.py
│   ├── produtos/                  # Gerenciamento de produtos
│   │   ├── models.py              # Modelo Produto
│   │   ├── views.py               # CRUD de produtos
│   │   ├── urls.py
│   │   └── admin.py
│   ├── vendas/                    # Vendas e itens
│   │   ├── models.py              # Modelos Venda e ItemVenda
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── admin.py
│   ├── caixa/                     # PDV e fechamento
│   │   ├── models.py              # Modelo FechamentoCaixa
│   │   ├── views.py               # PDV, Fechamento
│   │   ├── urls.py
│   │   └── admin.py
│   └── relatorios/                # Relatórios financeiros
│       ├── views.py
│       ├── urls.py
│       └── admin.py
├── templates/                     # Templates HTML
│   ├── base.html                  # Template base
│   ├── login.html                 # Tela de login
│   ├── dashboard.html             # Dashboard
│   ├── caixa/                     # Templates do PDV
│   │   ├── index.html
│   │   ├── carrinho.html
│   │   ├── produtos.html
│   │   ├── pagamento.html
│   │   └── relatorio_fechamento.html
│   ├── produtos/                  # Templates de produtos
│   │   ├── lista.html
│   │   └── form.html
│   └── relatorios/                # Templates de relatórios
│       └── financeiro.html
├── static/                        # Arquivos estáticos
│   ├── css/
│   ├── js/
│   └── img/
├── media/                         # Arquivos de upload (imagens)
├── config/                        # Configurações do projeto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py                      # Script de gerenciamento
├── requirements.txt               # Dependências
├── .gitignore                     # Arquivos ignorados pelo Git
└── README.md                      # Documentação
```

## 🎯 Perfis de Usuário

### Caixa
- ✅ Acesso apenas ao PDV
- ✅ Realizar vendas
- ✅ Fechar caixa
- ❌ Sem acesso ao dashboard
- ❌ Sem acesso a relatórios
- ❌ Sem acesso a produtos

### Gerente
- ✅ Acesso ao dashboard
- ✅ Acesso ao PDV
- ✅ Acesso a relatórios financeiros
- ✅ Visualizar produtos
- ❌ Sem permissão para editar produtos

### Administrador
- ✅ Acesso completo ao sistema
- ✅ Dashboard, PDV, Relatórios
- ✅ Gerenciamento de produtos (CRUD)
- ✅ Gerenciamento de usuários
- ✅ Configurações do sistema

## 📊 Modelos de Dados

### Usuario (Custom User)
- username, email, password
- perfil (caixa, gerente, administrador)
- cpf, telefone
- ativo

### Produto
- nome, descricao, codigo_barras
- categoria
- preco_custo, preco_venda
- estoque_atual, estoque_minimo
- data_validade
- imagem
- ativo

### Venda
- data_venda
- caixa (ForeignKey para Usuario)
- status (finalizada, cancelada, com_nota)
- valor_total, valor_pago, valor_troco
- forma_pagamento (ForeignKey para FormaPagamento)
- cliente_nome, cliente_cpf_cnpj
- numero_nota_fiscal, serie_nota_fiscal (futuro)

### ItemVenda
- venda (ForeignKey para Venda)
- produto (ForeignKey para Produto)
- nome_produto (snapshot)
- preco_unitario, quantidade, subtotal

### FormaPagamento
- nome (dinheiro, debito, credito, pix, outros)
- ativo, permite_troco, ordem_exibicao

### FechamentoCaixa
- data_fechamento, data_referencia
- responsavel (ForeignKey para Usuario)
- total_vendas, total_dinheiro, total_cartao, total_pix, total_outros
- total_troco
- status (aberto, fechado)

## 🔧 Configuração

### Variáveis de Ambiente (Opcional)

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta_aqui
DEBUG=False
ALLOWED_HOSTS=seu_dominio.com,www.seu_dominio.com
DATABASE_URL=postgresql://user:password@localhost:5432/pdv_db
```

### Settings Principais

No arquivo `config/settings.py`, você pode configurar:

```python
# DEBUG (nunca use True em produção!)
DEBUG = False

# Hosts permitidos
ALLOWED_HOSTS = ['seu-dominio.com', 'www.seu-dominio.com']

# Banco de dados (exemplo PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'pdv_db',
        'USER': 'seu_usuario',
        'PASSWORD': 'sua_senha',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Static files (para produção)
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATIC_URL = '/static/'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## 🚀 Deploy para Produção

### 1. Configuração de Segurança

```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['seu-dominio.com']

# Gere uma nova SECRET_KEY
# python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
SECRET_KEY = 'sua_nova_chave_secreta'
```

### 2. Coletar arquivos estáticos

```bash
python manage.py collectstatic
```

### 3. Configurar servidor web

**Opção 1: Gunicorn + Nginx**

```bash
# Instalar Gunicorn
pip install gunicorn

# Testar com Gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000

# Configurar Nginx (exemplo)
server {
    listen 80;
    server_name seu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /caminho/para/staticfiles/;
    }

    location /media/ {
        alias /caminho/para/media/;
    }
}
```

**Opção 2: Deploy em Plataforma**

- **Heroku**: https://devcenter.heroku.com/articles/deploying-python
- **PythonAnywhere**: https://help.pythonanywhere.com/pages/DeployExistingDjangoProject
- **AWS Elastic Beanstalk**: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create-deploy-python-django.html

## 📝 Scripts Úteis

### Criar superusuário

```bash
python manage.py createsuperuser
```

### Resetar banco de dados

```bash
# Cuidado: apaga todos os dados!
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete
rm db.sqlite3
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### Testar o sistema

```bash
python manage.py test
```

### Verificar problemas de segurança

```bash
python manage.py check --deploy
```

## 🤝 Contribuição

Contribuições são bem-vindas! Siga estes passos:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**Edson Carvalho**  
📧 edson4518@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/edson-carvalho-213b051b1/) (opcional)  
🔗 [GitHub](https://github.com/Edson468) (opcional)

## 🙏 Agradecimentos

- Django Team - Pelo excelente framework
- Bootstrap Team - Pelo framework CSS incrível
- Font Awesome - Pelos ícones fantásticos
- Todos os contribuidores do open source

## 📞 Suporte

Para suporte, abra uma issue em:  
https://github.com/seu-usuario/pdv_app/issues

## 📊 Status do Projeto

![Status](https://img.shields.io/badge/Status-Completo-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)

---

**PDV System** - Simplificando o gerenciamento do seu negócio! 💼✨
```
