#!/bin/bash

set -e

echo "Starting PostgreSQL initialization..."

PG_VERSION=$(ls /usr/lib/postgresql/ 2>/dev/null | sort -V | tail -1)
echo "Found PostgreSQL version: $PG_VERSION"

PG_BIN="/usr/lib/postgresql/$PG_VERSION/bin"

mkdir -p /var/lib/postgresql/data
chown -R postgres:postgres /var/lib/postgresql/data
chmod 700 /var/lib/postgresql/data

if [ ! -f "/var/lib/postgresql/data/PG_VERSION" ]; then
    echo "Initializing PostgreSQL database cluster..."
    gosu postgres $PG_BIN/initdb -D /var/lib/postgresql/data
fi

echo "Starting PostgreSQL server..."
gosu postgres $PG_BIN/postgres -D /var/lib/postgresql/data -c listen_addresses='*' &
PG_PID=$!

echo "Waiting for PostgreSQL to start..."
for i in {1..30}; do
    if gosu postgres $PG_BIN/pg_isready -h localhost > /dev/null 2>&1; then
        echo "✓ PostgreSQL is ready!"
        break
    fi
    echo "Attempt $i/30: PostgreSQL not ready yet..."
    sleep 1
done

echo "Creating PostgreSQL user and database..."
gosu postgres $PG_BIN/psql -c "CREATE USER fastapi_user WITH PASSWORD 'fastapi_password';" 2>/dev/null || echo "User already exists"
gosu postgres $PG_BIN/psql -c "CREATE DATABASE fastapi_db OWNER fastapi_user;" 2>/dev/null || echo "Database already exists"
gosu postgres $PG_BIN/psql -c "GRANT ALL PRIVILEGES ON DATABASE fastapi_db TO fastapi_user;" || true

echo "Initializing application database tables..."
python database.py

echo "✓ Starting FastAPI application..."
uvicorn main:app --host 0.0.0.0 --port 8000