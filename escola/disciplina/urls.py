from django.urls import path
from . import views

urlpatterns = [
    path('pesquisarDisciplina/', views.pesquisar, name='pesquisarDisciplina/'),
    path('cadastrarDisciplina/', views.cadastrar, name='cadastrarDisciplina/'),
    path('editarDisciplina/<int:id>/', views.editar, name='editarDisciplina/'),
    path('excluirDisciplina/<int:id>/', views.excluir, name='excluirDisciplina/')
]