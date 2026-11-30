from django.urls import path
import app.views as views

urlpatterns = [
    path('', views.index, name='index/'),
    path('atividade01/', views.atividade01, name='atividade01/'),
    path('atividade02/', views.atividade02, name='atividade02/'),
    path('atividade03/', views.atividade03, name='atividade03/'),
    path('atividade04/', views.atividade04, name='atividade04/'),
    path('atividade05/', views.atividade05, name='atividade05/'),
    path('flexbox/', views.flexbox, name='flexbox/'),
    path('grid/', views.grid, name='grid/'),
    path('forms/', views.forms, name='forms/'),
] 