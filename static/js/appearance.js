document.addEventListener('DOMContentLoaded', () => {
    const menus = document.querySelectorAll('nav details');
    menus.forEach(menu => {
        menu.addEventListener('pointerleave', event => {
            if (event.pointerType === 'mouse' && !menu.contains(document.activeElement))
                menu.open = false;
        });
        menu.addEventListener('focusout', event => {
            if (!menu.contains(event.relatedTarget))
                menu.open = false;
        });
        menu.addEventListener('keydown', event => {
            if (event.key === 'Escape' && menu.open) {
                menu.open = false;
                menu.querySelector('summary').focus();
            }
        });
    });
    const icons = {
        linkedin: 'M3 3h18v18H3z M6 9v9h3V9z M6 6v2h3V6z M11 9v9h3v-5c0-2 3-2 3 0v5h3v-6c0-4-4-4-6-2V9z',
        scholar: 'M12 2 0 9l12 7 12-7z M5 13v5l7 4 7-4v-5l-7 4z',
        github: 'M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.86c-2.78.6-3.37-1.18-3.37-1.18-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.64-1.34-2.22-.25-4.56-1.11-4.56-4.95 0-1.09.39-1.99 1.03-2.69-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.03a9.58 9.58 0 0 1 5 0c1.91-1.3 2.75-1.03 2.75-1.03.55 1.38.2 2.4.1 2.65.64.7 1.03 1.6 1.03 2.69 0 3.85-2.34 4.7-4.57 4.95.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2z',
        mail: 'M2 4h20v16H2z M3 6l9 7 9-7v2l-9 7-9-7z'
    };
    document.querySelectorAll('.bio a[href]').forEach(a => {
        const url = a.getAttribute('href');
        const kind = url.startsWith('mailto:') ? 'mail' : /(^|\.)linkedin\.com$/.test(a.hostname) ? 'linkedin' : /(^|\.)github\.com$/.test(a.hostname) ? 'github' : /^scholar\.google\./.test(a.hostname) ? 'scholar' : null;
        if (!kind)
            return;
        const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        svg.setAttribute('viewBox', '0 0 24 24');
        svg.setAttribute('aria-hidden', 'true');
        svg.setAttribute('focusable', 'false');
        const path = document.createElementNS(svg.namespaceURI, 'path');
        path.setAttribute('d', icons[kind]);
        path.setAttribute('fill-rule', 'evenodd');
        svg.append(path);
        a.prepend(svg);
        a.classList.add('profile-link');
    });
});
