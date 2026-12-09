import json
from pathlib import Path
import unicodedata

DATA_PATH = Path(__file__).parent / "rutas.json"
DIFFICULTIES = ('Baja', 'Media', 'Alta')

def get_trails() -> list[dict]:
    with DATA_PATH.open(encoding="utf-8") as file:
        return json.load(file)

def get_trail_by_id(id:str) -> dict:
    return next(filter(lambda t: t.get('id') == id, get_trails()), None)

def get_difficulties() -> list[str]:
    return DIFFICULTIES

def add_trail(
    nombre:str,
    municipio:str,
    distancia_km:float,
    dificultad:str,
    abierta:bool,
) -> dict:
    trails = get_trails()
    next_id = max((t['id'] for t in trails), default=0) + 1

    new_trail = {
        "id": next_id,
        "nombre": nombre,
        "municipio": municipio,
        "distancia_km": distancia_km,
        "dificultad": dificultad,
        "abierta": abierta,
    }

    trails.append(new_trail)

    with DATA_PATH.open('w', encoding='utf-8') as file:
        json.dump(trails, file, ensure_ascii=False, indent=2)
    
    return new_trail

def normalize(text:str) -> str:
    result = unicodedata.normalize('NFD', text.casefold().strip())

    return ''.join(char for char in result if not unicodedata.combining(char))

def search_trails(term:str, difficulty:str) -> list[dict]:
    return list(
        filter(
            lambda t: (
                normalize(term) in normalize(t.get('nombre'))
                or normalize(term) in normalize(t.get('municipio'))
            )
            and (
                not difficulty
                or normalize(difficulty) == normalize(t.get('dificultad'))
            ), get_trails()
        )
    )
