// Small, dependency-free motion layer: scroll reveals, spotlight + tilt cards, number tickers,
// watched-progress badges and the ⌘K search palette. Re-runs after every client-side navigation.
import { initLiquidGlass } from './liquid-glass';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

const store = {
  get(): Record<string, { t: number; d?: number; done?: boolean }> {
    try { return JSON.parse(localStorage.getItem('ace:watch') || '{}'); } catch { return {}; }
  },
  set(v: Record<string, unknown>) { try { localStorage.setItem('ace:watch', JSON.stringify(v)); } catch {} },
};
(window as any).aceStore = store;

function reveals() {
  const els = document.querySelectorAll<HTMLElement>('.rv:not(.in)');
  if (reduce() || !('IntersectionObserver' in window)) { els.forEach((e) => e.classList.add('in')); return; }
  const io = new IntersectionObserver((ents) => ents.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  els.forEach((e) => io.observe(e));
}

function spotlights() {
  document.querySelectorAll<HTMLElement>('.spot').forEach((el) => {
    if (el.dataset.fx) return; el.dataset.fx = '1';
    el.addEventListener('pointermove', (ev) => {
      const r = el.getBoundingClientRect();
      const x = ev.clientX - r.left, y = ev.clientY - r.top;
      el.style.setProperty('--mx', `${x}px`); el.style.setProperty('--my', `${y}px`);
      if (el.hasAttribute('data-tilt') && !reduce() && ev.pointerType === 'mouse') {
        const rx = ((y / r.height) - 0.5) * -7, ry = ((x / r.width) - 0.5) * 9;
        el.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-4px)`;
      }
    });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });
}

function tickers() {
  document.querySelectorAll<HTMLElement>('[data-count]').forEach((el) => {
    if (el.dataset.fx) return; el.dataset.fx = '1';
    const to = Number(el.dataset.count);
    if (reduce()) { el.textContent = to.toLocaleString('en-IN'); return; }
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return; io.disconnect();
      const t0 = performance.now(), dur = 1400;
      const step = (t: number) => {
        const p = Math.min(1, (t - t0) / dur), k = 1 - Math.pow(1 - p, 4);
        el.textContent = Math.round(to * k).toLocaleString('en-IN');
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
    io.observe(el);
  });
}

function progressBadges() {
  const w = store.get();
  document.querySelectorAll<HTMLElement>('[data-watch]').forEach((el) => {
    const s = w[el.dataset.watch!];
    if (!s) return;
    el.classList.toggle('done', !!s.done);
    const bar = el.querySelector<HTMLElement>('.wbar');
    if (bar && s.d) bar.style.width = `${Math.min(100, (s.t / s.d) * 100)}%`;
  });
  document.querySelectorAll<HTMLElement>('[data-chapter-progress]').forEach((el) => {
    const ids = (el.dataset.chapterProgress || '').split(',').filter(Boolean);
    const done = ids.filter((id) => w[id]?.done).length;
    if (done) { el.textContent = `${done}/${ids.length} watched`; el.hidden = false; }
  });
  document.querySelectorAll<SVGCircleElement>('[data-ring]').forEach((c) => {
    const ids = (c.dataset.ring || '').split(',').filter(Boolean);
    const done = ids.filter((id) => w[id]?.done).length;
    if (done) { c.style.strokeDashoffset = String(1 - done / ids.length); c.closest('svg')?.classList.add('on'); }
  });
  const cont = document.querySelector<HTMLElement>('[data-continue]');
  const lookupEl = document.getElementById('vlookup');
  if (cont && lookupEl) {
    let lookup: Record<string, { t: string; u: string; p: string; c: string }> = {};
    try { lookup = JSON.parse(lookupEl.textContent || '{}'); } catch {}
    const [id, st] = Object.entries(w).filter(([k, v]) => !v.done && v.t > 15 && lookup[k]).sort((a: any, b: any) => (b[1].at || 0) - (a[1].at || 0))[0] || [];
    if (id && st) {
      const v = lookup[id];
      cont.querySelector<HTMLAnchorElement>('a')!.href = v.u;
      cont.querySelector<HTMLImageElement>('img')!.src = v.p;
      cont.querySelector('b')!.textContent = v.t;
      const left = st.d ? Math.max(1, Math.round((st.d - st.t) / 60)) : 0;
      cont.querySelector('em')!.textContent = v.c + (left ? ` · ${left} min left` : '');
      if (st.d) cont.querySelector<HTMLElement>('.wbar')!.style.width = `${Math.min(100, (st.t / st.d) * 100)}%`;
      cont.hidden = false;
      initLiquidGlass();
    }
  }
}

// ---------- ⌘K palette ----------
function palette() {
  const dlg = document.getElementById('palette') as HTMLDialogElement | null;
  if (!dlg || dlg.dataset.fx) return; dlg.dataset.fx = '1';
  const input = dlg.querySelector('input')!;
  const list = dlg.querySelector('ul')!;
  const items = [...list.querySelectorAll<HTMLLIElement>('li')];
  let sel = 0;
  const visible = () => items.filter((li) => !li.hidden);
  const mark = () => visible().forEach((li, i) => li.classList.toggle('sel', i === sel));
  const filter = () => {
    const q = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    items.forEach((li) => { const t = li.dataset.q || ''; li.hidden = !q.every((w) => t.includes(w)); });
    sel = 0; mark();
    dlg.querySelector<HTMLElement>('.empty')!.hidden = visible().length > 0;
  };
  const open = () => { if (!dlg.open) { dlg.showModal(); input.value = ''; filter(); input.focus(); } };
  input.addEventListener('input', filter);
  input.addEventListener('keydown', (e) => {
    const v = visible();
    if (e.key === 'ArrowDown') { sel = Math.min(v.length - 1, sel + 1); mark(); v[sel]?.scrollIntoView({ block: 'nearest' }); e.preventDefault(); }
    if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); mark(); v[sel]?.scrollIntoView({ block: 'nearest' }); e.preventDefault(); }
    if (e.key === 'Enter') { v[sel]?.querySelector('a')?.click(); }
  });
  dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
  list.addEventListener('click', (e) => { if ((e.target as HTMLElement).closest('a')) dlg.close(); });
  (window as any).acePalette = open;
  if (!(window as any).aceKeys) {
    (window as any).aceKeys = true;
    document.addEventListener('keydown', (e) => {
      const t = e.target as HTMLElement;
      const typing = /INPUT|TEXTAREA|SELECT/.test(t.tagName) || t.isContentEditable;
      if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !typing)) { e.preventDefault(); (window as any).acePalette?.(); }
    });
  }
}

function rails() {
  document.querySelectorAll<HTMLElement>('[data-rail]').forEach((rail) => {
    const wrap = rail.parentElement!;
    const step = (d: number) => rail.scrollBy({ left: d * rail.clientWidth * 0.8, behavior: reduce() ? 'auto' : 'smooth' });
    wrap.querySelector('[data-rail-prev]')?.addEventListener('click', () => step(-1));
    wrap.querySelector('[data-rail-next]')?.addEventListener('click', () => step(1));
    rail.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); });
  });
}

// Reorder chapter cards (textbook order vs most marks first) with a FLIP animation.
function sorter() {
  const grid = document.querySelector<HTMLElement>('[data-sort-grid]');
  if (!grid) return;
  const btns = document.querySelectorAll<HTMLButtonElement>('[data-sort]');
  const apply = (mode: string, animate = true) => {
    const items = [...grid.children] as HTMLElement[];
    const before = new Map(items.map((el) => [el, el.getBoundingClientRect()]));
    grid.dataset.mode = mode;
    items.forEach((el) => {
      const key = mode === 'marks' ? Number(el.dataset.rank ?? 99) : Number(el.dataset.order ?? 0);
      el.style.order = String(key);
    });
    btns.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.sort === mode)));
    try { localStorage.setItem('ace:sort', mode); } catch {}
    if (!animate || reduce()) return;
    items.forEach((el) => {
      const a = before.get(el)!, b = el.getBoundingClientRect();
      const dx = a.left - b.left, dy = a.top - b.top;
      if (!dx && !dy) return;
      el.animate([{ transform: `translate(${dx}px, ${dy}px)` }, { transform: 'none' }], { duration: 650, easing: 'cubic-bezier(.2,.8,.2,1)' });
    });
  };
  btns.forEach((b) => b.addEventListener('click', () => apply(b.dataset.sort!)));
  let saved = 'book';
  try { saved = localStorage.getItem('ace:sort') || 'book'; } catch {}
  if (saved !== 'book') apply(saved, false);
}

// The hero's living graph: curves from the syllabus drawn on canvas, slowly morphing.
function heroGraph() {
  const cv = document.querySelector<HTMLCanvasElement>('[data-graph]');
  if (!cv) return;
  const ctx = cv.getContext('2d')!;
  let w = 0, h = 0, raf = 0, visible = true, t0 = performance.now();
  const size = () => { const r = cv.getBoundingClientRect(); const dpr = Math.min(2, devicePixelRatio || 1); w = r.width; h = r.height; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
  const curves = [
    { c: '47,230,200', f: (x: number, t: number) => Math.sin(x * 1.3 + t) * 0.28 },
    { c: '76,195,255', f: (x: number, t: number) => 0.32 - (x - Math.sin(t * 0.5) * 0.8) ** 2 * 0.12 },
    { c: '143,125,255', f: (x: number, t: number) => Math.cos(x * 0.8 - t * 0.7) * 0.18 + Math.sin(x * 2.1 + t) * 0.06 },
  ];
  const draw = (now: number) => {
    const t = reduce() ? 0 : (now - t0) / 2400;
    ctx.clearRect(0, 0, w, h);
    const mid = h * 0.55, sx = w / 8;
    curves.forEach(({ c, f }, k) => {
      ctx.beginPath();
      for (let px = 0; px <= w; px += 4) { const x = px / sx - 4; const y = mid - f(x, t + k) * h; px ? ctx.lineTo(px, y) : ctx.moveTo(px, y); }
      ctx.strokeStyle = `rgba(${c},.55)`; ctx.lineWidth = 2.2; ctx.shadowColor = `rgba(${c},.8)`; ctx.shadowBlur = 14; ctx.stroke();
      const px = ((t * 0.12 + k * 0.33) % 1) * w, x = px / sx - 4, y = mid - f(x, t + k) * h;
      ctx.beginPath(); ctx.arc(px, y, 4, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
    });
    ctx.shadowBlur = 0;
    if (visible && !reduce()) raf = requestAnimationFrame(draw);
  };
  new ResizeObserver(() => { size(); if (reduce()) draw(0); }).observe(cv);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; cancelAnimationFrame(raf); if (visible) raf = requestAnimationFrame(draw); }).observe(cv);
  document.addEventListener('visibilitychange', () => { cancelAnimationFrame(raf); if (!document.hidden && visible) raf = requestAnimationFrame(draw); });
}

// Buttons that lean towards the cursor.
function magnets() {
  if (reduce() || !matchMedia('(pointer: fine)').matches) return;
  document.querySelectorAll<HTMLElement>('.btn').forEach((b) => {
    b.addEventListener('pointermove', (e) => { const r = b.getBoundingClientRect(); b.style.translate = `${(e.clientX - r.left - r.width / 2) * 0.18}px ${(e.clientY - r.top - r.height / 2) * 0.25}px`; });
    b.addEventListener('pointerleave', () => { b.style.translate = ''; });
  });
}

function init() {
  rails();
  sorter();
  heroGraph();
  magnets();
  reveals();
  spotlights();
  tickers();
  progressBadges();
  palette();
  document.querySelectorAll('[data-open-palette]').forEach((b) => b.addEventListener('click', () => (window as any).acePalette?.()));
  initLiquidGlass();
  // Fonts change sizes after load; recompute the lens maps once they settle.
  document.fonts?.ready.then(() => initLiquidGlass());
}

init();
