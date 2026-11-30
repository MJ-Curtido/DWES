from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape

BARES = [
    {"id": 1, "nombre": "Casa Felipe", "barrio": "La Viña", "fundado": 2001},
    {"id": 2, "nombre": "El Faro", "barrio": "El Pópulo", "fundado": 2002},
    {"id": 3, "nombre": "Bar Cañailla", "barrio": "La Viña", "fundado": 2003},
    {"id": 4, "nombre": "<b>Bar</b> Inventado", "barrio": "La Viña", "especialidad": "nada", "precio": 0, "fundado": 2004},
    {"id": 5, "nombre": 'Bar "La Esquina" & Co.', "barrio": "El Pópulo", "fundado": 2005},
]

def portada(request):
	return HttpResponse(
		"<h1>De tapeo por Cádiz</h1>"
		"<p>Guía de bares del casco antiguo. En obras.</p>"
	)

# def listado(request):
# 	return HttpResponse("Aquí irá el listado de bares")
# 	# return HttpResponse("<h2>Prueba</h2>Aquí irá el listado de bares", content_type="text/plain; charset=utf-8")

def listado(request):
    contexto = {"bares": BARES}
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
    valores = request.GET.getlist("q")
    termino = valores[0].strip().casefold() if valores else ""
    if termino == "":
        return HttpResponse(
            "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
        )
    aviso = ""
    if len(valores) > 1:
        aviso = "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"
    return HttpResponse(f"{aviso}<p>Buscando «{escape(termino)}»...</p>")

# def detalle(request, pk):
# 	for bar in BARES:
# 		if bar.get('id') == pk:
# 			return HttpResponse(
# 				f"<h1>{bar.get('nombre')}</h1><p>Barrio: {bar.get('barrio')}</p>"
# 			)
# 		return HttpResponseNotFound("No hay ningún bar con ese ID.")

def detalle(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return render(request, "bares/detalle.html", {"bar": bar})
    return HttpResponseNotFound("No hay ningún bar con ese identificador.")

def plato(request, pk):
	# Captura un solo parámetro (el identificador del bar)
	# /plato/ aporta dirección, el acceso a la vista creada (esta función)
	return HttpResponse(f"El plato estrella del bar {pk}")

def portada(request):
	# El cálculo vive donde se realiza la lógica de cada pantalla, separada del template
	quantity = {}

	for bar in BARES:
		barrio = bar["barrio"]

		if barrio in quantity:
			quantity[barrio] += 1
		else:
			quantity[barrio] = 1
	return render(request, "bares/portada.html", {"bares": BARES, "cantidad": quantity})
