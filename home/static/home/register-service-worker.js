if ('serviceWorker' in navigator) {
    const script = document.currentScript;
    const workerUrl = script.dataset.serviceWorker || '/service-worker.js';
    const scope = script.dataset.scope || '/';

    window.addEventListener('load', () => {
        navigator.serviceWorker.register(workerUrl, { scope })
            .catch((error) => {
                console.error('Não foi possível registrar o service worker:', error);
            });
    });
}
