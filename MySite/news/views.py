
from django.http import HttpResponse


# Контроллер главной страницы приложения news
def index(request):
    # print(dir(request))
    return HttpResponse('Hello world')


# Контроллер тестовой страницы
def test(request):
    return HttpResponse('<h1>Тестовая страница</h1>')
