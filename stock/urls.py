from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('adicionar/', views.adicionar_produto, name='adicionar_produto'),
    path('produto/<int:produto_id>/', views.detalhes_produto, name='detalhes_produto'),
]