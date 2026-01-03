from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    # Возвращаем шаблон index.html
    return render(request, 'index.html')

def hello(request):
    # Новый простой view для проверки обновления на GitHub
    return HttpResponse("Привет, GitHub! Код обновлён ✅")
