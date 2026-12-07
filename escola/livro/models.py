from django.db import models

# Create your models here.
class Livro(models.Model):
    titulo = models.CharField()
    autor = models.CharField()
    paginas = models.IntegerField()

    def __str__(self):
        return self.nome