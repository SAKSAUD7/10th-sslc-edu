// Builds dist/catalog.json for the website by scanning the videos folder.
//
// A video is any folder that matches  videos/chNN-<anything>/ChNN_NN_<Topic>/  and holds an .mp4.
// Nothing needs registering: drop a new folder in (with its notes or source sheet) and the
// next site build lists it. Chapter README tables add "planned" / "in progress" rows.
//
// Usage: node src/build.mjs [--videos <dir>]... [--out <file>]
//   ACE_MEDIA_BASE  where the 720p web copies live (default: the repo's "media" GitHub Release)
//   ACE_REPO        owner/name, used for the 1080p original link (default SAKSAUD7/10th-sslc-edu)
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { marked } from 'marked';

const here = path.dirname(fileURLToPath(import.meta.url));
const pkg = path.resolve(here, '..');
const repoRoot = path.resolve(pkg, '../..');

const args = process.argv.slice(2);
const roots = [];
let out = path.join(pkg, 'dist/catalog.json');
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--videos') roots.push(path.resolve(args[++i]));
  else if (args[i] === '--out') out = path.resolve(args[++i]);
}
if (!roots.length) roots.push(path.join(repoRoot, 'videos'));

const REPO = process.env.ACE_REPO || 'SAKSAUD7/10th-sslc-edu';
const MEDIA_BASE = (process.env.ACE_MEDIA_BASE ?? `https://github.com/${REPO}/releases/download/media`).replace(/\/$/, '');
const meta = JSON.parse(fs.readFileSync(path.join(pkg, 'data/chapters.json'), 'utf8'));

const ls = (d) => { try { return fs.readdirSync(d, { withFileTypes: true }); } catch { return []; } };
const read = (f) => { try { return fs.readFileSync(f, 'utf8'); } catch { return null; } };
// Narration read out of the Manim sources by transcripts/build_all.py (for videos whose lines live in variables).
const extracted = JSON.parse(read(path.join(pkg, 'data/transcripts.json')) || '{}');
// Site text and switches edited in the admin portal (/admin/).
const site = JSON.parse(read(path.join(pkg, 'data/site.json')) || '{}');
const hidden = new Set(site.hiddenVideos || []);
const slugify = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

function probeDuration(file) {
  try {
    const s = execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', file], { encoding: 'utf8' });
    const d = parseFloat(s);
    return Number.isFinite(d) ? Math.round(d) : null;
  } catch { return null; }
}
const parseClock = (s) => { const m = /(\d+):(\d\d)/.exec(s || ''); return m ? +m[1] * 60 + +m[2] : null; };

// Transcript: narration.json (Ch01-03 style) or self.say("...") lines in the Manim source (Ch05/14 style).
function transcript(dir, id) {
  const nj = [path.join(dir, `${id}_narration.json`), path.join(dir, 'source/narration.json')].map(read).find(Boolean);
  if (nj) {
    try { return JSON.parse(nj).map((s) => s.segments.join(' ')).filter(Boolean); } catch {}
  }
  const src = ls(path.join(dir, 'source')).filter((e) => e.name.endsWith('.py')).map((e) => read(path.join(dir, 'source', e.name))).join('\n');
  const lines = [];
  const re = /self\.say\(\s*(?:f?"((?:[^"\\]|\\.)*)"|f?'((?:[^'\\]|\\.)*)')/g;
  let m;
  while ((m = re.exec(src))) {
    const t = (m[1] ?? m[2]).replace(/\\(.)/g, '$1').replace(/\{([^|{}]+)\|[^{}]*\}/g, '$1');
    if (!/\{[^}]*\}/.test(t)) lines.push(t);
  }
  // Narration kept in variables can't be read here: use the extracted copy, or skip a transcript with gaps.
  const total = (src.match(/\.say\(/g) || []).length;
  if (!lines.length || lines.length < total * 0.9) {
    if (!extracted[id]?.length) return [];
    lines.length = 0;
    lines.push(...extracted[id]);
  }
  // Group sentences into paragraphs of ~4 lines so the transcript reads well.
  const paras = [];
  for (let i = 0; i < lines.length; i += 4) paras.push(lines.slice(i, i + 4).join(' '));
  return paras;
}

