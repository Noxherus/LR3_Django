
from django.shortcuts import render
from .models import Product


# Контроллер каталога товаров
def index(request):
    products = Product.objects.order_by('-created_at')

    context = {
        'products': products,
        'title': 'Каталог товаров',
    }

    return render(request, 'catalog/index.html', context)
