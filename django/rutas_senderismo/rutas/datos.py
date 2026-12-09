import json
from pathlib import Path
import unicodedata

DATA_PATH = Path(__file__).parent / "rutas.json"
DIFFICULTIES = ('Baja', 'Media', 'Alta')

with DATA_PATH.open(encoding="utf-8") as file:
    TRAILS = json.load(file)

def get_trails() -> list[dict]:
    return TRAILS

def get_trail_by_id(id:str) -> dict:
    return next(filter(lambda t: t.get('id') == id, get_trails()), None)

def get_difficulties() -> list[str]:
    return DIFFICULTIES

def normalize(text:str) -> str:
    result = unicodedata.normalize('NFD', text.casefold().strip())

    return ''.join(char for char in result if not unicodedata.combining(char))

def search_trails(term:str, difficulty:str) -> list[dict]:
    return list(filter(lambda t: (normalize(term) in normalize(t.get('nombre')) or normalize(term) in normalize(t.get('municipio'))) and (not difficulty or normalize(difficulty) == normalize(t.get('dificultad'))), get_trails()))
