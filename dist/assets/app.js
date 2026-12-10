/* Village 9 Alibag — site behaviour. No dependencies. */
(() => {
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const WHATSAPP = '919833005300';

  /* ---------- header: scrolled state + mobile menu */
  const header = $('[data-header]');
  const toggle = $('[data-menu-toggle]');
  const mobileNav = $('[data-mobile-nav]');
  const mobileCta = $('[data-mobile-cta]');
  const hero = $('.hero');

  const onScroll = () => {
    const y = scrollY;
    header.classList.toggle('is-scrolled', y > 40);
    if (mobileCta) {
      const pastHero = y > hero.offsetHeight * 0.6;
      const enquire = $('#enquire').getBoundingClientRect();
      const atForm = enquire.top < innerHeight && enquire.bottom > 0;
      mobileCta.classList.toggle('is-visible', pastHero && !atForm);
    }
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const setMenu = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.querySelector('.sr-only').textContent = open ? 'Close menu' : 'Open menu';
    mobileNav.hidden = !open;
  };
  toggle.addEventListener('click', () => setMenu(mobileNav.hidden));
  mobileNav.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !mobileNav.hidden) { setMenu(false); toggle.focus(); } });
  document.addEventListener('click', (e) => { if (!mobileNav.hidden && !header.contains(e.target)) setMenu(false); });

  /* ---------- scroll-spy: highlight the section in view */
  const navLinks = $$('.nav a, .mobile-nav a:not(.btn)');
  const spy = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      for (const link of navLinks) {
        if (link.hash === '#' + entry.target.id) link.setAttribute('aria-current', 'true');
        else link.removeAttribute('aria-current');
      }
    }
  }, { rootMargin: '-45% 0px -50% 0px' });
  ['top', 'stays', 'food', 'experiences', 'farm', 'gallery', 'visit', 'enquire'].forEach((id) => { const el = document.getElementById(id); if (el) spy.observe(el); });

  /* ---------- reveal on scroll */
  const revealables = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const reveal = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); reveal.unobserve(entry.target); }
      }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealables.forEach((el) => reveal.observe(el));
  } else {
    revealables.forEach((el) => el.classList.add('is-in'));
  }

  /* ---------- hero slideshow */
  const show = $('[data-slideshow]');
  if (show) {
    const slides = $$('.slide', show);
    const dots = $$('.dots button', show);
    let index = 0;
    let timer;
    const go = (i) => {
      slides[index].classList.remove('is-active');
      dots[index].removeAttribute('aria-current');
      index = (i + slides.length) % slides.length;
      slides[index].classList.add('is-active');
      dots[index].setAttribute('aria-current', 'true');
    };
    const play = () => { if (!reduceMotion) { clearInterval(timer); timer = setInterval(() => go(index + 1), 5500); } };
    dots.forEach((dot, i) => dot.addEventListener('click', () => { go(i); play(); }));
    show.addEventListener('pointerenter', () => clearInterval(timer));
    show.addEventListener('pointerleave', play);
    document.addEventListener('visibilitychange', () => (document.hidden ? clearInterval(timer) : play()));
    play();
  }

  /* ---------- menu tabs (roving tabindex, arrow keys) */
  for (const list of $$('[data-tabs]')) {
    const tabs = $$('[role="tab"]', list);
    const select = (tab, focus) => {
      for (const t of tabs) {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      }
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => select(tab));
      tab.addEventListener('keydown', (e) => {
        const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        if (step) { e.preventDefault(); select(tabs[(i + step + tabs.length) % tabs.length], true); }
      });
    });
  }

  /* ---------- gallery: filter + show more */
  // desktop grid repeats every 9 photos, mobile every 7: pages fill whole rows
  const PAGE = matchMedia('(min-width: 900px)').matches ? 18 : 14;
  const grid = $('[data-gallery]');
  const original = $$('li', grid);
  const items = original.slice();
  const filterButtons = $$('[data-gallery-filters] button');
  const more = $('[data-more]');
  const status = $('[data-gallery-status]');
  let filter = 'all';
  let limit = PAGE;
  const matching = () => items.filter((li) => filter === 'all' || li.dataset.group === filter);
  const renderGallery = () => {
    const list = matching();
    items.forEach((li) => { li.hidden = true; });
    list.forEach((li, i) => { li.hidden = i >= limit; });
    const shown = Math.min(limit, list.length);
    more.hidden = shown >= list.length;
    status.textContent = `Showing ${shown} of ${list.length} photos`;
  };
  filterButtons.forEach((button) => button.addEventListener('click', () => {
    filterButtons.forEach((b) => b.setAttribute('aria-pressed', String(b === button)));
    filter = button.dataset.filter;
    limit = PAGE;
    // put matching photos first (in their original order) so the large
    // feature tiles (:nth-child pattern) follow the visible set
    const first = original.filter((li) => filter === 'all' || li.dataset.group === filter);
    const rest = original.filter((li) => !first.includes(li));
    items.splice(0, items.length, ...first, ...rest);
    items.forEach((li) => grid.appendChild(li));
    renderGallery();
  }));
  more.addEventListener('click', () => {
    const first = limit;
    limit += PAGE;
    renderGallery();
    const next = matching()[first];
    if (next) next.querySelector('a').focus({ preventScroll: true });
  });
  renderGallery();

  /* ---------- lightbox */
  const box = $('[data-lightbox]');
  const boxImg = $('.lb-stage img', box);
  const caption = $('.lb-caption', box);
  const prev = $('[data-lb-prev]', box);
  const next = $('[data-lb-next]', box);
  let set = [];
  let at = 0;
  let opener = null;

  const showPhoto = (i) => {
    at = Math.max(0, Math.min(i, set.length - 1));
    const link = set[at];
    boxImg.classList.add('is-loading');
    boxImg.onload = () => boxImg.classList.remove('is-loading');
    boxImg.src = link.href;
    boxImg.alt = link.querySelector('img').alt;
    caption.textContent = `${link.dataset.caption}`;
    prev.disabled = at === 0;
    next.disabled = at === set.length - 1;
    // warm the next image
    if (set[at + 1]) { const pre = new Image(); pre.src = set[at + 1].href; }
  };
  const openBox = (links, i, from) => {
    set = links; opener = from;
    showPhoto(i);
    box.showModal();
  };
  box.addEventListener('close', () => { if (opener) opener.focus(); });
  $('[data-lb-close]', box).addEventListener('click', () => box.close());
  prev.addEventListener('click', () => showPhoto(at - 1));
  next.addEventListener('click', () => showPhoto(at + 1));
  box.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') showPhoto(at - 1);
    if (e.key === 'ArrowRight') showPhoto(at + 1);
  });
  box.addEventListener('click', (e) => { if (e.target === box || e.target.classList.contains('lb-stage')) box.close(); });
  // swipe
  let startX = null;
  box.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') startX = e.clientX; });
  box.addEventListener('pointerup', (e) => {
    if (startX === null) return;
    const dx = e.clientX - startX;
    startX = null;
    if (Math.abs(dx) > 50) showPhoto(at + (dx < 0 ? 1 : -1));
  });

  grid.addEventListener('click', (e) => {
    const link = e.target.closest('a[data-full]');
    if (!link || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    const links = matching().map((li) => li.querySelector('a'));
    openBox(links, links.indexOf(link), link);
  });
  for (const button of $$('[data-open-group]')) {
    button.addEventListener('click', () => {
      const links = items.filter((li) => li.dataset.group === button.dataset.openGroup).map((li) => li.querySelector('a'));
      if (links.length) openBox(links, 0, button);
    });
  }

  /* ---------- map facade */
  const map = $('[data-map]');
  if (map) $('[data-load-map]', map).addEventListener('click', () => {
    const frame = document.createElement('iframe');
    frame.title = 'Map showing Village 9 in Satirje, Alibag';
    frame.src = map.dataset.map;
    frame.referrerPolicy = 'no-referrer-when-downgrade';
    map.appendChild(frame);
    map.classList.add('is-live');
    frame.focus();
  });

  /* ---------- enquiry → WhatsApp */
  const form = $('[data-enquiry]');
  const { arrival, departure, guests, stay, meals } = form.elements;
  const iso = (d) => new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  const today = iso(new Date());
  arrival.min = today;
  departure.min = today;
  arrival.addEventListener('change', () => {
    if (!arrival.value) return;
    const nextDay = new Date(arrival.value + 'T00:00'); nextDay.setDate(nextDay.getDate() + 1);
    departure.min = iso(nextDay);
    if (departure.value && departure.value <= arrival.value) departure.value = '';
  });

  for (const link of $$('[data-stay]')) link.addEventListener('click', () => { stay.value = link.dataset.stay; });
  for (const link of $$('[data-meals]')) link.addEventListener('click', () => {
    const tab = $('[role="tab"][aria-selected="true"]');
    meals.value = tab && tab.textContent.includes('Non') ? 'Non-vegetarian' : 'Vegetarian';
  });

  const setError = (field, message) => {
    const error = document.getElementById(field.getAttribute('aria-describedby'));
    field.setAttribute('aria-invalid', String(Boolean(message)));
    if (error) error.textContent = message;
    return !message;
  };
  const validators = {
    arrival: () => setError(arrival, !arrival.value ? 'Choose a check-in date.' : arrival.value < today ? 'Check-in can’t be in the past.' : ''),
    departure: () => setError(departure, !departure.value ? 'Choose a check-out date.' : arrival.value && departure.value <= arrival.value ? 'Check-out must be after check-in.' : ''),
    guests: () => setError(guests, !guests.value ? 'How many guests are coming?' : Number(guests.value) < 1 ? 'Enter at least 1 guest.' : ''),
  };
  for (const [name, check] of Object.entries(validators)) {
    form.elements[name].addEventListener('blur', () => { if (form.elements[name].value) check(); });
    form.elements[name].addEventListener('input', () => { if (form.elements[name].getAttribute('aria-invalid') === 'true') check(); });
  }

  const pretty = new Intl.DateTimeFormat('en-IN', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const results = Object.values(validators).map((check) => check());
    if (results.includes(false)) {
      form.querySelector('[aria-invalid="true"]').focus();
      return;
    }
    const nights = Math.round((new Date(departure.value) - new Date(arrival.value)) / 86400000);
    const name = form.elements.name.value.trim();
    const lines = [
      `Hi Village 9! ${name ? `This is ${name}. ` : ''}I’d like to check availability.`,
      `Check-in: ${pretty.format(new Date(arrival.value + 'T00:00'))}`,
      `Check-out: ${pretty.format(new Date(departure.value + 'T00:00'))} (${nights} night${nights > 1 ? 's' : ''})`,
      `Guests: ${guests.value}`,
      `Stay: ${stay.value}`,
      `Meals: ${meals.value}`,
    ];
    window.open(`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
  });
})();
