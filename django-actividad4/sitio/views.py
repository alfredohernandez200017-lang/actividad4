from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def estudiantes(request):
    data = [
        {"carne": "1090-20-14802", "nombre": "Reginaldo Hernández", "carrera": "Ing. Sistemas"},
        {"carne": "2020-0001", "nombre": "Ana López", "carrera": "Ing. Sistemas"},
    ]
    return render(request, 'estudiantes.html', {"estudiantes": data})

def administradores(request):
    data = [
        {"usuario": "admin", "nombre": "Iván de León", "email": "ivan@example.com"},
        {"usuario": "coord", "nombre": "Coordinación", "email": "coord@example.com"},
    ]
    return render(request, 'administradores.html', {"administradores": data})

def acerca(request):
    return render(request, 'acerca.html')
