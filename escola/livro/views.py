from django.shortcuts import render,redirect,get_object_or_404
from .models import Livro

# Create your views here.
def pesquisar(request):
    if request.method == 'GET':
        titulo = request.GET.get('titulo','')
        livros = Livro.objects.filter(titulo__icontains = titulo)
        return render(request,'livro/pesquisarLivro.html',{'livros':livros})

def cadastrar(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        paginas = request.POST.get('paginas')
    
        livro = Livro(titulo=titulo,autor=autor,paginas=paginas)
        livro.save()

    return render(request,'livro/cadastrarLivro.html')

def editar(request, id):
    livro = get_object_or_404(Livro, id=id)

    if request.method == 'POST':
        livro.titulo = request.POST.get('titulo')
        livro.autor = request.POST.get('autor')
        livro.paginas = request.POST.get('paginas')

        livro.save()

        return redirect('pesquisarLivro/')

    return render(request, 'livro/editarLivro.html', {'livro': livro})

def excluir(request, id):
    livro = get_object_or_404(Livro, id=id)

    if request.method == 'POST':
        livro.delete()
        return redirect('pesquisarLivro/')

    return render(request, 'livro/excluirLivro.html', {'livro': livro})