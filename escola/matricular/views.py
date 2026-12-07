from django.shortcuts import render,redirect
from .models import Matricular
from alunos.models import Aluno

# Create your views here.
def matricular(request):
    alunos = Aluno.objects.all()
    if request.method == 'POST':
        aluno_id = request.POST['aluno_id']
        numero = request.POST['numero']
        situacao = request.POST['situacao']

        matricular = Matricular(numero=numero,situacao=situacao)
        matricular.save()

        return redirect('cadastrarMatricular/')

    return render(request,'matricular/cadastrar.html',{'alunos': alunos})
