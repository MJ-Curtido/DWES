from django.shortcuts import render
from rutas import datos
from django.http import Http404

def portada(request):
    return render(request, 'rutas/portada.html')

def listado(request):
    context = {"trails": datos.get_trails()}

    return render(request, 'rutas/listado.html', context)

def detalle(request, pk):
    trail = datos.get_trail_by_id(pk)

    if trail is None:
        raise Http404('No hay ninguna ruta con este id.')
    
    return render(request, 'rutas/detalle.html', trail)

def buscar(request):
    term = request.GET.get('q', '').strip()
    difficulty = request.GET.get('dif', '').strip()

    if term or difficulty:
        result = datos.search_trails(term, difficulty)
    else:
        result = datos.get_trails()

    context = {"values": {"term": term, "difficulty": difficulty}, "result": result, "difficulties": datos.get_difficulties()}
    
    return render(request, 'rutas/buscar.html', context)
