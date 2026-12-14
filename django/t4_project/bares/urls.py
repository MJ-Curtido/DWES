from django.urls import path
from bares import views

""" Aquí se pone la ruta a la que se accede, con su función en views que queremos que ejecute """
urlpatterns = [
	path("", views.listado, name="listado"),
	# En la ruta bares (sin barra final), te devuelve un código de estado 301 Moved Permanently, y Location a /bares/, que lo hace internamente Django
	path("<int:pk>/", views.detalle, name="detalle"),
	path("<int:pk>/favorito/", views.alternar_favorito, name="alternar_favorito"),
	path("favoritos/", views.favoritos, name="favoritos"),
	path("<int:pk>/plato/", views.plato, name="plato"),
	path("buscar/", views.buscar, name="buscar"),
	path("sugerir/", views.sugerir, name="sugerir"),
	path("sugerir/gracias/", views.sugerencia_enviada, name="sugerencia_enviada"),
]
