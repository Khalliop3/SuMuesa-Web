@echo off
cd /d "%~dp0"

if not exist ".env" (
    if exist ".env.example" (
        copy ".env.example" ".env" >nul
    )
)

docker compose up -d --build
timeout /t 3 /nobreak >nul
start "" "http://localhost:8000/"