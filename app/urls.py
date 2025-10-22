from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('ajouter_cours/', views.ajouter_cours, name='ajouter_cours'),
    path('ajouter_etudiant/', views.ajouter_etudiant, name='ajouter_etudiant'),
    path('ajouter_presence/', views.ajouter_presence, name='ajouter_presence'),
    path('ajouter_cahier/', views.ajouter_cahier, name='ajouter_cahier'),
]
