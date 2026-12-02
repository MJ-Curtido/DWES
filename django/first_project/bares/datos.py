import json
from pathlib import Path
import unicodedata

DATA_PATH = Path(__file__).parent / "bares.json"

""" Obtiene los datos simulando una bbdd, pero solo lo hace al arranque """
with DATA_PATH.open(encoding="utf-8") as file:
    BARES = json.load(file)

# Cuando importas este archivo y añades un bar a BARES en la shell, cambia este array en la shell pero no aquí, porque tiene otra instancia
# ya que tiene procesos distintos, la ejecución de la app es con runserver y en la shell es con shell

def get_bares():
    """ Devuelve la lista completa de bares. """
    return BARES

def get_bar(identificador: int) -> dict | None:
    """Devuelve el bar con ese identificador, o None si no existe."""
    for bar in BARES:
        if bar["id"] == identificador:
            return bar
    return None

def normalize(text):
    text = unicodedata.normalize('NFD', text.casefold())
    return ''.join(char for char in text if not unicodedata.combining(char))

def search_bares(valores: dict[str, str]) -> list[dict]:
    """Devuelve los bares cuyo nombre contiene el término.

    La comparación ignora mayúsculas y minúsculas.
    """
    termino = valores["termino"]
    barrio = valores["barrio"]
    resultados = []
    for bar in BARES:
        # Comprobado funcionamiento con 2 curl:
            # curl "localhost:8000/bares/buscar/?q=bur"
            # curl "localhost:8000/bares/buscar/?q=choco"
        # TODO: Añadir aquí la condición de si tiene barrio que antes de nada compruebe que está en dicho barrio la búsqueda
        if normalize(termino) in normalize(bar["nombre"]) or normalize(termino) in normalize(bar['especialidad']):
            resultados.append(bar)
    return resultados

def bares_for_barrio(barrio):
    return filter(lambda bar: bar.get('barrio') == barrio, BARES)
