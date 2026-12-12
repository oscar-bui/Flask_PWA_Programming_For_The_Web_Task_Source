'use strict';
const connectionStatus = document.getElementById('connection-status');
function updateConnection() {
    connectionStatus.textContent = navigator.onLine ? '' : 'Offline: previously visited pages may still be available.';
}
window.addEventListener('online', updateConnection);
window.addEventListener('offline', updateConnection);
updateConnection();
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/serviceworker.js').catch(error => {
            console.warn('Service worker registration failed:', error);
        });
    });
}
