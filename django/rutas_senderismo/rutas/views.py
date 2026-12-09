from django.shortcuts import redirect, render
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

def validate_trail(data):
    errors = []

    if not data.get("nombre"):
        errors.append("Escribe el nombre de la ruta.")

    if not data.get("municipio"):
        errors.append("Escribe el municipio de la ruta.")

    if not data.get("distancia_km"):
        errors.append("La distancia en km es obligatoria.")
    else:
        try:
            temp_km = float(data.get("distancia_km").replace(",", "."))

            if temp_km <= 0:
                errors.append("La distancia debe ser un número mayor que 0.")
        except ValueError:
            errors.append("La distancia debe ser un número válido.")

    if data.get("dificultad") not in datos.get_difficulties():
        errors.append("Elige una dificultad de la lista.")

    return errors

def nueva(request):
    errors = []
    data = {
        "nombre": "",
        "municipio": "",
        "distancia_km": "",
        "dificultad": "",
        "abierta": True,
    }

    if request.method == 'POST':
        data['nombre'] = request.POST.get('nombre', '').strip()
        data['municipio'] = request.POST.get('municipio', '').strip()
        data['distancia_km'] = request.POST.get('distancia_km', '').strip()
        data['dificultad'] = request.POST.get('dificultad', '').strip()
        data['abierta'] = "abierta" in request.POST

        errors = validate_trail(data)

        if not errors:
            new_trail = datos.add_trail(
                nombre=data['nombre'],
                municipio=data['municipio'],
                distancia_km=data['distancia_km'],
                dificultad=data['dificultad'],
                abierta=data['abierta'],
            )
            return redirect("detalle", pk=new_trail.get("id"))
    
    context = {
        "errors": errors,
        "data": data,
        "difficulties": datos.get_difficulties(),
    }
    return render(request, 'rutas/nueva.html', context)
