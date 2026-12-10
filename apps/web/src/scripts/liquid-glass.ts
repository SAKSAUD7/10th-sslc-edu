// Liquid glass: real edge refraction for elements marked  class="glass" data-liquid.
// For each element we draw a displacement map of its rounded-rect bezel (a convex lens
// profile), wrap it in an SVG filter, and use it as backdrop-filter: url(#id). Chromium only;
// Safari and Firefox keep the blur + specular CSS fallback from global.css.

const NS = 'http://www.w3.org/2000/svg';
let host: SVGSVGElement | null = null;
let uid = 0;
const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver((entries) => entries.forEach((e) => apply(e.target as HTMLElement))) : null;

export const liquidSupported = () => {
  if (typeof window === 'undefined') return false;
  const ua = (navigator as any).userAgentData;
  const chromium = ua?.brands?.some((b: any) => /Chromium|Google Chrome|Microsoft Edge/.test(b.brand)) ?? (/Chrome\//.test(navigator.userAgent) && !/Edg\/|OPR\//.test(navigator.userAgent) ? true : false);
  return chromium && !matchMedia('(prefers-reduced-transparency: reduce)').matches;
};

function svgHost() {
  if (host && host.isConnected) return host;
  host = document.createElementNS(NS, 'svg');
  host.setAttribute('aria-hidden', 'true');
  host.setAttribute('width', '0');
  host.setAttribute('height', '0');
  host.style.position = 'absolute';
  host.style.pointerEvents = 'none';
  document.body.appendChild(host);
  return host;
}

// Displacement map: R/G = 128 is "no shift". Inside the bezel we shift along the edge normal,
// strongest at the rim, giving the bent, magnified edge of a thick glass slab.
function makeMap(w: number, h: number, r: number, bezel: number) {
  const k = 0.5; // draw at half resolution; feImage stretches it
  const W = Math.max(2, Math.round(w * k)), H = Math.max(2, Math.round(h * k));
  const R = Math.min(r, w / 2, h / 2) * k, B = Math.max(1, bezel * k);
  const c = document.createElement('canvas');
  c.width = W; c.height = H;
  const ctx = c.getContext('2d')!;
  const img = ctx.createImageData(W, H);
  const hx = W / 2, hy = H / 2;
  for (let y = 0; y < H; y++) {
    for (let x = 0; x < W; x++) {
      const px = x + 0.5 - hx, py = y + 0.5 - hy;
      const qx = Math.abs(px) - (hx - R), qy = Math.abs(py) - (hy - R);
      const ox = Math.max(qx, 0), oy = Math.max(qy, 0);
      const sdf = Math.hypot(ox, oy) + Math.min(Math.max(qx, qy), 0) - R;
      const depth = -sdf;
      let nx = 0, ny = 0, mag = 0;
      if (depth > 0 && depth < B) {
        if (qx > 0 && qy > 0) { const l = Math.hypot(qx, qy) || 1; nx = qx / l; ny = qy / l; }
        else if (qx > qy) nx = 1; else ny = 1;
        nx *= Math.sign(px) || 1; ny *= Math.sign(py) || 1;
        const t = 1 - depth / B;
        mag = 1 - Math.sqrt(1 - t * t); // circular lens profile
      }
      const i = (y * W + x) * 4;
      img.data[i] = 128 - nx * mag * 127;
      img.data[i + 1] = 128 - ny * mag * 127;
      img.data[i + 2] = 128;
      img.data[i + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);
  return c.toDataURL();
}

function apply(el: HTMLElement) {
  const rect = el.getBoundingClientRect();
  const w = Math.round(el.offsetWidth || rect.width), h = Math.round(el.offsetHeight || rect.height);
  if (w < 8 || h < 8) return;
  const key = `${w}x${h}`;
  if (el.dataset.lgKey === key) return;
  el.dataset.lgKey = key;
  const radius = parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0;
  const bezel = Math.min(Number(el.dataset.bezel) || 22, Math.min(w, h) / 2.2);
  const strength = Number(el.dataset.strength) || 1;
  const id = el.dataset.lgId || `lg${++uid}`;
  el.dataset.lgId = id;
  const svg = svgHost();
  svg.querySelector(`#${id}`)?.remove();
  const f = document.createElementNS(NS, 'filter');
  f.id = id;
  f.setAttribute('x', '0'); f.setAttribute('y', '0');
  f.setAttribute('width', String(w)); f.setAttribute('height', String(h));
  f.setAttribute('filterUnits', 'userSpaceOnUse');
  f.setAttribute('color-interpolation-filters', 'sRGB');
  const scale = bezel * 1.9 * strength;
  f.innerHTML = `
    <feImage href="${makeMap(w, h, radius, bezel)}" x="0" y="0" width="${w}" height="${h}" preserveAspectRatio="none" result="map"/>
    <feDisplacementMap in="SourceGraphic" in2="map" scale="${scale}" xChannelSelector="R" yChannelSelector="G" result="bent"/>
    <feDisplacementMap in="SourceGraphic" in2="map" scale="${scale * 1.12}" xChannelSelector="R" yChannelSelector="G" result="bentR"/>
    <feColorMatrix in="bentR" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r"/>
    <feColorMatrix in="bent" type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 1 0" result="gb"/>
    <feBlend in="r" in2="gb" mode="screen"/>`;
  svg.appendChild(f);
  const blur = el.dataset.blur ?? '6';
  el.style.backdropFilter = `url(#${id}) blur(${blur}px) saturate(175%) brightness(1.06)`;
}

export function initLiquidGlass(root: ParentNode = document) {
  if (!liquidSupported()) return;
  document.documentElement.classList.add('lg');
  root.querySelectorAll<HTMLElement>('.glass[data-liquid]').forEach((el) => {
    delete el.dataset.lgKey;
    apply(el);
    ro?.observe(el);
  });
}
