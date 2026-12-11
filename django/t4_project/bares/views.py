from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape
from bares import datos
from django.shortcuts import redirect
from django.http import Http404

BARRIOS = ["La Viña", "El Pópulo", "Santa María", "Caulina", "Guadalcacín", "Estación"]

def listado(request):
    contexto = {"bares": datos.get_bares()}
    return render(request, "bares/listado.html", contexto)

def info(request):
	return HttpResponse(
		"<p>Esta guía está escrita por Manuel Jesús Curtido Rosado en Python con Django</p>"
	)

def inspector(request):
	return HttpResponse(
		f"method: {request.method}\n"
		f"path: {request.path}\n"
		f"GET: {dict(request.GET)}\n"
		# Aparece nuestro localhost porque lo estamos alojando en nuestro dispositivo, y el cliente sería 'REMOTE_ADDR' y el servidor 'Host' (como podemos comprobar el puerto detrás)
		f"REMOTE_ADDR: {request.META['REMOTE_ADDR']}\n"
		f"Host: {request.headers.get('Host')}\n",
		content_type="text/plain; chaset=utf-8",
	)

def buscar(request):
    valores = {"q": "", "barrio": ""}
    valores["q"] = request.GET.get("q", "").strip()
    valores["barrio"] = request.GET.get("barrio", "").strip()
        
    if valores.get("q") or valores.get("barrio"):
        resultados = datos.search_bares(valores)
    else:
        resultados= datos.get_bares()

    # En buscar no se realiza un PRG porque solo hacemos un GET y eso es lo que queremos, que cada vez que se realice cualquier búsqueda, se haga un simple GET de los datos

    context = {"resultados": resultados, "valores": valores, "barrios": BARRIOS}
    return render(request, "bares/buscar.html", context)

def detalle(request, pk):
    bar = datos.get_bar(pk)
    if bar is None:
        raise Http404("No hay ningún bar con ese identificador.")
        #return HttpResponseNotFound("No hay ningún bar con ese identificador.")
    return render(request, "bares/detalle.html", {"bar": bar})

def plato(request, pk):
	# Captura un solo parámetro (el identificador del bar)
	# /plato/ aporta dirección, el acceso a la vista creada (esta función)
	return HttpResponse(f"El plato estrella del bar {pk}")

def portada(request):
	# El cálculo vive donde se realiza la lógica de cada pantalla, separada del template
	quantity = {}

	for bar in datos.get_bares():
		barrio = bar.get("barrio")

		if barrio in quantity:
			quantity[barrio] += 1
		else:
			quantity[barrio] = 1
	return render(request, "bares/portada.html", {"bares": datos.get_bares(), "cantidad": quantity})

def portada_antigua(request):
    # Sirve mucho en webs reales para redirección de páginas que ya no existen y así el usuario no puede acceder a ellas y para mantener SEO de ciertas páginas que se han cambiado
    return redirect('portada', permanent=True)

def validar_sugerencia(valores):
    """Devuelve la lista de errores de una sugerencia; vacía si es válida."""
    errores = []

    if valores.get("nombre") == "":
        errores.append("Escribe el nombre del bar.")

    if datos.bar_exists(valores.get("nombre")):
        errores.append("Bar ya existente.")

    if valores.get("barrio") not in BARRIOS:
        errores.append("Elige un barrio de la lista.")

    try:
        # El try except sigue siendo obligatorio porque cuando no es entero, el parseo a int hace que lance un error, y el float peta porque se envía en str
        # precio = float(valores.get("precio").replace(",", "."))
        precio = int(valores.get("precio").replace(",", "."))
    except ValueError:
        precio = None
    if precio is None or not 1 <= precio <= 100:
        errores.append("El precio medio debe ser un número entero entre 1 y 100.")

    # No sé cómo probar la petición con curl
    if len(valores.get('comentario')) > 200:
         errores.append("El comentario no puede superar los 200 caracteres.")

    return errores

def sugerir(request):
    valores = {"nombre": "", "barrio": "", "precio": "", "comentario": ""}
    errores = []
    resumen = None

    if request.method == "POST":
        valores["nombre"] = request.POST.get("nombre", "").strip()
        valores["barrio"] = request.POST.get("barrio", "").strip()
        valores["precio"] = request.POST.get("precio", "").strip()
        valores["comentario"] = request.POST.get("comentario", "").strip()

        errores = validar_sugerencia(valores)

        if not errores:
            # resumen = {
            #     "nombre": valores.get("nombre"),
            #     "barrio": valores.get("barrio"),
            #     "precio": float(valores.get("precio").replace(",", ".")),
            # }
            return redirect('sugerencia_enviada')

    contexto = {
        "valores": valores,
        "errores": errores,
        "resumen": resumen,
        "barrios": BARRIOS,
    }
    return render(request, "bares/sugerir.html", contexto)

def sugerencia_enviada(request):
    return render(request, "bares/sugerencia_enviada.html")

def explotar(request):
    0/0

    return HttpResponse(
		"<p>Y hace BOOOOM! Ya está aquí la guerra</p>"
	)
