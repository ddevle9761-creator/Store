from django.conf import settings
from django.db import models


# Create your models here.

class Main_Model(models.Model):
    nom = models.CharField(max_length=200)
    model = models.TextField()
    categories = models.TextField()
    prix = models.IntegerField()
    image = models.ImageField(upload_to = 'media/')
    disponible = models.BooleanField()


    def __str__(self):
        return self.nom



    class Meta:
        verbose_name_plural = 'Produits'
        ordering = ['nom']





class Utillisateur(models.Model):
    nom = models.CharField(max_length=200)
    prenom = models.CharField(max_length=200)
    profile_pic = models.ImageField(upload_to = 'media/')
    email = models.EmailField()
    numero = models.IntegerField()
    actif = models.BooleanField()


    def __str__(self):
        return self.nom

    class Meta:
        verbose_name_plural = 'Utilisateurs'
        ordering = ['nom']


class Cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Panier de {self.user.username}"

    class Meta:
        verbose_name_plural = 'Paniers'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Main_Model, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name_plural = 'Articles du panier'
        unique_together = ('cart', 'product')

    def __str__(self):
        return f"{self.quantity} x {self.product.nom}"




