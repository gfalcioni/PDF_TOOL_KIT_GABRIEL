function toggleRangeInputs() {
    const option = document.getElementById('pagesOption').value;
    const rangeInputs = document.getElementById('rangeInputs');
    rangeInputs.style.display = option === 'range' ? 'block' : 'none';
}

document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('fileInput');
    const dropZone = document.querySelector('.drop-zone');

    if (!fileInput || !dropZone) return;

    // Setup drag and drop
    setupDragAndDrop(dropZone, fileInput);

    // Handle file selection
    fileInput.addEventListener('change', function() {
        const files = this.files;
        
        if (files.length > 0) {
            const file = files[0];
            
            if (!validateFileSize(file)) {
                this.value = '';
                return;
            }
            
            if (!validateFileType(file, config.allowedPdfTypes)) {
                this.value = '';
                return;
            }

            // Mostrar informações do arquivo
            const info = document.createElement('div');
            info.className = 'file-item';
            info.style.marginTop = '20px';
            info.innerHTML = `
                <span>📄 ${file.name}</span>
                <span>${formatFileSize(file.size)}</span>
            `;
            
            // Remover info anterior se existir
            const existingInfo = document.querySelector('.file-item');
            if (existingInfo) existingInfo.remove();
            
            dropZone.parentNode.insertBefore(info, dropZone.nextSibling);
        }
    });
});