from django.shortcuts import render, redirect
from .models import Cours, Etudiant, Presence, CahierTexte
from .forms import CoursForm, EtudiantForm, PresenceForm, CahierTexteForm

def index(request):
    cours = Cours.objects.all()
    etudiants = Etudiant.objects.all()
    presences = Presence.objects.all()
    cahiers = CahierTexte.objects.all()
    return render(request, 'app/index.html', {
        'cours': cours,
        'etudiants': etudiants,
        'presences': presences,
        'cahiers': cahiers,
        'cours_form': CoursForm(),
        'etudiant_form': EtudiantForm(),
        'presence_form': PresenceForm(),
        'cahier_form': CahierTexteForm(),
    })

def ajouter_cours(request):
    if request.method == 'POST':
        form = CoursForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')

def ajouter_etudiant(request):
    if request.method == 'POST':
        form = EtudiantForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')

def ajouter_presence(request):
    if request.method == 'POST':
        form = PresenceForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')

def ajouter_cahier(request):
    if request.method == 'POST':
        form = CahierTexteForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('index')
