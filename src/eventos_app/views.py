from django.shortcuts import render
from .models import Evento

def listar_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'eventos_app/listar_eventos.html', {'eventos': eventos})
# Create your views here.
