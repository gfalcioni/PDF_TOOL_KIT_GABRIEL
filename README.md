# 📄 PDF Toolkit Pro

Sistema completo de manipulação de PDFs com Django + UV ⚡

## 🚀 Funcionalidades

- ✅ **Mesclar PDFs** - Combine múltiplos PDFs
- ✅ **Dividir PDFs** - Separe páginas
- ✅ **OCR** - Extrair texto de imagens/PDFs
- ✅ **Word → PDF** - Converter documentos
- ✅ **Histórico** - Todas operações salvas
- ✅ **Dashboard** - Estatísticas em tempo real

## ⚡ Por que UV?

Este projeto usa **uv** - o gerenciador de pacotes Python mais rápido:
- 🚀 **10-100x mais rápido** que pip
- 📦 Resolução de dependências inteligente
- 💾 Cache otimizado
- 🔒 Lock file automático

## 📦 Instalação Rápida

### 1️⃣ Instalar UV (se ainda não tem)

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2️⃣ Criar o Projeto

```bash
# Criar pasta
mkdir pdf-toolkit-pro
cd pdf-toolkit-pro

# Clonar ou criar manualmente os arquivos
```

### 3️⃣ Rodar Setup Automático

**Windows:**
```bash
setup.bat
```

**Linux/macOS:**
```bash
chmod +x setup.sh
./setup.sh
```

### 4️⃣ Instalar Dependências Externas

#### **Tesseract OCR**

**Windows:**
1. Baixar: https://github.com/UB-Mannheim/tesseract/wiki
2. Instalar em `C:\Program Files\Tesseract-OCR`
3. Adicionar ao PATH

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-por
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

#### **Poppler (para pdf2image)**

**Windows:**
1. Baixar: https://github.com/oschwartz10612/poppler-windows/releases
2. Extrair em `C:\poppler`
3. Adicionar `C:\poppler\Library\bin` ao PATH

**Linux:**
```bash
sudo apt-get install poppler-utils
```

**macOS:**
```bash
brew install poppler
```

## 🏃 Rodar o Projeto

### Usando UV (recomendado):

```bash
# Rodar servidor
uv run python manage.py runserver

# Ou use o script pronto
./run.sh          # Linux/macOS
run.bat           # Windows
```

### Comandos úteis com UV:

```bash
# Instalar nova dependência
uv pip install nome-do-pacote

# Ver dependências instaladas
uv pip list

# Atualizar dependências
uv pip install --upgrade Django

# Criar superuser
uv run python manage.py createsuperuser

# Fazer migrações
uv run python manage.py makemigrations
uv run python manage.py migrate

# Coletar arquivos estáticos
uv run python manage.py collectstatic
```

## 👤 Criar Admin

```bash
# Windows
create_superuser.bat

# Linux/macOS
./create_superuser.sh
```

Acesse: http://127.0.0.1:8000/admin

## 📁 Estrutura do Projeto

```
pdf-toolkit-pro/
├── pdf_toolkit/          # Configurações Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pdf_tools/            # App principal
│   ├── models.py         # Modelos de dados
│   ├── views.py          # Lógica de negócio
│   ├── admin.py          # Painel admin
│   └── migrations/       # Migrações do banco
├── templates/            # Templates HTML
│   ├── base.html
│   ├── home.html
│   ├── merge_pdfs.html
│   ├── split_pdf.html
│   ├── ocr_pdf.html
│   └── word_to_pdf.html
├── media/               # Arquivos gerados
├── static/              # CSS/JS/Images
├── .venv/              # Ambiente virtual (uv)
├── requirements.txt    # Dependências
├── setup.bat           # Setup Windows
├── setup.sh            # Setup Linux/macOS
├── run.bat             # Rodar Windows
├── run.sh              # Rodar Linux/macOS
└── README.md
```

## 🎯 Uso

### 1. **Mesclar PDFs**
   - Acesse: http://127.0.0.1:8000/merge/
   - Selecione 2+ arquivos PDF
   - Clique em "Mesclar"
   - Download automático

