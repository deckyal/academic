(() => {
    'use strict';
    const index = document.getElementById('search-index');
    const query = document.getElementById('search-query');
    const category = document.getElementById('search-category');
    const results = document.getElementById('search-results');
    const count = document.getElementById('search-count');
    if (!index || !query || !category || !results || !count) return;
    const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    const entries = Array.from(index.content.children, node => ({
        title: node.querySelector('.index-title').textContent.trim(),
        summary: node.querySelector('.index-summary').textContent.trim(),
        text: node.querySelector('.index-text').textContent,
        category: node.dataset.category,
        url: node.dataset.url,
        publication: node.dataset.publication
    }));
    for (const name of [...new Set(entries.map(entry => entry.category))].sort()) {
        const option = document.createElement('option');
        option.value = name;
        option.textContent = name;
        category.append(option);
    }
    function render() {
        const words = normalize(query.value).trim().split(/\s+/).filter(Boolean);
        results.replaceChildren();
        if (!words.length && !category.value) {
            count.textContent = 'Enter keywords or select a category.';
            return;
        }
        const matches = entries.filter(entry => {
            const haystack = normalize([entry.title, entry.summary, entry.text, entry.category].join(' '));
            return (!category.value || entry.category === category.value) && words.every(word => haystack.includes(word));
        }).map(entry => ({ entry, score: words.reduce((score, word) => score + (normalize(entry.title).includes(word) ? 5 : 0) + (normalize(entry.summary).includes(word) ? 2 : 0), 0) }));
        matches.sort((a, b) => b.score - a.score || a.entry.title.localeCompare(b.entry.title));
        count.textContent = `${matches.length} result${matches.length === 1 ? '' : 's'}`;
        for (const {entry} of matches) {
            const li = document.createElement('li');
            const link = document.createElement('a');
            link.href = entry.url;
            link.textContent = entry.title;
            const meta = document.createElement('small');
            meta.textContent = entry.category;
            const summary = document.createElement('p');
            summary.textContent = entry.summary;
            li.append(link, meta, summary);
            results.append(li);
        }
    }
    query.addEventListener('input', render);
    category.addEventListener('change', render);
    render();
})();
