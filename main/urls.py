from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='home'),
    path('produits/', views.product_list, name='product_list'),
    path('produits/<int:pk>/', views.product_detail, name='product_detail'),
    path('a-propos/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('inscription/', views.signup, name='signup'),
    path('panier/', views.cart, name='cart'),
    path('panier/ajouter/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('panier/<int:item_id>/<str:action>/', views.update_cart_item, name='update_cart_item'),
    path('mon-compte/', views.account, name='account'),
]