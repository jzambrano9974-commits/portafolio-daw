from django.shortcuts import render
from .models import Proyecto  # Importamos tu modelo

def home(request):
    return render(request, "core/home.html")

def about(request):
    return render(request, "core/about.html")


def portfolio(request):
    proyectos = Proyecto.objects.all().order_by('orden', '-fecha_creacion')

    return render(request, "core/portfolio.html", {'proyectos': proyectos})

def contact(request):
    return render(request, "core/contact.html")