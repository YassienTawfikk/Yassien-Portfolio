document.querySelectorAll('[data-defence-player]').forEach(container => {
    const playButton = container.querySelector('[data-defence-play]');
    const modal = container.closest('.modal');

    playButton.addEventListener('click', () => {
        const player = document.createElement('iframe');
        player.src = playButton.dataset.videoUrl;
        player.title = 'Graduation defence video';
        player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        player.referrerPolicy = 'strict-origin-when-cross-origin';
        player.allowFullscreen = true;
        container.appendChild(player);
        playButton.hidden = true;
        player.focus();
    });

    if (!modal) return;

    let trigger;
    let scrollPosition;

    modal.addEventListener('show.bs.modal', event => {
        trigger = event.relatedTarget;
        scrollPosition = { left: window.scrollX, top: window.scrollY };
    });

    modal.addEventListener('hide.bs.modal', () => {
        container.querySelector('iframe')?.remove();
        playButton.hidden = false;
    });

    modal.addEventListener('hidden.bs.modal', () => {
        modal.querySelector('.modal-body').scrollTop = 0;
        requestAnimationFrame(() => {
            trigger?.focus({ preventScroll: true });
            window.scrollTo({ ...scrollPosition, behavior: 'instant' });
        });
    });
});
