#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    cp ".env.example" ".env"
    echo "Se creó .env desde .env.example"
fi

docker compose up -d --build
echo "SuMuesa-Web levantado en http://localhost:8000/"