# Pokedex 2.0

Pokédex web con los primeros 1000 pokemones, hecha con **FastAPI** y **SQLite**. Permite buscar, ver detalles, agregar, editar y eliminar pokemones (CRUD completo) desde una interfaz oscura y responsiva.

**Demo en línea:** https://pokedex-chafa.onrender.com/

## Características

- **Búsqueda instantánea** por nombre o número (`pikachu`, `25` o `#025`), sin presionar Enter.
- **Orden aleatorio**: un botón baraja las tarjetas y otro las vuelve a ordenar por número.
- **Detalles de cada pokemón** al hacer clic en su tarjeta: tipos, categoría, descripción, altura, peso, habilidades y estadísticas base, en español.
- **Agregar, editar y eliminar** pokemones desde ventanas modales, con vista previa de la imagen.
- **Diseño responsivo**: se adapta a computadora, tablet y celular.
- **Validación** en el backend: no se aceptan nombres vacíos ni URLs de imagen inválidas.

## Tecnologías

| Parte | Herramienta |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Base de datos | SQLite |
| Frontend | HTML, CSS y JavaScript (sin frameworks), plantillas Jinja2 |
| Datos | [PokeAPI](https://pokeapi.co/) |
| Despliegue | Docker, Render |

## Estructura del proyecto

```
├── main.py              # App de FastAPI: rutas de la página y de la API
├── database.py          # Funciones para leer y escribir en la base de datos
├── seed.py              # Descarga los pokemones de PokeAPI y llena la base de datos
├── templates/
│   └── index.html       # Interfaz (HTML, CSS y JavaScript)
├── requirements.txt     # Dependencias de Python
├── Dockerfile           # Imagen de Docker para el despliegue
└── start.sh             # Arranque en Docker: llena la BD si está vacía e inicia el servidor
```

## Descarga y uso

### Requisitos

- [Python](https://www.python.org/downloads/) 3.12 o superior
- [Git](https://git-scm.com/downloads)
- Conexión a internet: se usa para descargar los pokemones la primera vez, y las imágenes y los detalles se cargan desde PokeAPI.

### 1. Clonar el repositorio

```bash
git clone https://github.com/liddell4alex/pokedex2.0.git
cd pokedex2.0
```

### 2. Crear y activar un entorno virtual

Así las dependencias quedan dentro del proyecto y no se mezclan con las del sistema.

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

> Si PowerShell no permite ejecutar el script de activación, ejecuta primero:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Cuando el entorno está activo, la terminal muestra `(.venv)` al inicio de la línea.

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Llenar la base de datos

```bash
python seed.py
```

Descarga los 1000 pokemones de PokeAPI y los guarda en `pokemon.db`. Solo hace falta la primera vez.

### 5. Iniciar el servidor

```bash
uvicorn main:app --reload
```

Abre **http://localhost:8000** en el navegador. `--reload` reinicia el servidor solo cada vez que guardas un cambio en el código. Para detenerlo, presiona `Ctrl + C`.

La próxima vez solo necesitas activar el entorno virtual (paso 2) e iniciar el servidor (paso 5).

### Volver a empezar con los datos originales

Los cambios que hagas (agregar, editar, eliminar) se guardan en `pokemon.db`. Para restaurar la lista original, borra ese archivo y vuelve a ejecutar `python seed.py`.

### Opcional: con Docker

Si tienes [Docker](https://docs.docker.com/get-docker/), no necesitas instalar Python:

```bash
docker build -t pokedex .
docker run -p 8000:8000 -v pokedex-data:/data pokedex
```

La primera vez, el contenedor llena la base de datos automáticamente. El volumen `pokedex-data` conserva los cambios aunque se borre el contenedor.

## API

La interfaz usa estas rutas. También se pueden probar desde la documentación interactiva que genera FastAPI en **http://localhost:8000/docs**.

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/` | Página principal con todos los pokemones |
| `POST` | `/post` | Agrega un pokemón |
| `PUT` | `/put/{id}` | Edita el pokemón con ese id |
| `DELETE` | `/delete/{id}` | Elimina el pokemón con ese id |

`POST` y `PUT` reciben un JSON como este:

```json
{
  "name": "pikachu",
  "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"
}
```

### Variables de entorno

| Variable | Valor por defecto | Uso |
|---|---|---|
| `DB_PATH` | `pokemon.db` | Ruta del archivo de la base de datos |

## Créditos

Datos e imágenes de [PokeAPI](https://pokeapi.co/). Pokémon y sus nombres son marcas de Nintendo, Game Freak y The Pokémon Company; este es un proyecto de práctica sin fines comerciales.

## Licencia

Este proyecto está bajo la licencia [GPL-3.0](LICENSE).
