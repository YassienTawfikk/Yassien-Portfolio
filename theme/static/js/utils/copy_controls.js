document.addEventListener('DOMContentLoaded', function () {
    const copyBtns = document.querySelectorAll('.copy-btn, [data-copy-target]');
    copyBtns.forEach(button => {
        const icon = button.querySelector('i');
        const originalIconClass = icon.className;
        const feedback = button.parentElement.querySelector('.copy-feedback');
        const hint = button.parentElement.querySelector('.mcp-copy-hint');
        const instructions = hint?.textContent;
        const target = button.dataset.copyTarget ? document.getElementById(button.dataset.copyTarget) : null;
        const text = target?.textContent ?? button.dataset.text;
        let feedbackTimer;
        let hintTimer;

        function showCopyFeedback(copied, message) {
            clearTimeout(feedbackTimer);
            button.classList.toggle('copied', copied);
            icon.className = copied ? 'fa-solid fa-check' : originalIconClass;
            feedback.textContent = message;
            if (hint) {
                clearTimeout(hintTimer);
                hint.textContent = copied ? instructions : message;
                button.classList.add('suppress-copy-hint');
                hint.classList.add('visible');
                hintTimer = setTimeout(() => hint.classList.remove('visible'), copied ? 2000 : 4000);
            }

            feedbackTimer = setTimeout(() => {
                button.classList.remove('copied');
                icon.className = originalIconClass;
                feedback.textContent = '';
                if (hint) hint.textContent = instructions;
            }, target ? 4000 : 2000);
        }

        if (hint) {
            const restoreHint = () => button.classList.remove('suppress-copy-hint');
            button.addEventListener('pointerenter', restoreHint);
            button.addEventListener('focus', restoreHint);
        }

        button.addEventListener('click', async () => {
            try {
                await navigator.clipboard.writeText(text);
                const message = button.dataset.copySuccess || 'Copied!';
                showCopyFeedback(true, instructions ? `${message} ${instructions}` : message);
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
