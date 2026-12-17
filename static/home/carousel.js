// Carrossel de fotos do topo da página inicial.
// Rolagem nativa com scroll-snap (arrastar no celular) + botões, teclado
// e avanço automático. O autoplay só para de vez pelo botão de pausa; hover e
// foco por teclado pausam temporariamente, e interações manuais reiniciam o
// tempo. Com prefers-reduced-motion a troca é instantânea, sem animação.
(() => {
    const INTERVAL_MS = 5000;

    document.querySelectorAll('[data-carousel]').forEach((root) => {
        const track = root.querySelector('[data-carousel-track]');
        const slides = Array.from(track.children);
        const current = root.querySelector('[data-carousel-current]');
        const toggle = root.querySelector('[data-carousel-toggle]');
        const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

        let index = 0;
        let playing = true;
        let hovering = false;
        let keyboardFocus = false;
        let timer = null;

        const offsetOf = (slide) => slide.offsetLeft - slides[0].offsetLeft;

        const render = () => { current.textContent = String(index + 1); };

        let target = null; // posição de destino de uma rolagem disparada por código

        const goTo = (next) => {
            index = (next + slides.length) % slides.length;
            target = offsetOf(slides[index]);
            render();
            track.scrollTo({ left: target, behavior: reduceMotion ? 'instant' : 'smooth' });
        };

        const schedule = () => {
            clearInterval(timer);
            if (playing && !hovering && !keyboardFocus && !document.hidden) {
                timer = setInterval(() => goTo(index + 1), INTERVAL_MS);
            }
        };

        const setPlaying = (value) => {
            playing = value;
            toggle.textContent = playing ? '❚❚' : '▶';
            toggle.setAttribute('aria-label', playing ? 'Pausar apresentação' : 'Retomar apresentação');
            schedule();
        };

        // Sincroniza o contador quando o usuário arrasta (scroll nativo).
        // (debounce em vez de 'scrollend', que o Safari não suporta).
        let settle = null;
        track.addEventListener('scroll', () => {
            clearTimeout(settle);
            settle = setTimeout(() => {
                if (target !== null) {
                    // Rolagem por botão/teclado: só libera quando chegar ao destino.
                    if (Math.abs(track.scrollLeft - target) <= 2) target = null;
                    return;
                }
                index = Math.min(slides.length - 1, Math.round(track.scrollLeft / track.clientWidth));
                render();
            }, 150);
        }, { passive: true });

        root.querySelector('[data-carousel-prev]').addEventListener('click', () => { goTo(index - 1); schedule(); });
        root.querySelector('[data-carousel-next]').addEventListener('click', () => { goTo(index + 1); schedule(); });
        toggle.addEventListener('click', () => setPlaying(!playing));

        track.addEventListener('keydown', (event) => {
            if (event.key === 'ArrowRight') { event.preventDefault(); goTo(index + 1); schedule(); }
            if (event.key === 'ArrowLeft') { event.preventDefault(); goTo(index - 1); schedule(); }
        });

        root.addEventListener('mouseenter', () => { hovering = true; schedule(); });
        root.addEventListener('mouseleave', () => { hovering = false; schedule(); });
        // Pausa enquanto o foco de teclado está no carrossel (não após clique).
        root.addEventListener('focusin', (event) => {
            keyboardFocus = event.target.matches(':focus-visible');
            schedule();
        });
        root.addEventListener('focusout', () => { keyboardFocus = false; schedule(); });
        // Interação manual (arrastar, toque, roda do mouse) cancela a rolagem em curso e
        // reinicia a contagem do autoplay, sem desligá-lo.
        const takeOver = () => { target = null; schedule(); };
        track.addEventListener('pointerdown', takeOver);
        track.addEventListener('touchstart', takeOver, { passive: true });
        track.addEventListener('wheel', takeOver, { passive: true });
        document.addEventListener('visibilitychange', schedule);

        setPlaying(playing);
    });
})();
