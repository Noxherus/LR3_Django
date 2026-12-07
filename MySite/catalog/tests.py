
from django.test import TestCase
from .models import Product


class ProductTests(TestCase):

    # Проверка значения по умолчанию
    def test_default_quantity(self):
        product = Product.objects.create(name='Mouse', price=450)
        self.assertEqual(product.quantity, 1)

    # Проверка фильтрации и граничного значения
    def test_price_filter(self):
        Product.objects.create(name='Mouse', price=450)
        Product.objects.create(name='Headphones', price=1000)
        Product.objects.create(name='Camera', price=1500)

        self.assertEqual(
            Product.objects.filter(price__lt=1000).count(), 1
        )

    # Проверка обновления и удаления
    def test_update_and_delete(self):
        product = Product.objects.create(name='Keyboard', price=950)
        product.quantity = 5
        product.save()
        product.refresh_from_db()
        self.assertEqual(product.quantity, 5)

        product.delete()
        self.assertEqual(Product.objects.count(), 0)


class CatalogViewTests(TestCase):

    # Проверка страницы каталога
    def test_catalog_page(self):
        Product.objects.create(name='Mouse', price=450)

        response = self.client.get('/catalog/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'catalog/index.html')
        self.assertContains(response, 'Mouse')

    # Проверка пустого каталога
    def test_empty_catalog(self):
        response = self.client.get('/catalog/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Товары отсутствуют.')
