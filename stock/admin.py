from django.contrib import admin

# Register your models here.
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    # O que aparece na lista de produtos
    list_display = ['nome', 'quantidade', 'preco', 'estoque_baixo']
    list_filter = ['quantidade']  # Filtro lateral
    search_fields = ['nome']      # Campo de busca
    
    # Campo calculado - mostra se está com estoque baixo
    def estoque_baixo(self, obj):
        return obj.quantidade < 5
    estoque_baixo.boolean = True
    estoque_baixo.short_description = 'Estoque Baixo'