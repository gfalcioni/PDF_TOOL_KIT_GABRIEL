@echo off
cls
color 0A
echo ============================================
echo   PDF TOOLKIT - SETUP COM UV
echo ============================================
echo.

echo [1/7] Criando ambiente virtual com uv...
uv venv
echo ✅ Ambiente virtual criado!
echo.

echo [2/7] Instalando dependencias com uv (ultra rapido!)...
uv pip install Django PyPDF2 pytesseract pdf2image Pillow python-docx docx2pdf
echo ✅ Dependencias instaladas!
echo.

echo [3/7] Instalando Tesseract OCR...
echo.
echo ⚠️  IMPORTANTE: Instale o Tesseract manualmente:
echo    1. Baixe: https://github.com/UB-Mannheim/tesseract/wiki
echo    2. Instale em: C:\Program Files\Tesseract-OCR
echo    3. Adicione ao PATH do sistema
echo.
echo    Pressione qualquer tecla apos instalar...
pause >nul
echo.

echo [4/7] Instalando Poppler (para pdf2image)...
echo.
echo ⚠️  IMPORTANTE: Instale o Poppler manualmente:
echo    1. Baixe: https://github.com/oschwartz10612/poppler-windows/releases
echo    2. Extraia em: C:\poppler
echo    3. Adicione C:\poppler\Library\bin ao PATH
echo.
echo    Pressione qualquer tecla apos instalar...
pause >nul
echo.

echo [5/7] Criando projeto Django com uv...
uv run django-admin startproject pdf_toolkit .
echo ✅ Projeto criado!
echo.

echo [6/7] Criando app pdf_tools...
uv run python manage.py startapp pdf_tools
mkdir media 2>nul
mkdir templates 2>nul
mkdir static 2>nul
echo ✅ Estrutura criada!
echo.

echo [7/7] Aplicando migracoes com uv...
uv run python manage.py makemigrations
uv run python manage.py migrate
echo ✅ Banco de dados configurado!
echo.

echo ============================================
echo   ✅ SETUP CONCLUIDO COM UV!
echo ============================================
echo.
echo Para rodar o servidor:
echo   uv run python manage.py runserver
echo.
echo Ou use o script pronto:
echo   run.bat
echo.
echo Acesse: http://127.0.0.1:8000
echo.
pause
