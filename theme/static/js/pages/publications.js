document.addEventListener('DOMContentLoaded', () => {
    const paperModal = document.getElementById('paperModal');
    if (!paperModal || !window.bootstrap) return;

    const modal = bootstrap.Modal.getOrCreateInstance(paperModal);
    const title = document.getElementById('paperModalLabel');
    const download = document.getElementById('paperDownloadLink');
    const container = document.getElementById('pdf-container');
    const zoomWrapper = document.getElementById('zoom-wrapper');
    const pdfJsPath = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174';
    let loadingPdfJs = false;
    let trigger;

    document.querySelectorAll('[data-pdf-title]').forEach(link => {
        link.addEventListener('click', event => {
            if (event.button !== 0 || event.metaKey || event.ctrlKey ||
                event.shiftKey || event.altKey || event.defaultPrevented) return;

            event.preventDefault();
            modal.show(link);
        });
    });

    paperModal.addEventListener('show.bs.modal', event => {
        trigger = event.relatedTarget;
        title.textContent = trigger.dataset.pdfTitle;
        download.href = trigger.href;
        paperModal.querySelector('#pdf-fallback a').href = trigger.href;
        zoomWrapper.replaceChildren();

        if (loadingPdfJs || window.pdfjsLib) return;

        const style = document.createElement('link');
        style.rel = 'stylesheet';
        style.href = pdfJsPath + '/pdf_viewer.min.css';

        const script = document.createElement('script');
        script.src = pdfJsPath + '/pdf.min.js';
        loadingPdfJs = true;
        script.addEventListener('load', () => {
            window.pdfjsLib.GlobalWorkerOptions.workerSrc = pdfJsPath + '/pdf.worker.min.js';
            loadingPdfJs = false;
        });
        script.addEventListener('error', () => {
            loadingPdfJs = false;
        });
        document.head.append(style, script);
    });

    paperModal.addEventListener('shown.bs.modal', () => {
        window.loadPdfDocument(trigger.href);
        container.scrollTo(0, 0);
    });

    paperModal.addEventListener('hidden.bs.modal', () => {
        trigger.focus();
    });
});
