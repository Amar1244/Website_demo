// Shared behaviour for every Village 9 concept page.
// Each page has its own HTML and CSS; this script only looks for data-* hooks.

// ---- Mobile navigation: [data-nav-toggle] opens #site-nav by toggling body.nav-open
const navToggle = document.querySelector('[data-nav-toggle]');
if (navToggle) {
  const setNav = (open) => {
    document.body.classList.toggle('nav-open', open);
    navToggle.setAttribute('aria-expanded', String(open));
  };
  navToggle.addEventListener('click', () => setNav(!document.body.classList.contains('nav-open')));
  document.querySelectorAll('#site-nav a').forEach((link) => link.addEventListener('click', () => setNav(false)));
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && document.body.classList.contains('nav-open')) { setNav(false); navToggle.focus(); }
  });
}

// ---- Tabs: [data-tabs] > [role=tablist] > [role=tab] controls [role=tabpanel]
function selectTab(tab) {
  const list = tab.closest('[role="tablist"]');
  for (const other of list.querySelectorAll('[role="tab"]')) {
    const on = other === tab;
    other.setAttribute('aria-selected', String(on));
    other.tabIndex = on ? 0 : -1;
    document.getElementById(other.getAttribute('aria-controls')).hidden = !on;
  }
}
for (const list of document.querySelectorAll('[data-tabs] [role="tablist"]')) {
  const tabs = Array.from(list.querySelectorAll('[role="tab"]'));
  list.addEventListener('click', (event) => {
    const tab = event.target.closest('[role="tab"]');
    if (tab) selectTab(tab);
  });
  list.addEventListener('keydown', (event) => {
    const index = tabs.indexOf(document.activeElement);
    if (index < 0) return;
    const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[event.key];
    let next = null;
    if (step) next = tabs[(index + step + tabs.length) % tabs.length];
    if (event.key === 'Home') next = tabs[0];
    if (event.key === 'End') next = tabs[tabs.length - 1];
    if (next) { event.preventDefault(); selectTab(next); next.focus(); }
  });
}

// ---- Select-driven panels: <select data-switch="group"> shows [data-switch-panel="group:value"]
for (const select of document.querySelectorAll('select[data-switch]')) {
  const show = () => {
    for (const panel of document.querySelectorAll(`[data-switch-panel^="${select.dataset.switch}:"]`)) {
      panel.hidden = panel.dataset.switchPanel !== `${select.dataset.switch}:${select.value}`;
    }
  };
  select.addEventListener('change', show);
  show();
}

// ---- Filters: [data-filter-scope] buttons [data-filter] show items whose [data-kind] matches
for (const scope of document.querySelectorAll('[data-filter-scope]')) {
  const buttons = scope.querySelectorAll('[data-filter]');
  for (const button of buttons) {
    button.addEventListener('click', () => {
      for (const other of buttons) other.setAttribute('aria-pressed', String(other === button));
      const value = button.dataset.filter;
      for (const item of scope.querySelectorAll('[data-kind]')) {
        item.hidden = value !== 'all' && item.dataset.kind !== value;
      }
    });
  }
}

// ---- Horizontal scrollers: [data-scroll-target=id][data-dir=1|-1]
for (const button of document.querySelectorAll('[data-scroll-target]')) {
  button.addEventListener('click', () => {
    const track = document.getElementById(button.dataset.scrollTarget);
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    track.scrollBy({ left: Number(button.dataset.dir) * track.clientWidth * 0.85, behavior: reduce ? 'auto' : 'smooth' });
  });
}

// ---- Dialog helpers: close buttons and backdrop clicks
for (const dialog of document.querySelectorAll('dialog')) {
  dialog.querySelector('[data-close]')?.addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => { if (event.target === dialog) dialog.close(); });
}

// ---- Lightbox: links [data-photo][data-set] are browsed together. [data-open-set] opens a set.
const lightbox = document.getElementById('lightbox');
if (lightbox) {
  const image = lightbox.querySelector('img');
  const caption = lightbox.querySelector('figcaption');
  const prev = lightbox.querySelector('[data-prev]');
  const next = lightbox.querySelector('[data-next]');
  let photos = [];
  let current = 0;

  const setOf = (name) => {
    // Unique photos of a set, in page order (a photo can appear in a preview and in the gallery).
    const seen = new Set();
    return Array.from(document.querySelectorAll(`[data-photo][data-set="${name}"]`))
      .filter((link) => !seen.has(link.href) && seen.add(link.href));
  };
  const show = (index) => {
    current = (index + photos.length) % photos.length;
    const link = photos[current];
    image.src = link.href;
    image.alt = link.dataset.caption;
    caption.textContent = `${link.dataset.caption} · ${current + 1} of ${photos.length}`;
    prev.hidden = next.hidden = photos.length < 2;
  };
  const open = (name, href) => {
    photos = setOf(name);
    if (!photos.length || !lightbox.showModal) return false;
    show(Math.max(0, photos.findIndex((link) => link.href === href)));
    lightbox.showModal();
    return true;
  };

  document.addEventListener('click', (event) => {
    const link = event.target.closest('[data-photo]');
    if (link && !(event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)) {
      if (open(link.dataset.set, link.href)) event.preventDefault();
      return;
    }
    const opener = event.target.closest('[data-open-set]');
    if (opener) { event.preventDefault(); open(opener.dataset.openSet); }
  });
  prev.addEventListener('click', () => show(current - 1));
  next.addEventListener('click', () => show(current + 1));
  lightbox.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft') show(current - 1);
    if (event.key === 'ArrowRight') show(current + 1);
  });
  // Swipe on phones
  let startX = null;
  lightbox.addEventListener('touchstart', (event) => { startX = event.touches[0].clientX; }, { passive: true });
  lightbox.addEventListener('touchend', (event) => {
    if (startX === null) return;
    const dx = event.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 40) show(current + (dx < 0 ? 1 : -1));
    startX = null;
  });
}

