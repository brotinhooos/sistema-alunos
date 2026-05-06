from django.contrib import admin
from django.urls import path,include
from .views import lista,novo,detalhe

app_name = 'aluno'


urlpatterns = [
    path('lista',lista, name='lista.html'),
    path('novo',novo, name='novo.html'),
    path('detalhe',detalhe, name='detalhe.html'),
]


