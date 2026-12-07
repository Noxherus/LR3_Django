
from django.urls import path
from .views import index, test


# Маршруты приложения news
urlpatterns = [
    path('', index),
    path('test/', test),
]
