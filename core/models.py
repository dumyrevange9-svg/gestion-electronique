from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Appareil(models.Model):
    nom = models.CharField(max_length=100)
    marque = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    date_ajout = models.DateTimeField(auto_now_add=True)
    proprietaire = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nom} - {self.marque}"

    def get_absolute_url(self):
        return reverse('appareil_detail', kwargs={'pk': self.pk})




class Commande(models.Model):

    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    appareil = models.ForeignKey('Appareil', on_delete=models.CASCADE)

    nom_client = models.CharField(max_length=100)
    adresse = models.CharField(max_length=200)
    telephone = models.CharField(max_length=20)

    date_commande = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Commande {self.id} - {self.appareil.nom}"