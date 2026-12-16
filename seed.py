import requests
from database import db_create_pokemon_table, db_insert_many_pokemon

def load_pokemon():
    # Primero descargo todo; si falla la red, no se toca la base de datos
    # Recolecto todos los pokemones, con un timeout de 30s
    url = "https://pokeapi.co/api/v2/pokemon/?offset=0&limit=1000"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    # La respuesta es json, así que tomo los objetos en "results"
    pokemon = response.json()["results"]

    registros = []
    for p in pokemon:
        id = int(p["url"].strip("/").split("/")[-1])
        image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{id}.png"
        registros.append((id, p["name"], image))

    # Ya con los datos, creo la tabla e inserto todo en una sola transacción
    db_create_pokemon_table()
    db_insert_many_pokemon(registros)

    print(f"{len(registros)} pokemones cargados (100 %)")

if __name__ == "__main__":
    load_pokemon()
