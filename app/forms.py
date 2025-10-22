from django import forms
from .models import Cours, Etudiant, Presence, CahierTexte

class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['nom', 'description']

class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = ['matricule', 'nom', 'prenom', 'email', 'cours']

class PresenceForm(forms.ModelForm):
    class Meta:
        model = Presence
        fields = ['cours', 'etudiant', 'present']

class CahierTexteForm(forms.ModelForm):
    class Meta:
        model = CahierTexte
        fields = ['cours', 'contenu']