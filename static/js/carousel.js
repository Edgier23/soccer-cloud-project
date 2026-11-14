// Controls each competition carousel independently.
document.querySelectorAll('.catalog-section').forEach((section) => {
    const carousel = section.querySelector('.competition-carousel');
    if (!carousel) return;

    section.querySelectorAll('.carousel-arrow').forEach((button) => {
        button.addEventListener('click', () => {
            const direction = Number(button.dataset.direction);
            if (direction !== -1 && direction !== 1) return;

            carousel.scrollBy({
                left: direction * carousel.clientWidth,
                behavior: 'smooth'
            });
        });
    });
});
