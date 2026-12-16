#!/bin/sh

set -e

DB_PATH="${DB_PATH:-pokemon.db}"

# Se inicializa si la BD no existe o si la tabla está vacía (p. ej. un seed anterior falló)
COUNT=$(python -c "
import sqlite3, os
try:
    print(sqlite3.connect(os.environ.get('DB_PATH', 'pokemon.db')).execute('SELECT COUNT(*) FROM pokemon').fetchone()[0])
except sqlite3.Error:
    print(0)
")

if [ "$COUNT" = "0" ]; then
    echo "Inicializando la base de datos en $DB_PATH"
    python seed.py
fi

exec uvicorn main:app --host 0.0.0.0 --port 8000
