from django.shortcuts import render,redirect,get_object_or_404
from .models import Matricular
from alunos.models import Aluno

# Create your views here.
def matricular(request):
    if request.method == 'POST':
        Matricular.objects.create(
            aluno_id=request.POST['aluno_id'],
            numero=request.POST['numero'],
            situacao=request.POST['situacao']
        )

        return redirect('cadastrarMatricula/')

    alunos = Aluno.objects.all()
    return render(request,'matricular/cadastrar.html',{'alunos': alunos})

def pesquisar(request):
    if request.method == 'GET':
            numero = request.GET.get('numero','')
            matriculas = Matricular.objects.filter(numero__icontains = numero)
            return render(request,'matricular/pesquisarMatricular.html',{'matriculas':matriculas})

def editar(request, id):
    matricula = get_object_or_404(Matricular, id=id)

    if request.method == 'POST':
        aluno_id = request.POST.get('aluno_id')
        matricula.numero = request.POST.get('numero')
        matricula.situacao = request.POST.get('situacao')

        aluno = get_object_or_404(Aluno, id=aluno_id)

        matricula.aluno = aluno
        matricula.save()

        return redirect('pesquisarMatricula/')

    alunos = Aluno.objects.all()

    return render(request, 'matricular/editarMatricular.html', {'matricula': matricula , 'alunos': alunos})

def excluir(request, id):
    matricula = get_object_or_404(Matricular, id=id)

    if request.method == 'POST':
        matricula.delete()
        return redirect('pesquisarMatricula/')

    return render(request, 'matricular/excluirMatricular.html', {'matricula': matricula})