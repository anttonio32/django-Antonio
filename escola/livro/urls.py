from django.urls import path
import livro.views as views

urlpatterns = [
    path('',views.pesquisar,name='pesquisarLivro/'),
    path('cadastrarlivro/',views.cadastrar,name='cadastrarLivro/'),
    path('editarLivro/',views.editar,name='editarLivro/'),
    path('excluirLivro',views.excluir,name='excluirLivro/'),
]