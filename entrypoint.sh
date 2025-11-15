#!/usr/bin/env sh

set -e

echo "APP_ENV=$APP_ENV"

if [ "$APP_ENV" = "dev" ]; then
  echo "Starting FastAPI dev server..."
  exec uvicorn main:app --host 0.0.0.0 --port "${PORT:-5000}" --reload
else
  echo "Starting Uvicorn (prod)..."
  exec uvicorn main:app --host 0.0.0.0 --port "${PORT:-5000}"
fi

