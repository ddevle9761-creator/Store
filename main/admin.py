from django.contrib import admin
from .models import Main_Model

# Register your models here.

@admin.register(Main_Model)
class Main_ModelAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prix', 'model', 'categories', 'image', 'disponible')
    list_filter = ('nom', 'prix', 'model', 'categories', 'disponible')
    search_fields = ('nom', 'prix', 'model', 'categories', 'image', 'disponible')
    ordering = ('nom', 'prix', 'model', 'categories', 'disponible')
    fields = ('nom', 'prix', 'model', 'categories', 'image', 'disponible')
    list_select_related = True
    list_per_page = 25
    model = Main_Model


