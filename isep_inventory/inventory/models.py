
from django.db import models

class Equipement(models.Model):
    CATEGORIES = [
        ('Ordinateur', 'Ordinateur'),
        ('Imprimante', 'Imprimante'),
        ('Videoprojecteur', 'Videoprojecteur'),
        ('Reseau', 'Réseau'),
        ('Autre', 'Autre'),
    ]
    ETATS = [
        ('Disponible', 'Disponible'),
        ('En panne', 'En panne'),
        ('En maintenance', 'En maintenance'),
    ]

    code_inventaire = models.CharField(max_length=20, unique=True)
    designation = models.CharField(max_length=100)
    categorie = models.CharField(max_length=20, choices=CATEGORIES)
    marque = models.CharField(max_length=50)
    date_acquisition = models.DateField()
    etat = models.CharField(max_length=20, choices=ETATS)
    salle = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.code_inventaire} - {self.designation}"