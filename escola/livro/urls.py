from django.urls import path
import livro.views as views

urlpatterns = [
    path('pesquisarLivro/',views.pesquisar,name='pesquisarLivro/'),
    path('cadastrarLivro/',views.cadastrar,name='cadastrarLivro/'),
    path('editarLivro/<int:id>/',views.editar,name='editarLivro/'),
    path('excluirLivro/<int:id>/',views.excluir,name='excluirLivro/'),
]