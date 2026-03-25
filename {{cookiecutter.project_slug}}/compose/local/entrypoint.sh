#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Wait for the database
if [ -n "$DB_HOST" ]; then
    until PGPASSWORD=$DB_PASSWORD psql -h "$DB_HOST" -U "$DB_USER" -d postgres -c '\q'; do
        >&2 echo "Postgres is unavailable - sleeping"
        sleep 1
    done
    >&2 echo "Postgres is up - executing command"
fi

exec "$@"
