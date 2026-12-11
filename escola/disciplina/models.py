from django.db import models
from matricular.models import Matricular

# Create your models here.
class Disciplina(models.Model):
    matricula = models.ForeignKey(Matricular,on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    cargaHoraria = models.IntegerField()
    numeroDeAulas = models.IntegerField()

    def __str__(self):
        return self.nome
