from django.shortcuts import render,redirect,get_object_or_404
from .models import Professor

# Create your views here.
def cadastrar(request):
    if request.method == 'POST': 
        nome = request.POST['nome']
        email = request.POST['email']
        tel = request.POST['tel']

        professor = Professor(nome = nome,email=email,tel=tel)
        professor.save()

    return render(request, 'professor/professor.html')

def listar(request):
    professor = Professor.objects.all()

    return render(request,'professor/listarProf.html',{'professor':professor})

def pesquisar(request): 
    if request.method == 'GET':
        nome = request.GET.get('nome', '')
        professor = Professor.objects.filter(nome__icontains = nome)
        return render(request, 'professor/pesquisarProf.html',{'professor': professor})

def atualizar(request,id):
    professor = get_object_or_404(Professor,id=id)
    if request.method == 'POST': 
        professor.nome = request.POST.get('nome')
        professor.email = request.POST.get('email')
        professor.tel = request.POST.get('tel')
        professor.save()

        return redirect('pesquisarProfessor/')

    return render(request,'professor/atualizarProfessor.html',{'professor': professor})

def excluir(request,id):
    professor = get_object_or_404(Professor,id=id)
    if request.method == 'POST':
        professor.delete()
        return redirect('pesquisarProfessor/')
    return render(request, 'professor/excluirProfessor.html',{'professor': professor})