from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from .models import Cart, CartItem, Main_Model
"""from django.conf import settings
from  django.core.mail import send_mail"""

# Create your views here.

def index(request):
    produit = Main_Model.objects.all()
    total_products = produit.count()
    available_products = produit.filter(disponible=True).count()
    soldout_products = produit.filter(disponible=False).count()
    featured = produit.filter(disponible=True)[:3]
    return render(request, 'index.html', {
        'produit': produit,
        'featured': featured,
        'total_products': total_products,
        'available_products': available_products,
        'soldout_products': soldout_products,
    })


def product_list(request):
    produit = Main_Model.objects.all()
    return render(request, 'product_list.html', {
        'produit': produit,
    })


def product_detail(request, pk):
    product = get_object_or_404(Main_Model, pk=pk)
    return render(request, 'produit_detail.html', {
        'product': product,
    })


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('main:account')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


def logout_user(request):
    auth_logout(request)
    return redirect('main:home')


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Main_Model, pk=pk)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()
    return redirect('main:product_detail', pk=product.pk)


@login_required
def cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('product').all()
    return render(request, 'account.html', {
        'cart': cart,
        'cart_items': cart_items,
        'active_page': 'cart',
    })


@login_required
def update_cart_item(request, item_id, action):
    item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    if action == 'increase':
        item.quantity += 1
        item.save()
    elif action == 'decrease':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
    elif action == 'remove':
        item.delete()
    return redirect('main:account')


@login_required
def account(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('product').all()
    return render(request, 'account.html', {
        'cart': cart,
        'cart_items': cart_items,
    })

"""send_mail(
    subject='',
    message='',
    from_email=settings.DEFAULT_FROM_EMAIL,
    recipient_list=[settings.DEFAULT_FROM_EMAIL],
    fail_silently=False,
    html_message='',

)

"""







