
from django.test import TestCase


class NewsRoutesTests(TestCase):

    # Проверка главной страницы приложения
    def test_index_page(self):
        response = self.client.get('/news/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello world')

    # Проверка вложенной тестовой страницы
    def test_nested_page(self):
        response = self.client.get('/news/test/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Тестовая страница')

    # Проверка отсутствующего маршрута
    def test_unknown_page(self):
        response = self.client.get('/news/unknown/')
        self.assertEqual(response.status_code, 404)

    # Проверка старого маршрута
    def test_old_route(self):
        response = self.client.get('/test/')
        self.assertEqual(response.status_code, 404)

    # Проверка страницы входа в панель управления
    def test_admin_page(self):
        response = self.client.get('/admin/login/')
        self.assertEqual(response.status_code, 200)
