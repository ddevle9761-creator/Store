from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Cart, CartItem, Main_Model


class CartTests(TestCase):
    def test_add_to_cart_saves_item_for_authenticated_user(self):
        user = get_user_model().objects.create_user(username='alice', password='secret123')
        product = Main_Model.objects.create(
            nom='Produit test',
            model='MOD-001',
            categories='Électronique',
            prix=150,
            image='',
            disponible=True,
        )

        self.client.force_login(user)
        response = self.client.post(reverse('main:add_to_cart', args=[product.pk]), follow=True)

        self.assertRedirects(response, reverse('main:product_detail', args=[product.pk]))
        cart = Cart.objects.get(user=user)
        self.assertEqual(cart.items.count(), 1)
        self.assertEqual(cart.items.get(product=product).quantity, 1)

    def test_adding_same_product_increments_quantity(self):
        user = get_user_model().objects.create_user(username='bob', password='secret123')
        product = Main_Model.objects.create(
            nom='Produit test 2',
            model='MOD-002',
            categories='Maison',
            prix=80,
            image='',
            disponible=True,
        )

        self.client.force_login(user)
        self.client.post(reverse('main:add_to_cart', args=[product.pk]))
        self.client.post(reverse('main:add_to_cart', args=[product.pk]))

        cart = Cart.objects.get(user=user)
        self.assertEqual(cart.items.count(), 1)
        self.assertEqual(cart.items.get(product=product).quantity, 2)
