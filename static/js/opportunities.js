// Filter visible records without changing their URLs.
const levelFilter = document.getElementById('opp-level');
if (levelFilter) {
    levelFilter.addEventListener('change', () => {
        document.querySelectorAll('.opp-card').forEach(card => {
            card.hidden = Boolean(levelFilter.value && card.dataset.level !== levelFilter.value);
        });
    });
}
