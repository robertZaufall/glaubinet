// Spread the stagger over at most 600 ms, leaving 400 ms for the final reveal.
const cards = document.querySelectorAll('.route-card');
const stagger = Math.min(16, 600 / Math.max(1, cards.length - 1));

const tooltip = document.getElementById('tooltip');
cards.forEach((card, i) => {
  card.style.setProperty('--card-delay', Math.round(i * stagger) + 'ms');

  // Custom tooltip
  card.addEventListener('mouseenter', e => {
    const tip = card.getAttribute('data-tip');
    if (!tip) return;
    tooltip.textContent = tip;
    tooltip.classList.add('show');
  });
  card.addEventListener('mousemove', e => {
    tooltip.style.left = e.clientX + 14 + 'px';
    tooltip.style.top = e.clientY - 36 + 'px';
  });
  card.addEventListener('mouseleave', () => {
    tooltip.classList.remove('show');
  });
});

// Copyright year
document.getElementById('year').textContent = new Date().getFullYear();
