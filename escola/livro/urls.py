from django.urls import path
import livro.views as views

urlpatterns = [
    path('pesquisarLivro/',views.pesquisar,name='pesquisarLivro/'),
    path('cadastrarLivro/',views.cadastrar,name='cadastrarLivro/'),
    path('editarLivro/',views.editar,name='editarLivro/'),
    path('excluirLivro',views.excluir,name='excluirLivro/'),
]