from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'atividades/index.html')

def atividade01(request):
    return render(request, 'atividades/atividade01.html')

def atividade02(request):
    return render(request, 'atividades/atividade02.html')

def atividade03(request):
    return render(request, 'atividades/atividade03/atividade3.html')

def atividade04(request):
    return render(request, 'atividades/atividade04.html')

def atividade05(request):
    return render(request, 'atividades/atividade05.html')

def flexbox(request):
    return render(request, 'atividades/atividade03/flexbox.html')

def grid(request):
    return render(request, 'atividades/atividade03/grid.html')

def forms(request):
    return render(request, 'atividades/atividade03/forms.html')