// Custom tooltip
const tooltip = document.getElementById('tooltip');
document.querySelectorAll('.route-card').forEach(card => {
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

// Stagger card animations
document.querySelectorAll('.route-card').forEach((card, i) => {
  card.style.opacity = '0';
  card.style.transform = 'translateY(12px)';
  card.style.transition = 'all 0.4s cubic-bezier(0.4,0,0.2,1)';
  setTimeout(() => {
    card.style.opacity = '1';
    card.style.transform = 'translateY(0)';
  }, 500 + i * 80);
});
