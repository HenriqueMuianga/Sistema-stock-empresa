from django.db import models
from django.utils import timezone

class Produto(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Produto")
    descricao = models.TextField(blank=True, verbose_name="Descrição")
    quantidade = models.IntegerField(default=0, verbose_name="Quantidade em Stock")
    preco = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0,
        verbose_name="Preço de Venda (MT)"
    )
    
    # 🟡 TEMPORARIAMENTE: usar default em vez de auto_now_add
    data_criacao = models.DateTimeField(
        default=timezone.now,  # 🟡 ALTERADO
        verbose_name="Data de Criação"
    )
    data_ultima_atualizacao = models.DateTimeField(
        auto_now=True, 
        verbose_name="Última Atualização"
    )
    data_ultima_movimentacao = models.DateTimeField(
        null=True, 
        blank=True,
        verbose_name="Última Movimentação"
    )
    
    def __str__(self):
        return self.nome
    
    def save(self, *args, **kwargs):
        if self.pk:
            original = Produto.objects.get(pk=self.pk)
            if original.quantidade != self.quantidade:
                self.data_ultima_movimentacao = timezone.now()
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ['-data_criacao']