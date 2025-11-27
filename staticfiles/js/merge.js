document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('fileInput');
    const fileList = document.getElementById('fileList');
    const dropZone = document.querySelector('.drop-zone');

    if (!fileInput || !fileList || !dropZone) return;

    // Setup drag and drop
    setupDragAndDrop(dropZone, fileInput);

    // Handle file selection
    fileInput.addEventListener('change', function() {
        displayFiles(this.files);
    });

    function displayFiles(files) {
        fileList.innerHTML = '';
        
        if (files.length === 0) return;

        Array.from(files).forEach((file, index) => {
            if (!validateFileSize(file)) return;
            if (!validateFileType(file, config.allowedPdfTypes)) return;

            const div = document.createElement('div');
            div.className = 'file-item';
            div.innerHTML = `
                <span>📄 ${file.name}</span>
                <span>${formatFileSize(file.size)}</span>
            `;
            fileList.appendChild(div);
        });

        if (files.length < 2) {
            const warning = document.createElement('div');
            warning.className = 'alert alert-error';
            warning.style.marginTop = '20px';
            warning.textContent = 'Selecione pelo menos 2 arquivos PDF para mesclar';
            fileList.appendChild(warning);
        }
    }
});