// Board questions solved in a video, read from the notes' tables (| Paper | Q | Marks | Question | Answer |).
function boardQuestions(md) {
  const out = [];
  const lines = md.split('\n');
  const cells = (l) => l.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim().replace(/\*\*|`/g, ''));
  for (let i = 0; i < lines.length - 2; i++) {
    if (!lines[i].trim().startsWith('|') || !/^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) continue;
    const head = cells(lines[i]).map((h) => h.toLowerCase());
    const col = (re) => head.findIndex((h) => re.test(h));
    const P = col(/^paper/), Q = col(/^q$/), M = col(/^marks/);
    if (P < 0 || Q < 0 || M < 0) continue;
    const T = col(/^(question|pair|wording|asked)/), A = col(/^answer/);
    for (let j = i + 2; j < lines.length && lines[j].trim().startsWith('|'); j++) {
      const r = cells(lines[j]);
      const paper = r[P] || '';
      const year = +((/\b(20(?:1[5-9]|2\d))\b/.exec(paper) || [])[1] || 0);
      if (!year || /model|lba|bank/i.test(paper)) continue;
      out.push({ paper, year, q: r[Q] || '', marks: +((/\d/.exec(r[M] || '') || [])[0] || 0), question: T >= 0 ? r[T] || '' : '', answer: A >= 0 ? r[A] || '' : '' });
    }
  }
  return out;
}

function notesFor(dir, id) {
  const f = ls(dir).find((e) => e.isFile() && /(_notes|_source_sheet)\.md$/i.test(e.name));
  if (!f) return { title: null, html: null, file: null, board: [] };
  let md = read(path.join(dir, f.name));
  const raw = md;
  const h1 = /^#\s+(.+)$/m.exec(md);
  const title = h1 ? h1[1].split('·').pop().trim() : null;
  md = md.replace(/^#\s+.+\n/, '');
  const runtime = parseClock(/Runtime (?:is )?(\d+:\d\d)/i.exec(md)?.[1]);
  // Pull out the practice / answers section so the page can show it as its own tab.
  const parts = md.split(/^(?=##\s)/m);
  const isPractice = (p) => /^##\s+(practice|answers)/i.test(p);
  const practice = parts.filter(isPractice).join('\n');
  const rest = parts.filter((p) => !isPractice(p)).join('\n');
  return {
    title, runtime, file: f.name, md: raw, board: boardQuestions(md),
    html: marked.parse(rest),
    practiceHtml: practice ? marked.parse(practice) : null,
  };
}

// Chapter README tables:  | 05 | Word Problems | planned |
function plannedFromReadme(dir, chapterN) {
  const md = read(path.join(dir, 'README.md'));
  if (!md) return [];
  const rows = [];
  for (const line of md.split('\n')) {
    const c = line.split('|').map((s) => s.trim()).filter((_, i, a) => i > 0 && i < a.length - 1);
    if (c.length < 3 || !/^\d+$/.test(c[0])) continue;
    const status = c[c.length - 1].toLowerCase();
    if (status.startsWith('done')) continue;
    const title = c[1].replace(/^Ch\d\d_\d\d\s+/, '').replace(/\s*\(\d+:\d\d\)\s*$/, '');
    rows.push({ id: `Ch${String(chapterN).padStart(2, '0')}_${c[0].padStart(2, '0')}`, n: +c[0], title, status: status.includes('progress') ? 'in-progress' : 'planned' });
  }
  return rows;
}

const videos = new Map();
const planned = new Map();
for (const root of roots) {
  for (const chDir of ls(root)) {
    const cm = /^ch(\d\d)-/i.exec(chDir.name);
    if (!chDir.isDirectory() || !cm) continue;
    const chN = +cm[1];
    const chPath = path.join(root, chDir.name);
    for (const p of plannedFromReadme(chPath, chN)) planned.set(p.id, { ...p, chapter: chN });
    for (const vDir of ls(chPath)) {
      const vm = /^Ch(\d\d)_(\d\d)_(.+)$/.exec(vDir.name);
      if (!vDir.isDirectory() || !vm) continue;
      const dir = path.join(chPath, vDir.name);
      const mp4 = ls(dir).find((e) => e.isFile() && e.name.endsWith('.mp4'));
      if (!mp4) continue;
      const id = `Ch${vm[1]}_${vm[2]}`;
      if (hidden.has(id)) continue;
      const notes = notesFor(dir, id);
      const chMeta = meta.chapters.find((c) => c.n === +vm[1]);
      let title = notes.title || vm[3].replace(/_/g, ' ');
      for (const pre of [chMeta?.title, chMeta?.short, 'Pair of Linear Equations'].filter(Boolean)) {
        if (title.toLowerCase().startsWith(pre.toLowerCase() + ':')) title = title.slice(pre.length + 1).trim();
      }
      const relMp4 = path.relative(repoRoot, path.join(dir, mp4.name)).split(path.sep).join('/');
      const repoPath = relMp4.startsWith('..') ? `videos/${chDir.name}/${vDir.name}/${mp4.name}` : relMp4;
      videos.set(id, {
        id,
        chapter: +vm[1],
        n: +vm[2],
        title,
        slug: `${vm[2]}-${slugify(vm[3])}`,
        folder: `videos/${chDir.name}/${vDir.name}`,
        duration: probeDuration(path.join(dir, mp4.name)) ?? notes.runtime ?? null,
        src: `${MEDIA_BASE}/${id}_720p.mp4`,
        // ACE_PREVIEW=1: a self-contained preview that ships only the 720p copies.
        srcHd: process.env.ACE_PREVIEW ? `${MEDIA_BASE}/${id}_720p.mp4` : `https://raw.githubusercontent.com/${REPO}/main/${repoPath}`,
        poster: `posters/${id}.webp`,
        sourceFile: mp4.name,
        notesHtml: notes.html,
        practiceHtml: notes.practiceHtml,
        notesMd: notes.md ?? null,
        notesFile: notes.file ? `videos/${chDir.name}/${vDir.name}/${notes.file}` : null,
        notesUrl: notes.file ? `https://github.com/${REPO}/blob/main/videos/${chDir.name}/${vDir.name}/${notes.file}` : null,
        codeUrl: `https://github.com/${REPO}/tree/main/videos/${chDir.name}/${vDir.name}/source`,
        transcript: transcript(dir, id),
        board: notes.board,
      });
    }
  }
}