// ---- Enquiry: builds a WhatsApp message from the form and previews it
const form = document.querySelector('[data-enquiry]');
if (form) {
  const error = form.querySelector('.form-error');
  const dateFormat = new Intl.DateTimeFormat('en-IN', { dateStyle: 'medium', timeZone: 'UTC' });
  const { arrival, departure } = form.elements;
  const today = new Date().toISOString().slice(0, 10);
  arrival.min = today;
  departure.min = today;
  arrival.addEventListener('change', () => { if (arrival.value) departure.min = arrival.value; });

  for (const link of document.querySelectorAll('[data-stay]')) {
    link.addEventListener('click', () => { form.elements.stay.value = link.dataset.stay; });
  }

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    let problem = '';
    if (!arrival.value || !departure.value) problem = 'Please choose your check-in and check-out dates.';
    else if (departure.value <= arrival.value) problem = 'Check-out must be after check-in.';
    else if (!(Number(form.elements.guests.value) >= 1)) problem = 'Please tell us how many guests are coming.';
    error.hidden = !problem;
    error.textContent = problem;
    if (problem) return;

    const data = new FormData(form);
    const date = (field) => dateFormat.format(new Date(data.get(field)));
    const message = [
      'Hi Village 9! I’d like to check availability.',
      `Check-in: ${date('arrival')}`,
      `Check-out: ${date('departure')}`,
      `Guests: ${data.get('guests')}`,
      `Stay: ${data.get('stay')}`,
      `Meals: ${data.get('meals')}`,
    ].join('\n');
    const dialog = document.getElementById('enquiry-dialog');
    dialog.querySelector('.message').textContent = message;
    const url = new URL(form.action);
    url.searchParams.set('text', message);
    dialog.querySelector('.sent-link').href = url.href;
    dialog.showModal();
  });
}

// ---- Design switcher: close on Escape, on a click outside the panel, or after picking a design.
for (const switcher of document.querySelectorAll('[data-switcher]')) {
  const summary = switcher.querySelector('summary');
  const panel = switcher.querySelector('.sw-panel');
  const close = () => { switcher.open = false; };
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && switcher.open) { close(); summary.focus(); }
  });
  document.addEventListener('click', (event) => {
    if (switcher.open && !panel.contains(event.target) && !summary.contains(event.target)) close();
  });
  panel.addEventListener('click', (event) => { if (event.target.closest('a')) close(); });
}

// ---- Typing headline: the first h1 on the page types itself in, one letter at a time.
// Every letter is already in place (only hidden), so the layout never jumps while typing.
// Themes listed here skip the typing and keep the plain fade-in (06: the highlight bar shows before
// the word is typed; 14: the heading is a big photo-filled logo, not a sentence).
const NO_TYPING = ['c06', 'c14'];
const typedHeading = document.querySelector('main > :first-child h1');
if (typedHeading && !NO_TYPING.some((theme) => document.body.classList.contains(theme))
    && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
  const START = 350; // ms, lets the header slide in first
  const STEP = 55;   // ms per letter
  const words = [];
  const walker = document.createTreeWalker(typedHeading, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) words.push(walker.currentNode.textContent);
  typedHeading.setAttribute('aria-label', words.join(' ').replace(/\s+/g, ' ').trim()); // spoken once, not letter by letter
  const letters = [];
  const split = (node) => {
    for (const child of [...node.childNodes]) {
      if (child.nodeType === Node.ELEMENT_NODE) { split(child); continue; }
      if (child.nodeType !== Node.TEXT_NODE || !child.textContent.trim()) continue;
      const pieces = document.createDocumentFragment();
      for (const part of child.textContent.split(/(\s+)/)) {
        if (!part) continue;
        if (!part.trim()) { pieces.append(part); continue; }
        const word = document.createElement('span');
        word.className = 'v9-word';
        for (const letter of part) {
          const span = document.createElement('span');
          span.className = 'v9-ch';
          span.textContent = letter;
          word.append(span);
          letters.push(span);
        }
        pieces.append(word);
      }
      child.replaceWith(pieces);
    }
  };
  split(typedHeading);
  letters.forEach((span, i) => { span.style.animationDelay = `${START + i * STEP}ms`; });
  letters.at(-1)?.classList.add('v9-last');
  typedHeading.classList.add('v9-typing');
}
