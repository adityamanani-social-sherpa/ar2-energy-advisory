(() => {
  const d = document, root = d.documentElement;
  root.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = d) => c.querySelector(s), $$ = (s, c = d) => [...c.querySelectorAll(s)];

  // page-load choreography
  const start = () => requestAnimationFrame(() => d.body.classList.add('loaded'));
  if (d.readyState === 'complete') start(); else addEventListener('load', start);
  setTimeout(start, 1200); // never wait on slow images

  // header: solid on scroll, hide on scroll down / show on scroll up
  const hdr = $('.site-header');
  let lastY = scrollY;
  const onScroll = () => {
    const y = scrollY;
    if (hdr) {
      hdr.classList.toggle('scrolled', y > 40);
      if (!d.body.classList.contains('menu-open')) hdr.classList.toggle('hide', y > 400 && y > lastY + 4);
      if (y < lastY - 4) hdr.classList.remove('hide');
    }
    lastY = y;
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mobile menu
  const burger = $('.burger'), mnav = $('.mnav'), scrim = $('.scrim');
  const setMenu = open => {
    if (!burger) return;
    burger.setAttribute('aria-expanded', open);
    mnav.classList.toggle('open', open); scrim.classList.toggle('open', open);
    d.body.classList.toggle('menu-open', open);
    d.body.style.overflow = open ? 'hidden' : '';
  };
  burger?.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  scrim?.addEventListener('click', () => setMenu(false));
  addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));
  addEventListener('resize', () => innerWidth > 960 && setMenu(false));

  // scroll reveal (with auto-stagger for siblings)
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
  $$('[data-stagger]').forEach(p => [...p.children].forEach((c, i) => {
    c.setAttribute('data-r', c.getAttribute('data-r') || ''); c.style.setProperty('--d', (i * 0.08) + 's');
  }));
  $$('[data-r]').forEach(el => reduce ? el.classList.add('in') : io.observe(el));

  // count-up on stat values like "$500M", "30+ years", "$182M"
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, m = el.textContent.match(/^(\D*)(\d+)(.*)$/s);
    if (!m || reduce) return;
    const [, pre, num, post] = m, n = +num, t0 = performance.now(), dur = 1400;
    const tick = t => { const p = Math.min(1, (t - t0) / dur), v = Math.round(n * (1 - Math.pow(1 - p, 3)));
      el.textContent = pre + v + post; if (p < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  }), { threshold: .6 });
  $$('[data-count]').forEach(el => cio.observe(el));

  // accordion
  $$('.acc').forEach(acc => $$('.acc-btn', acc).forEach(btn => btn.addEventListener('click', () => {
    const item = btn.closest('.acc-item'), open = !item.classList.contains('open');
    $$('.acc-item', acc).forEach(i => { i.classList.remove('open'); $('.acc-btn', i).setAttribute('aria-expanded', 'false'); $('img', i).src = 'icons/plus.svg'; });
    if (open) { item.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); $('img', item).src = 'icons/minus.svg'; }
  })));

  // carousels: dots + arrows + drag
  $$('.carousel').forEach(c => {
    const track = $('.track', c), cards = [...track.children], dots = $('.dots', c);
    const prev = $('.prev', c), next = $('.next', c);
    const step = () => cards[0].getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 24);
    const pages = () => Math.max(1, Math.round((track.scrollWidth - track.clientWidth) / step()) + 1);
    const build = () => {
      dots.innerHTML = '';
      for (let i = 0; i < pages(); i++) {
        const b = d.createElement('button'); b.setAttribute('aria-label', 'Go to slide ' + (i + 1));
        b.onclick = () => track.scrollTo({ left: i * step() }); dots.append(b);
      }
      sync();
    };
    const sync = () => {
      const i = Math.round(track.scrollLeft / step()), max = track.scrollWidth - track.clientWidth - 2;
      [...dots.children].forEach((b, k) => b.classList.toggle('on', k === Math.min(i, dots.children.length - 1)));
      if (prev) prev.disabled = track.scrollLeft < 2;
      if (next) next.disabled = track.scrollLeft >= max;
    };
    prev?.addEventListener('click', () => track.scrollBy({ left: -step() }));
    next?.addEventListener('click', () => track.scrollBy({ left: step() }));
    track.addEventListener('scroll', () => requestAnimationFrame(sync), { passive: true });
    addEventListener('resize', build);
    // mouse drag
    let down = false, sx = 0, sl = 0, moved = false;
    track.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = track.scrollLeft; });
    addEventListener('pointermove', e => { if (!down) return; const dx = e.clientX - sx; if (Math.abs(dx) > 4) { moved = true; track.classList.add('drag'); } track.scrollLeft = sl - dx; });
    addEventListener('pointerup', () => { if (!down) return; down = false; track.classList.remove('drag');
      if (moved) track.scrollTo({ left: Math.round(track.scrollLeft / step()) * step() }); });
    track.addEventListener('click', e => { if (moved) { e.preventDefault(); moved = false; } }, true);
    build();
  });

  // journey slider (about)
  $$('.jslider').forEach(sl => {
    const slides = $$('.jslide', sl), dots = $('.jdots', sl), prev = $('.prev', sl), next = $('.next', sl);
    let i = 0;
    slides.forEach((_, n) => { const b = d.createElement('button'); b.setAttribute('aria-label', 'Stage ' + (n + 1)); b.onclick = () => show(n); dots.append(b); });
    const show = n => {
      i = Math.max(0, Math.min(slides.length - 1, n));
      slides.forEach((s, k) => { s.classList.toggle('on', k === i); s.setAttribute('aria-hidden', k !== i); });
      [...dots.children].forEach((b, k) => b.classList.toggle('on', k === i));
      prev.disabled = i === 0; next.disabled = i === slides.length - 1;
    };
    prev.onclick = () => show(i - 1); next.onclick = () => show(i + 1);
    let x0 = null;
    sl.addEventListener('touchstart', e => x0 = e.touches[0].clientX, { passive: true });
    sl.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); x0 = null; });
    show(0);
  });

  // tabs (advisory practice areas)
  $$('[data-tabs]').forEach(w => {
    const btns = $$('.tabs button', w), panels = $$('.tpanel', w);
    const show = i => {
      btns.forEach((b, k) => { b.classList.toggle('on', k === i); b.setAttribute('aria-selected', k === i); });
      panels.forEach((p, k) => { p.hidden = k !== i; p.classList.toggle('show', k === i); });
    };
    btns.forEach((b, i) => b.addEventListener('click', () => show(i)));
    const h = location.hash.replace('#', ''), idx = panels.findIndex(p => p.id === h);
    if (idx > -1) show(idx);
  });

  // process steps (advisory)
  $$('.ptrack').forEach(t => {
    const steps = $$('.step', t), row = $('.steps', t), line = $('.pline', t);
    let i = 0, timer;
    const fill = $('i', line);
    let centred = false;
    // desktop: line runs square-to-square inside the moving row; navy fill ends exactly at the active square
    const layout = () => {
      if (innerWidth <= 960) { row.style.transform = ''; return; }
      const sq = steps.map(s => $('.sq', s)), x = sq.map(q => q.offsetLeft), half = sq[0].offsetWidth / 2;
      line.style.top = (sq[0].offsetTop + half - 1) + 'px';
      line.style.left = (x[0] + half) + 'px';
      line.style.width = (x[x.length - 1] - x[0]) + 'px';
      fill.style.width = i === 0 ? '0px' : (x[i] - x[0] - half) + 'px';
      // bring the active step to the centre of the section
      const tx = centred ? t.clientWidth / 2 - (steps[i].offsetLeft + steps[i].offsetWidth / 2) : 0;
      row.style.transform = `translateX(${tx}px)`;
    };
    let go = k => {
      i = (k + steps.length) % steps.length;
      steps.forEach((s, n) => { s.classList.toggle('on', n === i); s.classList.toggle('near', n === i + 1); });
      layout();
    };
    addEventListener('resize', layout);
    // desktop: Shift + mouse wheel (or a horizontal trackpad swipe) steps through the process
    let wheelLock = 0, wheelAcc = 0;
    t.addEventListener('wheel', e => {
      if (innerWidth <= 960) return;
      const dx = e.shiftKey ? (e.deltaY || e.deltaX) : e.deltaX;
      if (!e.shiftKey && Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return; // normal vertical scrolling passes through
      e.preventDefault();
      const now = Date.now();
      if (now < wheelLock) return;
      wheelAcc += dx;
      if (Math.abs(wheelAcc) < 30) return;
      const n = i + (wheelAcc > 0 ? 1 : -1); wheelAcc = 0;
      if (n < 0 || n >= steps.length) return;
      wheelLock = now + 650; centred = true; go(n); auto();
    }, { passive: false });
    const auto = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => { centred = true; go(i + 1); }, 4200); };
    const dots = $$('.pdots button', t), mobile = () => innerWidth <= 960;
    const paint = () => dots.forEach((b, n) => b.classList.toggle('on', n === i));
    const _go = go; go = k => { _go(k); paint(); };
    // mobile: swipe slider — active step follows scroll position, dots jump to a step
    const toStep = n => row.scrollTo({ left: steps[n].offsetLeft - steps[0].offsetLeft });
    row.addEventListener('scroll', () => { if (!mobile()) return;
      const pitch = steps[1].offsetLeft - steps[0].offsetLeft, max = row.scrollWidth - row.clientWidth - 2;
      const n = row.scrollLeft >= max ? steps.length - 1 : Math.round(row.scrollLeft / pitch);
      if (n !== i) go(n); }, { passive: true });
    dots.forEach((b, n) => b.addEventListener('click', () => { centred = true; go(n); if (mobile()) toStep(n); else auto(); }));
    const arrowGo = d => { const n = Math.max(0, Math.min(steps.length - 1, i + d)); centred = true; go(n); if (mobile()) toStep(n); else auto(); };
    $('.pctrls .prev', t)?.addEventListener('click', () => arrowGo(-1));
    $('.pctrls .next', t)?.addEventListener('click', () => arrowGo(1));
    steps.forEach((s, n) => s.addEventListener('click', () => { centred = true; go(n); if (mobile()) toStep(n); else auto(); }));
    new IntersectionObserver(([e]) => e.isIntersecting && !mobile() ? auto() : clearInterval(timer)).observe(t);
    go(0);
  });

  // career timeline <-> entries
  $$('.career').forEach(c => {
    const btns = $$('.tl button', c), box = $('.entries', c), entries = $$('.entry', c);
    const mark = i => btns.forEach((b, k) => b.classList.toggle('on', k === i));
    btns.forEach((b, i) => b.addEventListener('click', () => {
      mark(i);
      if (innerWidth > 960) box.scrollTo({ top: entries[i].offsetTop - box.offsetTop });
      else entries[i].scrollIntoView({ behavior: 'smooth', block: 'start' });
    }));
    box.addEventListener('scroll', () => {
      if (innerWidth <= 960) return;
      let a = 0; entries.forEach((e, k) => { if (e.offsetTop - box.offsetTop - box.scrollTop < 140) a = k; }); mark(a);
    }, { passive: true });
  });

  // case-study filters
  $$('.filters').forEach(f => {
    const btns = $$('button', f), cards = $$('.ccard', f.parentElement);
    btns.forEach(b => b.addEventListener('click', () => {
      btns.forEach(x => x.classList.toggle('on', x === b));
      const k = b.dataset.f;
      cards.forEach((c, n) => {
        const show = k === 'all' || c.dataset.cat === k;
        c.classList.toggle('out', !show);
        if (show && !reduce) c.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 600, delay: n * 40, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'backwards' });
      });
    }));
  });

  // article scrollspy
  const toc = $('.toc');
  if (toc) {
    const links = $$('a', toc), secs = links.map(a => $(a.getAttribute('href')));
    const spy = () => { let a = 0; secs.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * .35) a = i; }); links.forEach((l, i) => l.classList.toggle('on', i === a)); };
    addEventListener('scroll', spy, { passive: true }); spy();
  }

  // enquiry form
  const form = $('#enquiry');
  if (form) {
    const sel = $('select', form);
    sel.addEventListener('change', () => sel.classList.toggle('filled', !!sel.value));
    const q = new URLSearchParams(location.search).get('type');
    if (q && [...sel.options].some(o => o.value === q)) { sel.value = q; sel.classList.add('filled'); }
    const started = Date.now(), err = $('.form-err', form), btn = $('button[type=submit]', form);
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (form.classList.contains('sending')) return;
      let ok = true;
      $$('[required]', form).forEach(inp => {
        const f = inp.closest('.field');
        const val = inp.value.trim();
        const valid = inp.type === 'email' ? /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val) : inp.type === 'tel' ? /^\+?[\d\s().-]{7,}$/.test(val) && val.replace(/\D/g, '').length >= 7 : val !== '';
        f.classList.toggle('err', !valid); if (!valid) ok = false;
      });
      if (!ok) { $('.field.err input, .field.err select, .field.err textarea', form)?.focus(); return; }
      const v = n => form.elements[n].value.trim();
      const done = () => { form.classList.add('sent'); $('.form-ok', form).focus({ preventScroll: true }); };
      // spam protection: hidden honeypot field + submissions faster than 3s are bots — pretend success, send nothing
      if (v('_honey') || Date.now() - started < 3000) { done(); return; }
      err.hidden = true; form.classList.add('sending'); $('.lbl', btn).textContent = 'Sending…';
      try {
        // Sent to our own server function (api/contact.js), which emails info@ through Gmail SMTP
        const r = await fetch(form.getAttribute('action'), {
          method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({ name: v('name'), email: v('email'), org: v('org'), phone: v('phone'), type: v('type'),
            message: form.elements.message.value, _honey: v('_honey'), _elapsed: Date.now() - started })
        });
        const data = await r.json().catch(() => ({}));
        if (r.status === 422 && data.fields) {   // server-side validation (same rules as above)
          Object.keys(data.fields).forEach(n => form.elements[n]?.closest('.field')?.classList.add('err'));
          $('.field.err input, .field.err select, .field.err textarea', form)?.focus(); return;
        }
        if (!r.ok || !data.ok) throw new Error(data.error || r.status);
        done();
      } catch (_) { err.hidden = false; }
      finally { form.classList.remove('sending'); $('.lbl', btn).textContent = 'Submit'; }
    });
    $$('input,select,textarea', form).forEach(i => i.addEventListener('input', () => i.closest('.field').classList.remove('err')));
  }
})();
