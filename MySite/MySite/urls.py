
from django.contrib import admin
from django.urls import path, include


# Основные маршруты проекта
urlpatterns = [
    path('admin/', admin.site.urls),
    path('news/', include('news.urls')),
    path('catalog/', include('catalog.urls')),
]
