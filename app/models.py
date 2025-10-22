from django.db import models

# Create your models here.

class Cours(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.nom

class Etudiant(models.Model):
    matricule = models.CharField(max_length=30, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE, related_name='etudiants')

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.matricule})"

class Presence(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    present = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.etudiant} - {self.cours} - {self.date} : {'Présent' if self.present else 'Absent'}"

class CahierTexte(models.Model):
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    contenu = models.TextField()

    def __str__(self):
        return f"{self.cours} - {self.date}"
