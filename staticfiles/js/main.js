// Configuração global
const config = {
    maxFileSize: 100 * 1024 * 1024, // 100MB
    allowedPdfTypes: ['application/pdf'],
    allowedImageTypes: ['image/jpeg', 'image/png', 'image/jpg'],
    allowedWordTypes: ['application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document']
};

// Função para formatar tamanho de arquivo
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// Validar tamanho do arquivo
function validateFileSize(file) {
    if (file.size > config.maxFileSize) {
        alert(`Arquivo muito grande! Máximo: ${formatFileSize(config.maxFileSize)}`);
        return false;
    }
    return true;
}

// Validar tipo de arquivo
function validateFileType(file, allowedTypes) {
    if (!allowedTypes.includes(file.type)) {
        alert('Tipo de arquivo não suportado!');
        return false;
    }
    return true;
}

// Drag and drop handler
function setupDragAndDrop(dropZone, fileInput) {
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => {
            dropZone.classList.add('dragover');
        }, false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => {
            dropZone.classList.remove('dragover');
        }, false);
    });

    dropZone.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        fileInput.files = files;
        
        // Disparar evento change
        const event = new Event('change', { bubbles: true });
        fileInput.dispatchEvent(event);
    }, false);
}

// Auto-fechar alertas após 5 segundos
document.addEventListener('DOMContentLoaded', () => {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.animation = 'slideIn 0.3s ease reverse';
            setTimeout(() => {
                alert.remove();
            }, 300);
        }, 5000);
    });
});