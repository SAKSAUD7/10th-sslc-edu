// Rewrites root-relative URLs (href="/x", src="/x", url(/x)) in the built site to relative ones,
// so the site works under any base path (GitHub Pages project path, custom domain, file preview).
// --index also points directory links at index.html, for hosts that don't serve folder indexes.
import fs from 'node:fs';
import path from 'node:path';

const dist = path.resolve(process.argv[2] || 'dist');
const addIndex = process.argv.includes('--index');
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]));

for (const file of walk(dist)) {
  if (!/\.(html|css|js)$/.test(file)) continue;
  const depth = path.relative(dist, path.dirname(file)).split(path.sep).filter(Boolean).length;
  // CSS and JS are loaded from /assets, everything else from the page's folder.
  const up = file.endsWith('.html') ? '../'.repeat(depth) || './' : '../'.repeat(depth) || './';
  const fix = (u) => {
    let r = up + u.replace(/^\//, '');
    if (addIndex && (r.endsWith('/') || r === up)) r += 'index.html';
    else if (addIndex && /\/#/.test(r)) r = r.replace(/\/#/, '/index.html#');
    return r;
  };
  let s = fs.readFileSync(file, 'utf8');
  if (file.endsWith('.html')) {
    s = s.replace(/(\s(?:href|src|poster|data-src|data-hd|content)=")(\/(?!\/)[^"]*)"/g, (m, a, u) => (a.includes('content') && !u.startsWith('/assets') ? m : `${a}${fix(u)}"`));
    s = s.replace(/url\((\/(?!\/)[^)]*)\)/g, (m, u) => `url(${fix(u)})`);
    // URLs inside embedded JSON data ("u" = page, "p" = poster).
    s = s.replace(/"([up])":"(\/(?!\/)[^"]*)"/g, (m, k, u) => `"${k}":"${fix(u)}"`);
  } else if (file.endsWith('.css')) {
    s = s.replace(/url\((\/assets\/[^)]*)\)/g, (m, u) => `url(./${path.basename(u)})`);
  } else {
    // Astro's JS imports its chunks with "/assets/..." paths; make them relative to the chunk.
    s = s.replace(/(["'`])\/assets\/([^"'`]+)\1/g, (m, q, u) => `${q}./${u}${q}`);
  }
  fs.writeFileSync(file, s);
}
console.log(`relativized ${dist}${addIndex ? ' (with index.html links)' : ''}`);
