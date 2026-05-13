from django.shortcuts import render
from .models import Proyecto, Persona

def home(request):
    persona = Persona.objects.first()
    return render(request, "core/home.html", {'persona': persona})

def about(request):
    persona = Persona.objects.first()
    return render(request, "core/about.html", {'persona': persona})

def portfolio(request):
    proyectos = Proyecto.objects.all().order_by('orden', '-fecha_creacion')
    return render(request, "core/portfolio.html", {'proyectos': proyectos})

def contact(request):
    persona = Persona.objects.first() # <-- ESTO ES CLAVE
    return render(request, "core/contact.html", {'persona': persona})