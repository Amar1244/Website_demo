// Viewer on /concepts/: Previous / Next swap the website shown in the frame below the bar.
const viewer = document.querySelector('[data-viewer]');
if (viewer) {
  const designs = Array.from(viewer.querySelectorAll('[data-design]')).map((button) => button.dataset);
  const frame = viewer.querySelector('[data-view]');
  const dots = Array.from(viewer.querySelectorAll('[data-go]'));
  const listButtons = Array.from(viewer.querySelectorAll('[data-design]'));
  const all = viewer.querySelector('[data-all]');
  const total = designs.length;
  const text = (selector, value) => { viewer.querySelector(selector).textContent = value; };
  let current = 0;

  // "#03-konkan-courtyard" in the address keeps the chosen design on refresh and when the link is shared.
  const slug = (design) => design.file.replace(/\.html$/, '');
  const fromHash = designs.findIndex((design) => '#' + slug(design) === location.hash);

  function show(index, { load = true, announce = true } = {}) {
    current = (index + total) % total;   // wraps: after the last design comes the first
    const design = designs[current];
    if (load) {
      // replace() swaps the page without adding a Back-button step for every design viewed.
      try { frame.contentWindow.location.replace(design.file); } catch { frame.src = design.file; }
    }
    frame.title = 'Website design: ' + design.name;
    viewer.querySelector('[data-num]').firstChild.textContent = String(current + 1).padStart(2, '0');
    text('[data-now-name]', design.name);
    text('[data-now-colours]', design.colours);
    text('[data-now-idea]', design.idea);
    viewer.querySelector('[data-open]').href = design.file;
    dots.forEach((dot, i) => dot.setAttribute('aria-current', String(i === current)));
    listButtons.forEach((button, i) => button.setAttribute('aria-current', String(i === current)));
    document.title = `${design.name} · Village 9 Alibag design concepts`;
    history.replaceState(null, '', '#' + slug(design));
    if (announce) text('[data-status]', `Design ${current + 1} of ${total}: ${design.name}`);
  }

  viewer.querySelector('[data-prev]').addEventListener('click', () => show(current - 1));
  viewer.querySelector('[data-next]').addEventListener('click', () => show(current + 1));
  dots.forEach((dot, i) => dot.addEventListener('click', () => show(i)));
  listButtons.forEach((button, i) => button.addEventListener('click', () => { all.open = false; show(i); }));

  // Arrow keys work while the bar has focus (keys pressed inside the website stay with the website).
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && all.open) { all.open = false; all.querySelector('summary').focus(); return; }
    if (event.target.closest('input, select, textarea')) return;
    if (event.key === 'ArrowRight') show(current + 1);
    if (event.key === 'ArrowLeft') show(current - 1);
  });
  document.addEventListener('click', (event) => { if (all.open && !all.contains(event.target)) all.open = false; });

  // The frame already loads the first design; only load another one if the address asks for it.
  if (fromHash > 0) frame.src = designs[fromHash].file;
  show(fromHash > 0 ? fromHash : 0, { load: false, announce: false });
}
