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
  const cont = document.querySelector<HTMLElement>('[data-continue]');
  if (cont) {
    const items = Object.entries(w).filter(([, s]) => !s.done && s.t > 20).sort((a, b) => (b[1] as any).at - (a[1] as any).at);
    const first = items[0] && cont.querySelector<HTMLElement>(`[data-cid="${items[0][0]}"]`);
    if (first) { cont.hidden = false; first.hidden = false; }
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

function init() {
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

document.addEventListener('astro:page-load', init);
