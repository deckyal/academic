const supervisionFilter = document.getElementById('supervision-filter');
if (supervisionFilter) {
    supervisionFilter.addEventListener('change', () => {
        document.querySelectorAll('[data-level]').forEach(group => {
            group.hidden = Boolean(supervisionFilter.value && group.dataset.level !== supervisionFilter.value);
        });
        document.querySelectorAll('[data-status]').forEach(section => {
            section.hidden = !section.querySelector('[data-level]:not([hidden])');
        });
    });
}
