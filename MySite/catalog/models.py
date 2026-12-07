
from django.db import models


# Модель товара
class Product(models.Model):
    name = models.CharField(max_length=150, verbose_name='Наименование')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    description = models.TextField(blank=True, verbose_name='Описание')
    in_stock = models.BooleanField(default=True, verbose_name='В наличии')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    quantity = models.PositiveIntegerField(default=1, verbose_name='Количество')

    # Строковое представление товара
    def __str__(self):
        return self.name

    # Дополнительные параметры модели
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
