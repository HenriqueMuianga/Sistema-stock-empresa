from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto

def home(request):
    """Página inicial - lista todos os produtos"""
    produtos = Produto.objects.all().order_by('-data_criacao')
    return render(request, 'stock/home.html', {'produtos': produtos})

def adicionar_produto(request):
    """Página para adicionar novo produto"""
    if request.method == 'POST':
        # Coletar dados do formulário
        nome = request.POST.get('nome')
        quantidade = request.POST.get('quantidade')
        preco = request.POST.get('preco')
        
        # Criar produto no banco de dados
        Produto.objects.create(
            nome=nome,
            quantidade=quantidade,
            preco=preco
        )
        return redirect('home')  # Voltar para home após salvar
    
    return render(request, 'stock/adicionar_produto.html')

def detalhes_produto(request, produto_id):
    """Página de detalhes de um produto específico"""
    produto = get_object_or_404(Produto, id=produto_id)
    return render(request, 'stock/detalhes_produto.html', {'produto': produto})