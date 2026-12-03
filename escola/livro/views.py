from django.shortcuts import render,redirect,get_list_or_404
from .models import Livro

# Create your views here.
def pesquisar(request):
    if request.method == 'GET':
        titulo = request.GET.get('titulo','')
        livro = Livro.objects.filter(nome__icontains = titulo)
        return render(request,'pesquisarLivro.html',{'livro':livro})

def cadastrar(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        pagina = request.POST.get('pagina')
    
        livro = Livro(titulo=titulo,autor=autor,pagina=pagina)
        livro.save()

    return render(request,'cadastrarLivro.html')

def editar(request):
    livro = get_list_or_404(Livro,id=id)
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        pagina = request.POST.get('pagina')

        return redirect('pesquisarLivro/')
    return render(request,'editarLivro.html',{'livro':livro})

def excluir(request):
    livro = get_list_or_404(Livro,id=id)
    if request.method == 'POST':
        livro.delete()
        return redirect('pesquisarLivro/')
    return render(request,'excluirLivro.html',{'livro':livro})