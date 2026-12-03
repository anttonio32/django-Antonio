from django.db import models

# Create your models here.
class Livro(models.Model):
    titulo = models.CharField()
    autor = models.CharField()
    paginas = models.CharField()

    def __str__(self):
        return self.nome