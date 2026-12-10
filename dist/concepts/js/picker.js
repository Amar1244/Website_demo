// Slider on /concepts/: one design at a time, with Previous / Next, dots, arrow keys and swipe.
for (const slider of document.querySelectorAll('[data-slider]')) {
  const track = slider.querySelector('.slides');
  const slides = Array.from(track.children);
  const dots = Array.from(slider.querySelectorAll('[data-go]'));
  const status = slider.querySelector('.s-status');
  let current = 0;

  function show(index, announce = true) {
    current = (index + slides.length) % slides.length;   // wraps: after the last design comes the first
    track.style.transform = `translateX(${-current * 100}%)`;
    slides.forEach((slide, i) => {
      const on = i === current;
      slide.inert = !on;                                   // hidden slides can't be tabbed into
      slide.setAttribute('aria-hidden', String(!on));
      // Load the screenshots of this slide and its neighbours before they slide in.
      if (Math.abs(i - current) <= 1 || Math.abs(i - current) === slides.length - 1) {
        slide.querySelectorAll('img[loading="lazy"]').forEach((img) => { img.loading = 'eager'; });
      }
    });
    dots.forEach((dot, i) => dot.setAttribute('aria-current', String(i === current)));
    if (announce) status.textContent = slides[current].getAttribute('aria-label');
  }

  slider.classList.add('ready');
  slider.querySelector('[data-prev]').addEventListener('click', () => show(current - 1));
  slider.querySelector('[data-next]').addEventListener('click', () => show(current + 1));
  dots.forEach((dot, i) => dot.addEventListener('click', () => show(i)));

  slider.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowRight') { show(current + 1); event.preventDefault(); }
    if (event.key === 'ArrowLeft') { show(current - 1); event.preventDefault(); }
  });

  // Swipe on phones: a horizontal drag of more than 50px changes the slide.
  let startX = null, startY = null;
  track.addEventListener('pointerdown', (event) => { startX = event.clientX; startY = event.clientY; delete track.dataset.swiped; });
  track.addEventListener('pointerup', (event) => {
    if (startX === null) return;
    const dx = event.clientX - startX, dy = event.clientY - startY;
    startX = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(current + (dx < 0 ? 1 : -1));
  });
  // Screenshots and links are draggable by default; a native drag would swallow the pointerup.
  track.addEventListener('dragstart', (event) => event.preventDefault());
  // A swipe should not also open the website underneath the finger.
  track.addEventListener('click', (event) => { if (track.dataset.swiped) { event.preventDefault(); delete track.dataset.swiped; } }, true);
  track.addEventListener('pointermove', (event) => { if (startX !== null && Math.abs(event.clientX - startX) > 10) track.dataset.swiped = '1'; });

  show(0, false);
  // After the page has loaded, fetch the remaining screenshots quietly so any slide shows at once.
  window.addEventListener('load', () => setTimeout(() => {
    slider.querySelectorAll('img[loading="lazy"]').forEach((img) => { img.loading = 'eager'; });
  }, 1200));
}
