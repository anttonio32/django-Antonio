from django.shortcuts import render,redirect,get_object_or_404
from .models import Disciplina
from matricular.models import Matricular

# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        matricula = get_object_or_404(Matricular, id=request.POST['matricula_numero'])

        Disciplina.objects.create(
            matricula=matricula,
            nome=request.POST['nome'],
            cargaHoraria=request.POST['cargaHoraria'],
            numeroDeAulas=request.POST['numerodeaulas']
        )

        return redirect('cadastrarDisciplina/')

    matriculas = Matricular.objects.all()
    return render(request, 'disciplina/cadastrar.html', {'matriculas': matriculas})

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
        disciplina.numeroDeAulas = request.POST.get('numerodeaulas')

        matricula = get_object_or_404(Matricular, id=matricula_numero)

        disciplina.matricula = matricula
        disciplina.save()

        return redirect('pesquisarDisciplina/')

    matriculas = Matricular.objects.all()

    return render(request, 'disciplina/editar.html', {'disciplina': disciplina , 'matriculas': matriculas})

def excluir(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)

    if request.method == 'POST':
        disciplina.delete()
        return redirect('pesquisarDisciplina/')

    return render(request, 'disciplina/excluir.html', {'disciplina': disciplina})