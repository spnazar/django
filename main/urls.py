from django.urls import path
from .views import index  # .views — значит взять из views.py

urlpatterns = [
    path('', index),  # Когда пользователь откроет сайт '/', показываем index
]
