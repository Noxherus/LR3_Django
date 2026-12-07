
from django.contrib import admin
from .models import Product


# Настройка административной панели
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'name', 'price', 'quantity',
        'in_stock', 'created_at'
    )
    list_display_links = ('id', 'name')
    search_fields = ('name', 'description')


admin.site.register(Product, ProductAdmin)
