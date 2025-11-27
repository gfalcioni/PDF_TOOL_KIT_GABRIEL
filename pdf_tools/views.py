from django.shortcuts import render, redirect
from django.http import FileResponse, JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.conf import settings
from django.db.models import Sum, Count
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from docx2pdf import convert
import os
import time
import json
from pathlib import Path
import tempfile
import shutil
from .models import PDFOperation

#Definindo o caminho das bibilotecas instaladas no computador
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"



def cleanup_temp_files(older_than_hours=1):
    """Limpar arquivos temporários antigos da pasta media"""
    try:
        media_path = Path(settings.MEDIA_ROOT)
        current_time = time.time()
        
        for file_path in media_path.glob('temp_*'):
            if file_path.is_file():
                file_age = current_time - file_path.stat().st_mtime
                if file_age > (older_than_hours * 3600):
                    file_path.unlink()
    except Exception as e:
        print(f"Erro ao limpar arquivos temporários: {e}")


def save_uploaded_file_temp(uploaded_file):
    """Salvar arquivo uploadado temporariamente e retornar o caminho"""
    temp_filename = f'temp_{int(time.time())}_{uploaded_file.name}'
    temp_path = settings.MEDIA_ROOT / temp_filename
    
    with open(temp_path, 'wb') as temp_file:
        for chunk in uploaded_file.chunks():
            temp_file.write(chunk)
    
    return temp_path


def home(request):
    """Dashboard principal"""
    # Limpar arquivos temporários antigos
    cleanup_temp_files(older_than_hours=1)
    
    stats = {
        'total_operations': PDFOperation.objects.count(),
        'total_size': PDFOperation.objects.aggregate(Sum('file_size'))['file_size__sum'] or 0,
        'recent_operations': PDFOperation.objects.all()[:10],
        'operations_by_type': PDFOperation.objects.values('operation_type').annotate(count=Count('id'))
    }
    return render(request, 'home.html', {'stats': stats})


def merge_pdfs_view(request):
    """Mesclar múltiplos PDFs"""
    if request.method == 'POST':
        files = request.FILES.getlist('files')
        
        if len(files) < 2:
            messages.error(request, 'Selecione pelo menos 2 arquivos PDF')
            return redirect('merge_pdfs')
        
        start_time = time.time()
        
        try:
            merger = PdfMerger()
            file_names = []
            
            for file in files:
                file_names.append(file.name)
                merger.append(file)
            
            output_filename = f'merged_{int(time.time())}.pdf'
            output_path = settings.MEDIA_ROOT / output_filename
            
            with open(output_path, 'wb') as output_file:
                merger.write(output_file)
            
            merger.close()
            
            # Salvar operação no banco
            PDFOperation.objects.create(
                operation_type='merge',
                input_files=json.dumps(file_names),
                output_file=output_filename,
                file_size=output_path.stat().st_size,
                processing_time=time.time() - start_time
            )
            
            messages.success(request, f'PDFs mesclados com sucesso! ({len(files)} arquivos)')
            return FileResponse(open(output_path, 'rb'), as_attachment=True, filename=output_filename)
            
        except Exception as e:
            messages.error(request, f'Erro ao mesclar PDFs: {str(e)}')
            return redirect('merge_pdfs')
    
    return render(request, 'merge_pdfs.html')


def split_pdf_view(request):
    """Dividir PDF em páginas individuais"""
    if request.method == 'POST':
        file = request.FILES.get('file')
        pages_option = request.POST.get('pages_option', 'all')
        
        if not file:
            messages.error(request, 'Selecione um arquivo PDF')
            return redirect('split_pdf')
        
        start_time = time.time()
        
        try:
            reader = PdfReader(file)
            total_pages = len(reader.pages)
            
            # Criar pasta temporária para os arquivos
            output_folder = settings.MEDIA_ROOT / f'split_{int(time.time())}'
            output_folder.mkdir(exist_ok=True)
            
            if pages_option == 'all':
                # Dividir todas as páginas
                for i, page in enumerate(reader.pages):
                    writer = PdfWriter()
                    writer.add_page(page)
                    
                    output_filename = output_folder / f'page_{i+1}.pdf'
                    with open(output_filename, 'wb') as output_file:
                        writer.write(output_file)
            
            elif pages_option == 'range':
                start_page = int(request.POST.get('start_page', 1)) - 1
                end_page = int(request.POST.get('end_page', total_pages))
                
                writer = PdfWriter()
                for i in range(start_page, end_page):
                    writer.add_page(reader.pages[i])
                
                output_filename = output_folder / f'pages_{start_page+1}_to_{end_page}.pdf'
                with open(output_filename, 'wb') as output_file:
                    writer.write(output_file)
            
            # Criar ZIP com os arquivos
            import zipfile
            zip_filename = f'split_{int(time.time())}.zip'
            zip_path = settings.MEDIA_ROOT / zip_filename
            
            with zipfile.ZipFile(zip_path, 'w') as zipf:
                for file in output_folder.glob('*.pdf'):
                    zipf.write(file, file.name)
            
            # Salvar operação
            PDFOperation.objects.create(
                operation_type='split',
                input_files=json.dumps([file.name]),
                output_file=zip_filename,
                file_size=zip_path.stat().st_size,
                processing_time=time.time() - start_time
            )
            
            messages.success(request, f'PDF dividido com sucesso! ({total_pages} páginas)')
            return FileResponse(open(zip_path, 'rb'), as_attachment=True, filename=zip_filename)
            
        except Exception as e:
            messages.error(request, f'Erro ao dividir PDF: {str(e)}')
            return redirect('split_pdf')
    
    return render(request, 'split_pdf.html')


