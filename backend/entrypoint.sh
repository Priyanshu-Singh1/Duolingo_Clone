#!/bin/sh
set -e

# Data directory for SQLite persistent storage
DB_DIR="/app/data"
DB_FILE="$DB_DIR/duolingo.db"

# Ensure data directory exists
mkdir -p "$DB_DIR"

# If duolingo.db does not exist in persistent volume, seed initial data
if [ ! -f "$DB_FILE" ]; then
    echo "Initializing and seeding Duolingo database at $DB_FILE..."
    DATABASE_URL="sqlite:///$DB_FILE" python -m app.seed
    echo "Database successfully initialized!"
else
    echo "Found existing database at $DB_FILE."
fi

# Export DATABASE_URL if not already set
export DATABASE_URL="${DATABASE_URL:-sqlite:///$DB_FILE}"

echo "Starting Uvicorn FastAPI server on port 8000..."
exec "$@"
