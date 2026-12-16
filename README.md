# Pokedex 2.0

A web Pokédex with the first 1000 Pokémon, built with **FastAPI** and **SQLite**. You can search, view details, add, edit and delete Pokémon (full CRUD) from a dark, responsive interface.

**Live demo:** https://pokedex-chafa.onrender.com/

> The user interface is in Spanish.

## Features

- **Instant search** by name or number (`pikachu`, `25` or `#025`), no need to press Enter.
- **Random order**: one button shuffles the cards and another sorts them back by number.
- **Pokémon details** when clicking a card: types, category, description, height, weight, abilities and base stats (shown in Spanish).
- **Add, edit and delete** Pokémon from modal windows, with an image preview.
- **Responsive design**: adapts to desktop, tablet and mobile.
- **Backend validation**: empty names and invalid image URLs are rejected.

## Tech stack

| Part | Tool |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Database | SQLite |
| Frontend | HTML, CSS and JavaScript (no frameworks), Jinja2 templates |
| Data | [PokeAPI](https://pokeapi.co/) |
| Deployment | Docker, Render |

## Project structure

```
├── main.py              # FastAPI app: page and API routes
├── database.py          # Functions to read from and write to the database
├── seed.py              # Downloads the Pokémon from PokeAPI and fills the database
├── templates/
│   └── index.html       # User interface (HTML, CSS and JavaScript)
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image used for deployment
└── start.sh             # Docker entrypoint: seeds the DB if it is empty and starts the server
```

## Download and usage

### Requirements

- [Python](https://www.python.org/downloads/) 3.12 or later
- [Git](https://git-scm.com/downloads)
- An internet connection: it is used to download the Pokémon the first time, and images and details are loaded from PokeAPI.

### 1. Clone the repository

```bash
git clone https://github.com/liddell4alex/pokedex2.0.git
cd pokedex2.0
```

### 2. Create and activate a virtual environment

This keeps the dependencies inside the project instead of mixing them with the system ones.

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

> If PowerShell does not allow running the activation script, run this first:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

While the environment is active, the terminal shows `(.venv)` at the start of the line.

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Fill the database

```bash
python seed.py
```

This downloads the 1000 Pokémon from PokeAPI and stores them in `pokemon.db`. You only need to do it once.

### 5. Start the server

```bash
uvicorn main:app --reload
```

Open **http://localhost:8000** in your browser. `--reload` restarts the server automatically every time you save a change to the code. Press `Ctrl + C` to stop it.

Next time you only need to activate the virtual environment (step 2) and start the server (step 5).

### Starting over with the original data

Your changes (adding, editing, deleting) are saved in `pokemon.db`. To restore the original list, delete that file and run `python seed.py` again.

### Optional: with Docker

If you have [Docker](https://docs.docker.com/get-docker/), you don't need to install Python:

```bash
docker build -t pokedex .
docker run -p 8000:8000 -v pokedex-data:/data pokedex
```

The first time it runs, the container fills the database automatically. The `pokedex-data` volume keeps your changes even if the container is removed.

## API

The interface uses these routes. You can also try them from the interactive documentation that FastAPI generates at **http://localhost:8000/docs**.

| Method | Route | Description |
|---|---|---|
| `GET` | `/` | Main page with every Pokémon |
| `POST` | `/post` | Adds a Pokémon |
| `PUT` | `/put/{id}` | Edits the Pokémon with that id |
| `DELETE` | `/delete/{id}` | Deletes the Pokémon with that id |

`POST` and `PUT` take a JSON body like this one:

```json
{
  "name": "pikachu",
  "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"
}
```

### Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `DB_PATH` | `pokemon.db` | Path to the database file |

## Credits

Data and images from [PokeAPI](https://pokeapi.co/). Pokémon and Pokémon character names are trademarks of Nintendo, Game Freak and The Pokémon Company; this is a non-commercial practice project.

## License

This project is licensed under the [GPL-3.0](LICENSE) license.
