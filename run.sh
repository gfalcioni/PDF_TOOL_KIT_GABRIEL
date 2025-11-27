#!/bin/bash

echo "🚀 Iniciando PDF Toolkit com uv..."
uv run python manage.py runserver 0.0.0.0:8000


# ================== run.bat (Windows) ==================
@echo off
echo 🚀 Iniciando PDF Toolkit com uv...
uv run python manage.py runserver 0.0.0.0:8000


# ================== create_superuser.sh ==================
#!/bin/bash

echo "👤 Criando superusuário com uv..."
uv run python manage.py createsuperuser


# ================== create_superuser.bat ==================
@echo off
echo 👤 Criando superusuário com uv...
uv run python manage.py createsuperuser