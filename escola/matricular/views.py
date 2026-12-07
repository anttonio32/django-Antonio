from django.shortcuts import render,redirect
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

        return redirect('cadastrarMatricular/')

    alunos = Aluno.objects.all()
    return render(request,'matricular/cadastrar.html',{'alunos': alunos})
