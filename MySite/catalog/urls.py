
from django.urls import path
from .views import index


# Маршруты приложения catalog
urlpatterns = [
    path('', index, name='catalog_index'),
]
