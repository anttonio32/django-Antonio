from django.urls import path
from . import views

urlpatterns = [
    path('pesquisarDisciplina/', views.pesquisar, name='pesquisarDisciplina/'),
]