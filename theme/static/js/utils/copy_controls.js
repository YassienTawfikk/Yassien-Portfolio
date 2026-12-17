document.addEventListener('DOMContentLoaded', function () {
    const copyBtns = document.querySelectorAll('.copy-btn, [data-copy-target]');
    copyBtns.forEach(button => {
        const icon = button.querySelector('i');
        const originalIconClass = icon.className;
        const feedback = button.parentElement.querySelector('.copy-feedback');
        const target = button.dataset.copyTarget ? document.getElementById(button.dataset.copyTarget) : null;
        const text = target?.textContent ?? button.dataset.text;
        let feedbackTimer;

        function showCopyFeedback(copied, message) {
            clearTimeout(feedbackTimer);
            button.classList.toggle('copied', copied);
            icon.className = copied ? 'fa-solid fa-check' : originalIconClass;
            feedback.textContent = message;
            feedbackTimer = setTimeout(() => {
                button.classList.remove('copied');
                icon.className = originalIconClass;
                feedback.textContent = '';
            }, target ? 4000 : 2000);
        }

        button.addEventListener('click', async () => {
            try {
                await navigator.clipboard.writeText(text);
                showCopyFeedback(true, button.dataset.copySuccess || 'Copied!');
            } catch {
                if (!target) return;
                const selection = window.getSelection();
                const range = document.createRange();
                range.selectNodeContents(target);
                selection.removeAllRanges();
                selection.addRange(range);
                showCopyFeedback(false, button.dataset.copyFallback);
            }
        });
    });
});
