from django.db import models
from django.utils import timezone

class PDFOperation(models.Model):
    OPERATION_CHOICES = [
        ('merge', 'Mesclar PDFs'),
        ('split', 'Dividir PDF'),
        ('ocr', 'OCR'),
        ('word_to_pdf', 'Word para PDF'),
        ('compress', 'Comprimir'),
        ('watermark', 'Marca d\'água'),
        ('rotate', 'Rotacionar'),
    ]
    
    operation_type = models.CharField(max_length=20, choices=OPERATION_CHOICES)
    input_files = models.TextField()  # JSON com nomes dos arquivos
    output_file = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=timezone.now)
    file_size = models.IntegerField(default=0)  # em bytes
    processing_time = models.FloatField(default=0)  # em segundos
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Operação PDF'
        verbose_name_plural = 'Operações PDF'
    
    def __str__(self):
        return f"{self.get_operation_type_display()} - {self.created_at.strftime('%d/%m/%Y %H:%M')}"
