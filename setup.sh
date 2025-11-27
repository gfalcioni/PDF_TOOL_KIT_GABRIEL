#!/bin/bash

echo "============================================"
echo "  PDF TOOLKIT - SETUP COM UV"
echo "============================================"
echo ""

# Cores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}[1/7]${NC} Criando ambiente virtual com uv..."
uv venv

echo -e "${BLUE}[2/7]${NC} Instalando dependências com uv (super rápido!)..."
uv pip install Django PyPDF2 pytesseract pdf2image Pillow python-docx docx2pdf

echo -e "${BLUE}[3/7]${NC} Instalando Tesseract OCR..."
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    if ! command -v brew &> /dev/null; then
        echo -e "${YELLOW}⚠️  Homebrew não encontrado. Instale: https://brew.sh${NC}"
    else
        brew install tesseract tesseract-lang poppler
    fi
else
    # Linux (Ubuntu/Debian)
    sudo apt-get update
    sudo apt-get install -y tesseract-ocr tesseract-ocr-por poppler-utils
fi

echo -e "${BLUE}[4/7]${NC} Criando projeto Django..."
uv run django-admin startproject pdf_toolkit .

echo -e "${BLUE}[5/7]${NC} Criando app pdf_tools..."
uv run python manage.py startapp pdf_tools

echo -e "${BLUE}[6/7]${NC} Criando estrutura de pastas..."
mkdir -p media templates static

echo -e "${BLUE}[7/7]${NC} Aplicando migrações..."
uv run python manage.py makemigrations
uv run python manage.py migrate

echo ""
echo -e "${GREEN}============================================${NC}"
echo -e "${GREEN}  ✅ SETUP CONCLUÍDO COM UV!${NC}"
echo -e "${GREEN}============================================${NC}"
echo ""
echo -e "Para rodar o servidor:"
echo -e "  ${YELLOW}uv run python manage.py runserver${NC}"
echo ""
echo -e "Ou use o script pronto:"
echo -e "  ${YELLOW}./run.sh${NC}"
echo ""
echo -e "Acesse: ${BLUE}http://127.0.0.1:8000${NC}"
echo ""
