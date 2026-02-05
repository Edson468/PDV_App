from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('caixa/', include('apps.caixa.urls')),
    path('api/produtos/', include('apps.produtos.urls')),
    path('produtos/', include('apps.produtos.urls')),  # Nova URL para produtos
    path('relatorios/', include('apps.relatorios.urls')),  # Nova URL para relatórios
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)