from django.shortcuts import render

# Create your views here.

def lista (request):
    return render(request, 'aluno/lista.html')

def novo (request):
    return render(request, 'aluno/novo.html')

def detalhe (request):
    return render(request, 'aluno/detalhe.html')
