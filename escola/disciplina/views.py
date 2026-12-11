from django.shortcuts import render,redirect,get_object_or_404
from .models import Disciplina
from matricular.models import Matricular

# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        Disciplina.objects.create(
            matricula_numero=request.POST['matricula_numero'],
            nome=request.POST['nome'],
            cargaHoraria=request.POST['cargaHoraria'],
            numerodeaulas=request.POST['numerodeaulas']
        )

        return redirect('cadastrarDisciplina/')

    matriculas = Matricular.objects.all()
    return render(request,'disciplina/cadastrar.html', {'matriculas': matriculas})

def pesquisar(request):
    if request.method == 'GET':
            nome = request.GET.get('nome','')
            disciplinas = Disciplina.objects.filter(nome__icontains = nome)
            return render(request,'disciplina/pesquisar.html',{'disciplinas':disciplinas})

def editar(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)

    if request.method == 'POST':
        matricula_numero = request.POST.get('matricula_numero')
        disciplina.nome = request.POST.get('nome')
        disciplina.cargaHoraria = request.POST.get('cargaHoraria')
        disciplina.numerodeaulas = request.POST.get('numerodeaulas')

        matricula = get_object_or_404(Matricular, id=matricula_numero)

        disciplina.matricula = matricula
        disciplina.save()

        return redirect('pesquisarMatricula/')

    alunos = Aluno.objects.all()

    return render(request, 'matricular/editarMatricular.html', {'matricula': matricula , 'alunos': alunos})

def excluir(request, id):
    matricula = get_object_or_404(Matricular, id=id)

    if request.method == 'POST':
        matricula.delete()
        return redirect('pesquisarMatricula/')

    return render(request, 'matricular/excluirMatricular.html', {'matricula': matricula})