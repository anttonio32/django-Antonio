from django.http import request
from django.shortcuts import render,get_object_or_404,redirect
from .models import Aluno

# Create your views here.
def cadastrar(request):
    if request.method == 'POST': 
        nome = request.POST['nome']
        idade = request.POST['idade']
        email = request.POST['email']
        endereco = request.POST['endereco']
        tel = request.POST['tel']
        cnh = request.POST['cnh']

        aluno = Aluno(nome = nome,idade = idade,email=email,endereco=endereco,tel=tel,cnh=cnh)
        aluno.save()

    return render(request, 'aluno/cadastrar.html')


def listar(request):    
    aluno = Aluno.objects.all()

    return render(request,'aluno/listar.html',{"alunos":aluno})

def pesquisar(request):
    if request.method == 'GET':
        nome = request.GET.get('nome', '')
        alunos = Aluno.objects.filter(nome__icontains = nome)
        return render(request,'aluno/pesquisar.html',{'alunos': alunos})

def atualizar(request,id):
    aluno = get_object_or_404(Aluno,id=id)
    if request.method == 'POST':
        aluno.nome = request.POST.get('nome')
        aluno.email = request.POST.get('email')
        aluno.idade = request.POST.get('idade')
        aluno.cnh = request.POST.get('cnh')
        aluno.endereco = request.POST.get('endereco')
        aluno.tel = request.POST.get('tel')
        aluno.save()

        return redirect('pesquisarAluno/')

    return render(request,'aluno/atualizar.html',{'aluno': aluno})


def excluir(request,id):
    aluno = get_object_or_404(Aluno,id=id)
    if request.method == 'POST':
        aluno.delete()
        return redirect('pesquisarAluno/')

    return render(request,'aluno/excluir.html',{'aluno':aluno}) 