def ocr_pdf_view(request):
    """OCR profissional usando OCRmyPDF"""
    if request.method == 'POST':
        file = request.FILES.get('file')
        languages = request.POST.getlist('language')
        
        if not file:
            messages.error(request, 'Selecione um arquivo PDF')
            return redirect('ocr_pdf')
        
        if not languages:
            languages = ['por']
        
        start_time = time.time()
        temp_input_path = None
        output_path = None
        
        try:
            import ocrmypdf
            
            # Salvar arquivo de entrada
            temp_input_path = settings.MEDIA_ROOT / f'temp_input_{int(time.time())}_{file.name}'
            with open(temp_input_path, 'wb') as temp_file:
                for chunk in file.chunks():
                    temp_file.write(chunk)
            
            # Definir arquivo de saída
            output_filename = f'ocr_searchable_{int(time.time())}.pdf'
            output_path = settings.MEDIA_ROOT / output_filename
            
            # Combinar linguagens (ex: 'por+eng' para português e inglês)
            lang_string = '+'.join(languages)
            
            # Processar com OCRmyPDF
            ocrmypdf.ocr(
                input_file=str(temp_input_path),
                output_file=str(output_path),
                language=lang_string,
                deskew=True,              # Corrigir inclinação
                rotate_pages=True,        # Rotacionar automaticamente
                remove_background=False,  # Manter fundo
                optimize=1,               # Otimizar tamanho
                output_type='pdfa',       # PDF/A padrão
                image_dpi=300,            # Alta qualidade
                jpeg_quality=95,
                png_quality=95,
                jobs=4,                   # Processos paralelos
                use_threads=True,
                progress_bar=False
            )
            
            # Salvar operação
            PDFOperation.objects.create(
                operation_type='ocr',
                input_files=json.dumps([file.name]),
                output_file=output_filename,
                file_size=output_path.stat().st_size,
                processing_time=time.time() - start_time
            )
            
            messages.success(
                request,
                f'✅ PDF pesquisável criado! Idiomas: {", ".join(languages)}'
            )
            
            response = FileResponse(
                open(output_path, 'rb'),
                as_attachment=True,
                filename=output_filename
            )
            
            if temp_input_path and temp_input_path.exists():
                temp_input_path.unlink()
            
            return response
            
        except Exception as e:
            messages.error(request, f'Erro no OCR: {str(e)}')
            if temp_input_path and temp_input_path.exists():
                temp_input_path.unlink()
            if output_path and output_path.exists():
                output_path.unlink()
            return redirect('ocr_pdf')
    
    return render(request, 'ocr_pdf.html')


def word_to_pdf_view(request):
    """Converter Word para PDF"""
    if request.method == 'POST':
        file = request.FILES.get('file')
        
        if not file or not file.name.endswith(('.doc', '.docx')):
            messages.error(request, 'Selecione um arquivo Word (.doc ou .docx)')
            return redirect('word_to_pdf')
        
        start_time = time.time()
        input_path = None
        output_path = None
        
        try:
            # Salvar arquivo de entrada temporariamente
            input_path = settings.MEDIA_ROOT / f'temp_input_{int(time.time())}_{file.name}'
            with open(input_path, 'wb') as f:
                for chunk in file.chunks():
                    f.write(chunk)
            
            # Definir caminho de saída
            output_filename = f'{Path(file.name).stem}_{int(time.time())}.pdf'
            output_path = settings.MEDIA_ROOT / output_filename
            
            # Converter
            convert(str(input_path), str(output_path))
            
            # Salvar operação
            PDFOperation.objects.create(
                operation_type='word_to_pdf',
                input_files=json.dumps([file.name]),
                output_file=output_filename,
                file_size=output_path.stat().st_size,
                processing_time=time.time() - start_time
            )
            
            messages.success(request, 'Documento convertido com sucesso!')
            
            # Retornar arquivo
            response = FileResponse(open(output_path, 'rb'), as_attachment=True, filename=output_filename)
            
            # Limpar arquivo temporário de entrada
            if input_path and input_path.exists():
                input_path.unlink()
            
            return response
            
        except Exception as e:
            messages.error(request, f'Erro ao converter: {str(e)}')
            # Limpar arquivos temporários em caso de erro
            if input_path and input_path.exists():
                input_path.unlink()
            if output_path and output_path.exists():
                output_path.unlink()
            return redirect('word_to_pdf')
    
    return render(request, 'word_to_pdf.html')


def history_view(request):
    """Histórico de operações"""
    operations = PDFOperation.objects.all()[:50]
    return render(request, 'history.html', {'operations': operations})
