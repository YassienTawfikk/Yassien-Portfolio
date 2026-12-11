document.querySelectorAll('[data-defence-player]').forEach(container => {
    const playButton = container.querySelector('[data-defence-play]');
    const frame = container.querySelector('.grad-video-frame');
    const poster = frame.querySelector('.grad-video-poster');
    const modal = container.closest('.modal');

    playButton.addEventListener('click', () => {
        const player = document.createElement('iframe');
        player.src = playButton.dataset.videoUrl;
        player.title = 'Graduation defence video';
        player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        player.referrerPolicy = 'strict-origin-when-cross-origin';
        player.allowFullscreen = true;
        frame.appendChild(player);
        poster.hidden = true;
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
        frame.querySelector('iframe')?.remove();
        poster.hidden = false;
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
