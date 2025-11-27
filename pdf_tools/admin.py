from django.contrib import admin
from .models import PDFOperation

@admin.register(PDFOperation)
class PDFOperationAdmin(admin.ModelAdmin):
    list_display = ['operation_type', 'output_file', 'created_at', 'file_size_mb', 'processing_time']
    list_filter = ['operation_type', 'created_at']
    search_fields = ['output_file', 'input_files']
    readonly_fields = ['created_at']
    
    def file_size_mb(self, obj):
        return f"{obj.file_size / (1024*1024):.2f} MB"
    file_size_mb.short_description = 'Tamanho'