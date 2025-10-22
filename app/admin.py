from django.contrib import admin
from .models import Cours, Etudiant, Presence, CahierTexte

admin.site.register(Cours)
admin.site.register(Etudiant)
admin.site.register(Presence)
admin.site.register(CahierTexte)