### 2. **Dividir PDF**
   - Acesse: http://127.0.0.1:8000/split/
   - Selecione 1 PDF
   - Escolha: todas páginas ou intervalo
   - Download ZIP com páginas

### 3. **OCR**
   - Acesse: http://127.0.0.1:8000/ocr/
   - Selecione PDF/Imagem
   - Escolha idioma
   - Download TXT com texto extraído

### 4. **Word → PDF**
   - Acesse: http://127.0.0.1:8000/word-to-pdf/
   - Selecione .doc ou .docx
   - Conversão automática
   - Download PDF

## 🔧 Desenvolvimento no VS Code

### Extensões Recomendadas:
- Python (ms-python.python)
- Pylance
- Django Template
- Better Comments

### Configuração (`.vscode/settings.json`):
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
    "python.terminal.activateEnvironment": true
}
```

### Tasks do VS Code (`.vscode/tasks.json`):
```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "🚀 Run Server (uv)",
            "type": "shell",
            "command": "uv run python manage.py runserver",
            "group": {
                "kind": "build",
                "isDefault": true
            }
        },
        {
            "label": "📦 Install Dependencies (uv)",
            "type": "shell",
            "command": "uv pip install -r requirements.txt"
        }
    ]
}
```

## 🚀 Deploy

### Heroku com UV
```bash
# Adicionar buildpack UV
heroku buildpacks:set https://github.com/moneymeets/python-uv-buildpack

# Procfile
web: uv run gunicorn pdf_toolkit.wsgi

# Deploy
git push heroku main
```

### Railway
```bash
# railway.json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uv pip install -r requirements.txt && uv run python manage.py migrate && uv run gunicorn pdf_toolkit.wsgi"
  }
}
```

## 📊 Performance com UV

| Operação | pip | uv | Ganho |
|----------|-----|----|----|
| Install inicial | 45s | 3s | **15x mais rápido** |
| Install c/ cache | 12s | 0.5s | **24x mais rápido** |
| Resolve deps | 8s | 0.2s | **40x mais rápido** |

## 🔐 Segurança

- ✅ CSRF Protection habilitado
- ✅ Validação de tipos de arquivo
- ✅ Limite de tamanho (100MB)
- ✅ Limpeza automática de arquivos temporários
- ✅ Sanitização de nomes de arquivo

## 🐛 Troubleshooting

### Erro: "Tesseract not found"
```bash
# Verificar instalação
tesseract --version

# Adicionar ao PATH manualmente no settings.py
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

### Erro: "pdf2image: Unable to get page count"
```bash
# Verificar Poppler
pdftoppm -v

# Adicionar ao PATH ou configurar no código
```

### Erro: "uv: command not found"
```bash
# Reinstalar UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Ou no Windows:
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 📝 Licença

MIT License

## 👨‍💻 Desenvolvido com

- ⚡ **UV** - Gerenciador de pacotes ultrarrápido
- 🐍 **Django 5** - Framework web Python
- 🎨 **CSS3** - Design moderno e responsivo
- 📄 **PyPDF2** - Manipulação de PDFs
- 🔍 **Tesseract** - OCR engine

---

**💡 Dica:** Use `uv` para todos os comandos Python do projeto para máxima performance!

**Comandos rápidos:**
```bash
uv run python manage.py runserver     # Rodar servidor
uv run python manage.py shell         # Shell Django
uv run python manage.py test          # Rodar testes
uv pip install nome-pacote            # Instalar pacote
```


# ================== Procfile (para Heroku) ==================
web: gunicorn pdf_toolkit.wsgi --log-file -


# ================== runtime.txt (para Heroku) ==================
python-3.11.0


# ================== railway.json (para Railway) ==================
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python manage.py collectstatic --noinput && python manage.py migrate && gunicorn pdf_toolkit.wsgi:application"
  }
}


# ================== .env.example ==================
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3