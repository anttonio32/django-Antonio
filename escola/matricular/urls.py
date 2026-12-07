from django.urls import path
from . import views

urlpatterns = [
    path('cadastrarMatricular/',views.matricular,name='cadastrarMatricular/'),
]