const chapters = meta.chapters.map((c) => {
  const vids = [...videos.values()].filter((v) => v.chapter === c.n).sort((a, b) => a.n - b.n);
  const upcoming = [...planned.values()].filter((p) => p.chapter === c.n && !videos.has(p.id)).sort((a, b) => a.n - b.n);
  return {
    ...c,
    short: c.short || c.title,
    path: `ch${String(c.n).padStart(2, '0')}-${c.slug}`,
    status: vids.length ? (upcoming.length ? 'in-progress' : 'available') : upcoming.length ? 'in-progress' : 'coming-soon',
    videos: vids,
    upcoming,
    minutes: Math.round(vids.reduce((s, v) => s + (v.duration || 0), 0) / 60),
  };
});

const all = chapters.flatMap((c) => c.videos);
const catalog = {
  generatedAt: new Date().toISOString(),
  subject: meta.subject,
  site,
  stats: {
    videos: all.length,
    minutes: Math.round(all.reduce((s, v) => s + (v.duration || 0), 0) / 60),
    chaptersStarted: chapters.filter((c) => c.videos.length).length,
    chapters: chapters.length,
  },
  chapters,
};
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, JSON.stringify(catalog, null, 1));
console.log(`catalog: ${all.length} videos in ${catalog.stats.chaptersStarted}/14 chapters, ${catalog.stats.minutes} min -> ${path.relative(process.cwd(), out)}`);
