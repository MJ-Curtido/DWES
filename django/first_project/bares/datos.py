import json
from pathlib import Path
import unicodedata

DATA_PATH = Path(__file__).parent / "bares.json"

with DATA_PATH.open(encoding="utf-8") as file:
    BARES = json.load(file)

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
    return unicodedata.normalize('NFC', text.casefold())

def search_bares(termino: str) -> list[dict]:
    """Devuelve los bares cuyo nombre contiene el término.

    La comparación ignora mayúsculas y minúsculas.
    """
    termino = termino.casefold()
    resultados = []
    for bar in BARES:
        if normalize(termino) in normalize(bar["nombre"]):
            resultados.append(bar)
    return resultados

def bares_for_barrio(barrio):
    return filter(lambda bar: bar.get('barrio') == barrio, BARES)
