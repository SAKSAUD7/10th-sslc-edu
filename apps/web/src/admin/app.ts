// ACE admin portal: a single-page app at /admin/. It reads and writes the repo through the GitHub API;
// every save is a commit, and the Site workflow republishes the website a few minutes later.
// Without a GitHub connection it runs in demo mode on the snapshot bundled into the page (nothing is saved).
import { marked } from 'marked';
import { GitHub, GitHubError, fileToBase64, type Conn, type FileChange } from './github';

// ------------------------------------------------------------------ data types
type Chapter = { n: number; slug: string; title: string; short?: string; part: number; pages: string; motif: string; blurb: string; blueprint: Record<string, number>; marks: number; byYear: number[]; sections: string[] };
type ChaptersFile = { subject: { years: number[]; [k: string]: unknown }; chapters: Chapter[] };
type Site = { announcement: { on: boolean; text: string; linkText: string; link: string }; hero: { kicker?: string; title: string; highlight: string; lede: string }; footerNote: string; hiddenVideos: string[] };
type Board = { paper: string; year: number; q: string; marks: number; question: string; answer: string };
type Video = { id: string; chapter: number; n: number; title: string; folder: string; notesFile: string | null; notesMd: string | null; duration: number | null; board: Board[]; transcriptLen: number; mp4?: string; narrationJson?: boolean; url?: string };
type Role = 'owner' | 'editor' | 'viewer';
type Team = { default: Role; users: Record<string, Role> };
type Snapshot = { chapters: ChaptersFile; site: Site; transcripts: Record<string, string[]>; videos: Video[]; motifs: string[]; liveUrl: string; owner: string; repo: string; team: Team };

const snap: Snapshot = JSON.parse(document.getElementById('admin-data')!.textContent || '{}');
const ROOT = (document.querySelector('[data-root]') as HTMLAnchorElement).href; // the site's home, relative-safe
const app = document.getElementById('adm')!;

// ------------------------------------------------------------------ state
const LS = 'ace-admin:conn', LSS = 'ace-admin:settings';
const loadJSON = <T>(k: string, s: Storage, d: T): T => { try { return { ...d, ...JSON.parse(s.getItem(k) || '{}') }; } catch { return d; } };
const settings = loadJSON(LSS, localStorage, { saveMode: 'direct' as 'direct' | 'review', remember: true, demoRole: 'owner' as Role });
let conn: Conn | null = (() => { const c = loadJSON<Partial<Conn>>(LS, localStorage, {}); const s = loadJSON<Partial<Conn>>(LS, sessionStorage, {}); const x = c.token ? c : s; return x.token ? (x as Conn) : null; })();
let gh: GitHub | null = null;
let demo = false;
let me: { login: string; avatar_url: string } | null = null;

const data = {
  chapters: structuredClone(snap.chapters),
  site: structuredClone(snap.site),
  transcripts: structuredClone(snap.transcripts),
  videos: structuredClone(snap.videos) as Video[],
  loaded: false,
};
const REVIEW_BRANCH = 'cms-edits';

// ------------------------------------------------------------------ roles
// Who may do what. The role map lives in the repo (TEAM_FILE, always read from main, so nobody can grant
// themselves a role from their own branch). GitHub enforces the real boundary: only the repo owner (admin)
// can write to main; collaborators (editors) can only push branches and open pull requests, which the
// owner approves (see the "Protect main" step on the Team page). The UI never gives anyone more than
// their GitHub permission allows: a role is the lower of the map's role and what the token can do.
const TEAM_FILE = 'packages/catalog/data/admin-roles.json';
const RANK: Record<Role, number> = { viewer: 0, editor: 1, owner: 2 };
const ROLE_INFO: Record<Role, { label: string; what: string }> = {
  owner: { label: 'Owner', what: 'Everything: edits publish straight away (or via review, by choice), publishes the site, manages the team.' },
  editor: { label: 'Editor', what: 'Can edit chapters, videos, board questions and site text. Every save goes to their own pull request, and goes live only after the owner approves and merges it.' },
  viewer: { label: 'Viewer', what: 'Can look at everything in the admin with live data, but cannot save, publish or change anything.' },
};
let team: Team = structuredClone(snap.team || { default: 'viewer', users: {} });
let role: Role = 'owner';
let roleNote = ''; // why the role is lower than the map says, if it is
const minRole = (a: Role, b: Role) => (RANK[a] <= RANK[b] ? a : b);
const listedRole = (login: string) => Object.entries(team.users).find(([k]) => k.toLowerCase() === login.toLowerCase())?.[1];
const can = (want: Role) => RANK[demo ? settings.demoRole : role] >= RANK[want];
const curRole = () => (demo ? settings.demoRole : role);
const editorBranch = () => `cms-${(me?.login || 'editor').toLowerCase().replace(/[^a-z0-9-]/g, '-')}`;
const reviewing = () => curRole() === 'editor' || (curRole() === 'owner' && settings.saveMode === 'review');
const reviewBranch = () => (curRole() === 'editor' ? editorBranch() : REVIEW_BRANCH);
const readBranch = () => (reviewing() && !demo ? reviewBranch() : 'main');

// ------------------------------------------------------------------ helpers
const esc = (s: unknown) => String(s ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const pad = (n: number) => String(n).padStart(2, '0');
const clock = (s?: number | null) => (s ? `${Math.floor(s / 60)}:${pad(Math.round(s % 60))}` : '–');
const ago = (iso: string) => {
  const m = Math.round((Date.now() - Date.parse(iso)) / 60000);
  return m < 1 ? 'just now' : m < 60 ? `${m} min ago` : m < 1440 ? `${Math.round(m / 60)} h ago` : `${Math.round(m / 1440)} days ago`;
};
const $ = <T extends HTMLElement = HTMLElement>(s: string, r: ParentNode = document) => r.querySelector<T>(s)!;
const val = (name: string) => ($<HTMLInputElement>(`[name="${name}"]`, app)?.value ?? '').trim();
const chName = (n: number) => data.chapters.chapters.find((c) => c.n === n);
const vidKey = (id: string) => id.toLowerCase().replace('_', '-'); // Ch01_02 -> ch01-02 (safe in a #hash)
const findVid = (key: string) => data.videos.find((v) => vidKey(v.id) === key);
const siteUrl = (p: string) => new URL(p.replace(/^\//, ''), ROOT).href;
const liveSite = (p = '') => snap.liveUrl + p.replace(/^\//, '');
const ghUrl = (p = '') => `https://github.com/${conn?.owner || snap.owner}/${conn?.repo || snap.repo}${p}`;
const icon = (d: string) => `<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const I = {
  home: icon('<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>'),
  book: icon('<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>'),
  play: icon('<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z"/>'),
  plus: icon('<path d="M12 5v14M5 12h14"/>'),
  q: icon('<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17h.01"/>'),
  text: icon('<path d="M4 6h16M4 12h10M4 18h13"/>'),
  rocket: icon('<path d="M5 15c-1 1-1.5 3.5-1.5 5.5 2 0 4.5-.5 5.5-1.5"/><path d="M9 15 15 9c2-2 4-5 5-6-1 1-4 3-6 5l-6 6"/><path d="m9 15-3-3 3-1M9 15l3 3 1-3"/>'),
  gear: icon('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'),
  help: icon('<circle cx="12" cy="12" r="9"/><path d="M12 16v.01M12 8v4"/>'),
  ext: icon('<path d="M14 4h6v6M20 4l-9 9M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/>'),
  eye: icon('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
  eyeOff: icon('<path d="M3 3l18 18M10.6 5.1A10 10 0 0 1 12 5c6.5 0 10 7 10 7a17 17 0 0 1-3.2 4M6.6 6.6A17 17 0 0 0 2 12s3.5 7 10 7a9.7 9.7 0 0 0 5.4-1.6"/>'),
};

// Board-question rows in notes markdown (same rules as the site's catalog builder).
function parseBoard(md: string): Board[] {
  const out: Board[] = [];
  const lines = md.split('\n');
  const cells = (l: string) => l.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim().replace(/\*\*|`/g, ''));
  for (let i = 0; i < lines.length - 2; i++) {
    if (!lines[i].trim().startsWith('|') || !/^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) continue;
    const head = cells(lines[i]).map((h) => h.toLowerCase());
    const col = (re: RegExp) => head.findIndex((h) => re.test(h));
    const P = col(/^paper/), Q = col(/^q$/), M = col(/^marks/), T = col(/^(question|pair|wording|asked)/), A = col(/^answer/);
    if (P < 0 || Q < 0 || M < 0) continue;
    for (let j = i + 2; j < lines.length && lines[j].trim().startsWith('|'); j++) {
      const c = cells(lines[j]);
      const year = +(/(20[12]\d)/.exec(c[P] || '')?.[1] || 0);
      if (!year || /model|lba|bank/i.test(c[P])) continue;
      out.push({ paper: c[P], year, q: c[Q], marks: parseFloat(c[M]) || 0, question: T >= 0 ? c[T] : '', answer: A >= 0 ? c[A] : '' });
    }
  }
  return out;
}
const titleFromMd = (md: string) => /^#\s+(.+)$/m.exec(md)?.[1].split('·').pop()?.trim() || '';
const setTitleInMd = (md: string, title: string) => {
  const m = /^#\s+(.+)$/m.exec(md);
  if (!m) return `# ${title}\n\n${md}`;
  const parts = m[1].split('·').map((s) => s.trim());
  parts[parts.length - 1] = title;
  return md.replace(m[0], `# ${parts.join(' · ')}`);
};
const cell = (s: string) => s.replace(/\|/g, '\\|').replace(/\n/g, ' ').trim();
function appendBoardRow(md: string, b: Board): string {
  const lines = md.split('\n');
  const cells = (l: string) => l.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim().toLowerCase());
  for (let i = 0; i < lines.length - 1; i++) {
    if (!lines[i].trim().startsWith('|') || !/^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) continue;
    const head = cells(lines[i]);
    if (!head.some((h) => h.startsWith('paper')) || !head.includes('q') || !head.some((h) => h.startsWith('marks'))) continue;
    let end = i + 2; while (end < lines.length && lines[end].trim().startsWith('|')) end++;
    const row = head.map((h) => h.startsWith('paper') ? b.paper : h === 'q' ? b.q : h.startsWith('marks') ? String(b.marks) : /^(question|pair|wording|asked)/.test(h) ? b.question : h.startsWith('answer') ? b.answer : '');
    lines.splice(end, 0, `| ${row.map(cell).join(' | ')} |`);
    return lines.join('\n');
  }
  return `${md.replace(/\s*$/, '')}\n\n## Board questions in this video\n\n| Paper | Q | Marks | Question | Answer |\n|---|---|---|---|---|\n| ${[b.paper, b.q, String(b.marks), b.question, b.answer].map(cell).join(' | ')} |\n`;
}

// ------------------------------------------------------------------ toasts, modal, busy
function toast(msg: string, kind: 'ok' | 'err' | 'info' = 'ok', link?: { href: string; text: string }) {
  const t = document.createElement('div');
  t.className = `toast ${kind}`;
  t.innerHTML = `<span>${esc(msg)}</span>${link ? `<a href="${esc(link.href)}" target="_blank" rel="noopener">${esc(link.text)}</a>` : ''}<button type="button" aria-label="Close">×</button>`;
  t.querySelector('button')!.onclick = () => t.remove();
  $('#toasts').append(t);
  setTimeout(() => t.remove(), kind === 'err' ? 12000 : 7000);
}
function confirmBox(title: string, body: string, ok = 'Yes, go ahead'): Promise<boolean> {
  return new Promise((res) => {
    const d = $<HTMLDialogElement>('#confirm');
    $('#cf-title').textContent = title; $('#cf-body').textContent = body; $('#cf-ok').textContent = ok;
    const done = (v: boolean) => { d.close(); res(v); };
    $('#cf-ok').onclick = () => done(true); $('#cf-cancel').onclick = () => done(false);
    d.showModal();
  });
}
async function busy<T>(btn: HTMLElement | null, label: string, fn: () => Promise<T>): Promise<T | undefined> {
  const old = btn?.innerHTML;
  if (btn) { btn.setAttribute('disabled', ''); btn.innerHTML = `<span class="spin"></span>${esc(label)}`; }
  try { return await fn(); }
  catch (e) { toast(e instanceof Error ? e.message : String(e), 'err'); }
  finally { if (btn) { btn.removeAttribute('disabled'); btn.innerHTML = old!; } }
}

// Save files: in demo mode only the page's copy changes; otherwise one commit (straight to main, or to the review branch + PR).
async function save(files: FileChange[], message: string): Promise<boolean> {
  if (!can('editor')) { toast('You have view-only access, so this was not saved. Ask the owner for the Editor role.', 'err'); throw new Error('View-only access'); }
  if (demo || !gh) { toast('Demo mode: the change shows here but is not saved. Connect GitHub to save for real.', 'info'); return true; }
  const msg = `${message}\n\nMade in the ACE admin portal${me ? ` by ${me.login} (${ROLE_INFO[role].label})` : ''}.`;
  if (reviewing()) {
    const branch = reviewBranch();
    await gh.freshReviewBranch(branch, 'main');
    gh.c.branch = branch;
    await gh.commit(files, msg, branch);
    const prs = await gh.openPRsFrom(branch);
    const who = role === 'editor' && me ? ` from ${me.login}` : '';
    const pr = prs[0] || (await gh.openPR(branch, 'main', `Website edits${who} (admin portal)`, `Changes made in the ACE admin portal${who}. ${role === 'editor' ? 'The owner reviews and approves them; merging publishes them.' : 'Merge to publish them.'}`));
    toast(role === 'editor' ? 'Saved for review. The owner approves it before it goes live.' : 'Saved for review. Merge the pull request to publish.', 'ok', { href: pr.html_url, text: 'Open the pull request' });
  } else {
    const r = await gh.commit(files, msg, 'main');
    toast('Saved. The website updates in about 3–5 minutes.', 'ok', { href: r.url, text: 'See the change' });
  }
  return true;
}

// ------------------------------------------------------------------ loading from GitHub
async function loadLive() {
  if (!gh) return;
  const [chapters, site, transcripts, tree] = await Promise.all([
    gh.readJSON<ChaptersFile>('packages/catalog/data/chapters.json'),
    gh.readJSON<Site>('packages/catalog/data/site.json'),
    gh.readJSON<Record<string, string[]>>('packages/catalog/data/transcripts.json'),
    gh.tree(),
  ]);
  if (chapters) data.chapters = chapters;
  if (site) data.site = { ...data.site, ...site };
  if (transcripts) data.transcripts = transcripts;
  // Videos actually in the branch: chNN-*/ChNN_NN_*/ folders with an .mp4.
  const byFolder = new Map<string, { mp4?: string; notes?: string; narration?: boolean }>();
  for (const f of tree) {
    const m = /^videos\/(ch\d\d-[^/]+\/Ch\d\d_\d\d_[^/]+)\/([^/]+)$/.exec(f.path);
    if (!m) continue;
    const e = byFolder.get(m[1]) || {};
    if (m[2].endsWith('.mp4')) e.mp4 = m[2];
    if (/(_notes|_source_sheet)\.md$/i.test(m[2])) e.notes = m[2];
    if (/_narration\.json$/.test(m[2])) e.narration = true;
    byFolder.set(m[1], e);
  }
  const old = new Map(data.videos.map((v) => [v.id, v]));
  const vids: Video[] = [];
  for (const [folder, e] of byFolder) {
    if (!e.mp4) continue;
    const m = /Ch(\d\d)_(\d\d)_(.+)$/.exec(folder)!;
    const id = `Ch${m[1]}_${m[2]}`;
    const o = old.get(id);
    vids.push({ id, chapter: +m[1], n: +m[2], title: o?.title || m[3].replace(/_/g, ' '), folder: `videos/${folder}`, notesFile: e.notes ? `videos/${folder}/${e.notes}` : null, notesMd: null, duration: o?.duration ?? null, board: o?.board || [], transcriptLen: o?.transcriptLen || 0, mp4: e.mp4, narrationJson: e.narration, url: o?.url });
  }
  // Keep snapshot entries the branch does not have yet (e.g. still on an open PR), marked as such.
  for (const o of data.videos) if (!vids.some((v) => v.id === o.id)) vids.push({ ...o, mp4: undefined });
  data.videos = vids.sort((a, b) => a.chapter - b.chapter || a.n - b.n);
  data.loaded = true;
}

async function notesOf(v: Video): Promise<string> {
  if (v.notesMd != null) return v.notesMd;
  if (gh && v.notesFile) { const f = await gh.read(v.notesFile); v.notesMd = f?.text ?? ''; }
  return v.notesMd ?? '';
}

// ------------------------------------------------------------------ shell
Object.assign(I, { team: icon('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2a5 5 0 0 1 6 4.8"/>') });
const NAV: [string, string, string, Role][] = [
  ['dashboard', 'Dashboard', I.home, 'viewer'], ['chapters', 'Chapters', I.book, 'viewer'], ['videos', 'Videos', I.play, 'viewer'], ['new-video', 'Add a video', I.plus, 'editor'],
  ['questions', 'Board questions', I.q, 'viewer'], ['site', 'Site content', I.text, 'viewer'], ['publish', 'Publishing', I.rocket, 'viewer'], ['team', 'Team & roles', (I as Record<string, string>).team, 'owner'],
  ['settings', 'Settings', I.gear, 'viewer'], ['help', 'Help', I.help, 'viewer'],
];

// Viewers see every screen, but nothing that would save: inputs become read-only and save buttons are disabled.
// (save() refuses too, and GitHub would refuse their token anyway.)
function lockWrites() {
  if (can('editor')) return;
  app.querySelectorAll<HTMLInputElement | HTMLTextAreaElement>('.body form input:not([type=search]), .body form textarea, .body textarea').forEach((el) => {
    if (el.type === 'checkbox' || el.type === 'radio' || el.type === 'file') (el as HTMLInputElement).disabled = true; else el.readOnly = true;
  });
  app.querySelectorAll<HTMLElement>('.body form select, .body form button[type=submit], .main [data-act]:not([data-act=demo]):not([data-act=signout]), .main a[href="#new-video"]').forEach((el) => {
    if (el instanceof HTMLAnchorElement) { el.removeAttribute('href'); el.setAttribute('aria-disabled', 'true'); el.classList.add('is-off'); }
    else el.setAttribute('disabled', '');
    el.title = 'View-only access';
  });
}

function shell(route: string, title: string, body: string, actions = '') {
  const r = curRole();
  const badge = `<span class="role-chip ${r}">${ROLE_INFO[r].label}</span>`;
  const user = demo ? `<span class="who demo">Demo mode ${badge}</span>` : me ? `<span class="who"><img src="${esc(me.avatar_url)}" alt="" width="24" height="24">${esc(me.login)} ${badge}</span>` : '';
  app.className = "layout"; app.innerHTML = `
  <aside class="side">
    <a class="brand" href="#dashboard"><b>ACE</b><span>Admin</span></a>
    <nav>${NAV.filter((n) => can(n[3])).map(([r, l, ic]) => `<a href="#${r}" ${route === r || (r === 'videos' && route === 'video') || (r === 'chapters' && route === 'chapter') ? 'aria-current="page"' : ''}>${ic}<span>${l}</span></a>`).join('')}</nav>
    <div class="side-foot">${user}<a href="${esc(ROOT)}" target="_blank" rel="noopener">${I.ext}<span>Open the website</span></a></div>
  </aside>
  <section class="main">
    ${demo ? `<div class="banner">You're looking at demo mode: real data, but nothing is saved. <a href="#settings">Connect GitHub</a> to make changes.</div>` : ''}
    ${roleNote && !demo ? `<div class="banner">${esc(roleNote)}</div>` : ''}
    ${r === 'viewer' ? `<div class="banner view">View-only access: you can look at everything, but you can't save or publish.${demo ? '' : ' Ask the owner for the Editor role if you need to make changes.'}</div>` : ''}
    ${r === 'editor' ? `<div class="banner review">Editor: your saves go to your own pull request. The owner approves it before it goes live.</div>` : ''}
    ${r === 'owner' && settings.saveMode === 'review' && !demo ? `<div class="banner review">Review mode: changes go to a pull request first. Merge it on GitHub to publish.</div>` : ''}
    <header class="top"><h1>${esc(title)}</h1><div class="acts">${actions}</div></header>
    <div class="body">${body}</div>
  </section>`;
  lockWrites();
}

// ------------------------------------------------------------------ views
function viewSignIn() {
  app.className = ""; app.innerHTML = `
  <div class="signin">
    <div class="card si">
      <div class="brand big"><b>ACE</b><span>Admin</span></div>
      <h1>Manage the website</h1>
      <p class="muted">Edit chapters, videos, board questions and the home page. Each save is a change in the GitHub repository, and the website republishes itself a few minutes later.</p>
      <form id="si-form" class="form">
        <label>GitHub access token<input name="token" type="password" autocomplete="off" required placeholder="github_pat_… or ghp_…"></label>
        <details class="howto"><summary>How do I get a token? (2 minutes, once)</summary>
          <p class="muted small">What you can do here depends on your role, which the owner sets on the Team page. Pick the steps for yours.</p>
          <p><b>Owner</b> (the repository's owner)</p>
          <ol>
            <li>Open <a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">GitHub › New fine-grained token</a>.</li>
            <li>Name it "ACE admin". Under <b>Repository access</b>, pick <b>Only select repositories</b> and choose <b>${esc(snap.repo)}</b>.</li>
            <li>Under <b>Permissions</b>, set <b>Contents</b>, <b>Actions</b>, <b>Pull requests</b> and <b>Administration</b> to <b>Read and write</b> (Administration is only for the Team page).</li>
          </ol>
          <p><b>Editor</b> (someone the owner invited)</p>
          <ol>
            <li>Accept the invitation from GitHub (check your email or <a href="https://github.com/${esc(snap.owner)}/${esc(snap.repo)}/invitations" target="_blank" rel="noopener">open it here</a>).</li>
            <li>Open <a href="https://github.com/settings/tokens/new?scopes=public_repo&amp;description=ACE%20admin" target="_blank" rel="noopener">GitHub › New classic token</a>, keep the <b>public_repo</b> box ticked, and generate it. (GitHub's newer fine-grained tokens can't reach a repository you were invited to, so editors use a classic one.)</li>
          </ol>
          <p><b>Viewer</b></p>
          <ol><li>Open <a href="https://github.com/settings/tokens/new?description=ACE%20admin%20(read%20only)" target="_blank" rel="noopener">GitHub › New classic token</a>, tick nothing, and generate it. It can only read.</li></ol>
          <p class="muted">Copy the token and paste it above. It stays in this browser only. A token with write access can change the site, so don't share it.</p>
        </details>
        <div class="row2"><label>Owner<input name="owner" value="${esc(conn?.owner || snap.owner)}" required></label><label>Repository<input name="repo" value="${esc(conn?.repo || snap.repo)}" required></label></div>
        <label class="check"><input type="checkbox" name="remember" ${settings.remember ? 'checked' : ''}> Keep me signed in on this device</label>
        <button class="btn primary" type="submit">Connect to GitHub</button>
      </form>
      <div class="or"><span>or</span></div>
      <button class="btn ghost" data-act="demo" type="button">Look around in demo mode</button>
    </div>
  </div>`;
  $<HTMLFormElement>('#si-form').onsubmit = async (e) => {
    e.preventDefault();
    const btn = $<HTMLButtonElement>('#si-form button[type=submit]');
    await busy(btn, 'Connecting…', async () => {
      const c: Conn = { token: val('token'), owner: val('owner'), repo: val('repo'), branch: 'main' };
      settings.remember = $<HTMLInputElement>('[name=remember]').checked;
      await connect(c);
      localStorage.setItem(LSS, JSON.stringify(settings));
      location.hash = '#dashboard'; route();
    });
  };
}

async function connect(c: Conn) {
  const g = new GitHub({ ...c, branch: 'main' });
  const [u, r] = await Promise.all([g.user(), g.repoInfo()]);
  const p = r.permissions || {};
  const ghRole: Role = p.admin ? 'owner' : p.push ? 'editor' : 'viewer';
  const t = await g.read(TEAM_FILE, r.default_branch).catch(() => null);
  if (t) { try { team = { default: 'viewer', users: {}, ...JSON.parse(t.text) }; } catch { /* keep the bundled copy */ } }
  const listed = listedRole(u.login);
  // The repository owner is always Owner, so the owner can never lock themselves out with the role map.
  const wanted: Role = ghRole === 'owner' ? 'owner' : listed ?? team.default ?? 'viewer';
  role = minRole(wanted, ghRole);
  roleNote = RANK[wanted] > RANK[role]
    ? `The team list makes you ${ROLE_INFO[wanted].label}, but this token can't write to ${r.full_name}. ${ghRole === 'viewer' ? 'Accept the collaborator invitation on GitHub, then sign in with a token that has write access (see "How do I get a token?").' : ''}`
    : '';
  gh = g; me = u; demo = false; conn = c;
  g.c.branch = readBranch();
  if (reviewing()) await g.freshReviewBranch(g.c.branch, 'main').catch(() => (g.c.branch = 'main'));
  (settings.remember ? localStorage : sessionStorage).setItem(LS, JSON.stringify(c));
  (settings.remember ? sessionStorage : localStorage).removeItem(LS);
  await loadLive();
}

function stat(n: string | number, label: string, href?: string) {
  return `<${href ? `a href="${href}"` : 'div'} class="stat card"><b>${esc(n)}</b><span>${esc(label)}</span></${href ? 'a' : 'div'}>`;
}

async function viewDashboard() {
  const v = data.videos.filter((x) => x.mp4 !== undefined || demo || !data.loaded);
  const mins = Math.round(v.reduce((s, x) => s + (x.duration || 0), 0) / 60);
  const boardN = new Set(v.flatMap((x) => x.board.map((b) => `${b.year}-${b.q}-${x.chapter}`))).size;
  const withT = v.filter((x) => x.transcriptLen || data.transcripts[x.id]?.length || x.narrationJson).length;
  const noBoard = v.filter((x) => !x.board.length);
  const noNotes = v.filter((x) => !x.notesFile);
  const chNo = data.chapters.chapters.filter((c) => !v.some((x) => x.chapter === c.n));
  const hidden = data.site.hiddenVideos || [];
  const health = [
    [noNotes.length, 'videos have no notes file (no practice tab or board questions)', '#videos'],
    [v.length - withT, 'videos have no transcript', '#videos'],
    [noBoard.length, 'videos list no past board questions', '#videos'],
    [chNo.length, 'chapters have no videos yet', '#chapters'],
    [hidden.length, 'videos are hidden from the site', '#videos'],
  ].filter(([n]) => n) as [number, string, string][];
  shell('dashboard', demo ? 'Welcome to the ACE admin' : `Welcome back${me ? `, ${me.login}` : ''}`, `
    <div class="stats">
      ${stat(v.length, 'videos', '#videos')}${stat(mins, 'minutes of lessons')}${stat(`${14 - chNo.length}/14`, 'chapters with videos', '#chapters')}${stat(boardN, 'board questions solved', '#questions')}${stat(`${withT}/${v.length}`, 'with transcripts', '#videos')}
    </div>
    <div class="grid2">
      <div class="card">
        <h2>Quick actions</h2>
        <div class="qa">
          <a class="btn primary" href="#new-video">${I.plus} Add a video</a>
          <a class="btn" href="#site">${I.text} Edit the announcement</a>
          <a class="btn" href="#questions">${I.q} Add a board question</a>
          ${can('owner') ? `<button class="btn" data-act="publish">${I.rocket} Publish the site now</button>` : ''}
        </div>
      </div>
      <div class="card">
        <h2>Things to look at</h2>
        ${health.length ? `<ul class="health">${health.map(([n, t, h]) => `<li><a href="${h}"><b>${n}</b> ${esc(t)}</a></li>`).join('')}</ul>` : '<p class="muted">Everything looks complete.</p>'}
      </div>
    </div>
    <div class="grid2">
      <div class="card"><h2>Publishing</h2><div id="d-runs"><p class="muted">${demo ? 'Connect GitHub to see when the site was last published.' : 'Loading…'}</p></div></div>
      <div class="card"><h2>Recent changes</h2><div id="d-commits"><p class="muted">${demo ? 'Connect GitHub to see recent changes.' : 'Loading…'}</p></div></div>
    </div>`);
  if (!gh || demo) return;
  gh.runs().then((r) => { $('#d-runs').innerHTML = runsList(r.workflow_runs.slice(0, 4)); }).catch((e) => ($('#d-runs').innerHTML = `<p class="muted">${esc(e.message)}</p>`));
  gh.commits(6).then((cs) => { $('#d-commits').innerHTML = `<ul class="list">${cs.map((c) => `<li><a href="${esc(c.html_url)}" target="_blank" rel="noopener">${esc(c.commit.message.split('\n')[0])}</a><small>${esc(c.commit.author.name)} · ${ago(c.commit.author.date)}</small></li>`).join('')}</ul>`; }).catch(() => {});
}

const pill = (status: string, conclusion: string | null) => {
  const s = status !== 'completed' ? ['run', status === 'queued' ? 'Waiting' : 'Publishing…'] : conclusion === 'success' ? ['ok', 'Published'] : conclusion === 'cancelled' ? ['mute', 'Cancelled'] : ['bad', 'Failed'];
  return `<span class="pill ${s[0]}">${s[1]}</span>`;
};
const runsList = (runs: { status: string; conclusion: string | null; html_url: string; created_at: string; event: string; head_commit?: { message: string } }[]) =>
  runs.length ? `<ul class="list">${runs.map((r) => `<li>${pill(r.status, r.conclusion)}<a href="${esc(r.html_url)}" target="_blank" rel="noopener">${esc((r.head_commit?.message || r.event).split('\n')[0])}</a><small>${ago(r.created_at)}</small></li>`).join('')}</ul>`
    : '<p class="muted">The site has not been published from main yet. Merge the website pull request, then turn on GitHub Pages (see Publishing).</p>';

function viewChapters() {
  const rows = data.chapters.chapters.map((c) => {
    const n = data.videos.filter((v) => v.chapter === c.n).length;
    return `<tr><td class="num">${c.n}</td><td><a href="#chapter-${c.n}"><b>${esc(c.title)}</b></a><small>${esc(c.short || '')}</small></td><td>Part ${c.part}</td><td class="num">${c.marks}</td><td class="num">${n || '<span class="pill mute">none</span>'}</td><td><a class="btn sm" href="#chapter-${c.n}">Edit</a></td></tr>`;
  }).join('');
  shell('chapters', 'Chapters', `<p class="lead muted">The 14 chapters of the 81-E book. Edit the name, description, marks and the marks-by-year chart shown on the site.</p>
    <div class="card flush"><table class="tbl"><thead><tr><th>#</th><th>Chapter</th><th>Book</th><th class="num">Marks</th><th class="num">Videos</th><th></th></tr></thead><tbody>${rows}</tbody></table></div>`);
}

function viewChapter(n: number) {
  const c = chName(n);
  if (!c) return viewChapters();
  const years = data.chapters.subject.years;
  shell('chapter', `Chapter ${c.n}: ${c.title}`, `
    <form class="form card" id="ch-form">
      <div class="row2"><label>Title<input name="title" value="${esc(c.title)}" required></label><label>Short name <small>(cards, menus)</small><input name="short" value="${esc(c.short || '')}"></label></div>
      <label>Description <small>(one or two sentences on the chapter card)</small><textarea name="blurb" rows="3">${esc(c.blurb)}</textarea></label>
      <div class="row3">
        <label>Textbook part<select name="part"><option value="1" ${c.part === 1 ? 'selected' : ''}>Part 1</option><option value="2" ${c.part === 2 ? 'selected' : ''}>Part 2</option></select></label>
        <label>Pages<input name="pages" value="${esc(c.pages)}"></label>
        <label>Picture on the card<select name="motif">${snap.motifs.map((m) => `<option ${m === c.motif ? 'selected' : ''}>${m}</option>`).join('')}</select></label>
      </div>
      <fieldset><legend>2026–27 blueprint: how many questions of each mark</legend>
        <div class="row5">${[1, 2, 3, 4, 5].map((k) => `<label>${k}-mark<input type="number" min="0" max="9" name="bp${k}" value="${c.blueprint[k] || 0}"></label>`).join('')}</div>
        <p class="muted small">Total: <b id="bp-total">${c.marks}</b> marks (worked out for you).</p>
      </fieldset>
      <fieldset><legend>Marks in each year's paper (for the chart)</legend>
        <div class="row6">${years.map((y, i) => `<label>${y}<input type="number" min="0" max="40" name="y${i}" value="${c.byYear[i] ?? 0}"></label>`).join('')}</div>
      </fieldset>
      <label>Textbook sections <small>(one per line)</small><textarea name="sections" rows="4">${esc(c.sections.join('\n'))}</textarea></label>
      <div class="formacts"><a class="btn ghost" href="#chapters">Back</a><a class="btn ghost" href="${esc(siteUrl(`maths/ch${pad(c.n)}-${c.slug}/`))}" target="_blank" rel="noopener">${I.ext} View on the site</a><button class="btn primary" type="submit">Save chapter</button></div>
    </form>`);
  const form = $<HTMLFormElement>('#ch-form');
  const total = () => [1, 2, 3, 4, 5].reduce((s, k) => s + k * (+val(`bp${k}`) || 0), 0);
  form.oninput = () => ($('#bp-total').textContent = String(total()));
  form.onsubmit = async (e) => {
    e.preventDefault();
    await busy($('#ch-form button[type=submit]'), 'Saving…', async () => {
      const bp: Record<string, number> = {};
      [1, 2, 3, 4, 5].forEach((k) => { const x = +val(`bp${k}`) || 0; if (x) bp[k] = x; });
      Object.assign(c, {
        title: val('title'), short: val('short') || undefined, blurb: val('blurb'), part: +val('part'), pages: val('pages'), motif: val('motif'),
        blueprint: bp, marks: total(), byYear: years.map((_, i) => +val(`y${i}`) || 0),
        sections: val('sections').split('\n').map((s) => s.trim()).filter(Boolean),
      });
      if (!c.short) delete c.short;
      await save([{ path: 'packages/catalog/data/chapters.json', text: JSON.stringify(data.chapters, null, 2) + '\n' }], `Chapter ${c.n}: update details`);
    });
  };
}

function viewVideos() {
  const q = sessionStorage.getItem('adm:vq') || '', fch = sessionStorage.getItem('adm:vch') || '';
  const hidden = new Set(data.site.hiddenVideos || []);
  const rows = data.videos.map((v) => {
    const t = v.narrationJson || v.transcriptLen || data.transcripts[v.id]?.length;
    const status = v.mp4 === undefined && data.loaded && !demo ? '<span class="pill warn" title="In the snapshot but not on main yet (waiting in a pull request)">not on main</span>' : hidden.has(v.id) ? '<span class="pill mute">hidden</span>' : '<span class="pill ok">live</span>';
    return `<tr data-ch="${v.chapter}" data-q="${esc(`${v.id} ${v.title}`.toLowerCase())}">
      <td><img class="thumb" src="${esc(siteUrl(`posters/${v.id}.webp`))}" alt="" loading="lazy" width="96" height="54" onerror="this.style.visibility='hidden'"></td>
      <td><a href="#video-${vidKey(v.id)}"><b>${esc(v.title)}</b></a><small>${v.id} · Ch ${v.chapter} ${esc(chName(v.chapter)?.short || chName(v.chapter)?.title || '')}</small></td>
      <td class="num">${clock(v.duration)}</td><td class="num">${v.board.length || '–'}</td><td>${t ? '✓' : '<span class="muted">–</span>'}</td><td>${status}</td>
      <td class="acts-c"><a class="btn sm" href="#video-${vidKey(v.id)}">Edit</a></td></tr>`;
  }).join('');
  shell('videos', 'Videos', `
    <div class="filters">
      <input type="search" id="vq" placeholder="Search by title or id, e.g. Ch05_02 or median" value="${esc(q)}">
      <select id="vch"><option value="">All chapters</option>${data.chapters.chapters.map((c) => `<option value="${c.n}" ${String(c.n) === fch ? 'selected' : ''}>Ch ${c.n} · ${esc(c.short || c.title)}</option>`).join('')}</select>
      <span class="muted" id="vcount"></span>
    </div>
    <div class="card flush"><table class="tbl vids"><thead><tr><th></th><th>Video</th><th class="num">Length</th><th class="num">Board Qs</th><th>Transcript</th><th>Status</th><th></th></tr></thead><tbody>${rows}</tbody></table></div>`,
    `<a class="btn primary" href="#new-video">${I.plus} Add a video</a>`);
  const apply = () => {
    const qq = ($<HTMLInputElement>('#vq').value || '').toLowerCase(), cc = $<HTMLSelectElement>('#vch').value;
    sessionStorage.setItem('adm:vq', qq); sessionStorage.setItem('adm:vch', cc);
    let n = 0;
    app.querySelectorAll<HTMLElement>('tbody tr').forEach((tr) => { const ok = (!cc || tr.dataset.ch === cc) && (!qq || tr.dataset.q!.includes(qq)); tr.hidden = !ok; if (ok) n++; });
    $('#vcount').textContent = `${n} of ${data.videos.length}`;
  };
  $('#vq').oninput = apply; $('#vch').onchange = apply; apply();
}

async function viewVideo(key: string) {
  const v = findVid(key);
  if (!v) { toast('That video was not found.', 'err'); location.hash = '#videos'; return; }
  shell('video', v.title, '<p class="muted">Loading the notes…</p>');
  const md = await notesOf(v).catch((e) => { toast(e.message, 'err'); return ''; });
  const hidden = (data.site.hiddenVideos || []).includes(v.id);
  const tr = data.transcripts[v.id] || [];
  const c = chName(v.chapter);
  const pageUrl = v.url ? siteUrl(v.url) : c ? siteUrl(`maths/ch${pad(c.n)}-${c.slug}/${pad(v.n)}-${v.folder.split('/').pop()!.replace(/^Ch\d\d_\d\d_/, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}/`) : ROOT;
  shell('video', v.title, `
    <div class="vhead card">
      <img class="thumb big" src="${esc(siteUrl(`posters/${v.id}.webp`))}" alt="" width="240" height="135" onerror="this.style.visibility='hidden'">
      <div><p class="muted">${v.id} · Chapter ${v.chapter} · Video ${v.n} · ${clock(v.duration)}</p>
        <p class="mono small">${esc(v.folder)}/</p>
        <div class="qa"><a class="btn sm" href="${esc(pageUrl)}" target="_blank" rel="noopener">${I.ext} View on the site</a><a class="btn sm" href="${esc(ghUrl(`/tree/main/${v.folder}`))}" target="_blank" rel="noopener">${I.ext} Folder on GitHub</a>
        <button class="btn sm" data-act="toggle-hide">${hidden ? `${I.eye} Show on the site` : `${I.eyeOff} Hide from the site`}</button></div>
        ${hidden ? '<p class="pill mute">Hidden: students can\'t see this video.</p>' : ''}
      </div>
    </div>
    <div class="tabs" role="tablist">
      <button role="tab" aria-selected="true" data-tab="notes">Notes & practice</button>
      <button role="tab" aria-selected="false" data-tab="board">Board questions (${parseBoard(md).length})</button>
      <button role="tab" aria-selected="false" data-tab="transcript">Transcript</button>
      <button role="tab" aria-selected="false" data-tab="file">Video file</button>
    </div>
    <div class="tabp" data-panel="notes">
      <div class="form card">
        <label>Title shown on the site<input name="vtitle" value="${esc(titleFromMd(md) || v.title)}"></label>
        <div class="mdbar">
          <span class="muted small">Markdown. A "## Practice" section becomes the Practice tab; a table with Paper, Q and Marks columns lists board questions.</span>
          <span class="seg"><button type="button" data-mdview="edit" aria-pressed="true">Write</button><button type="button" data-mdview="split" aria-pressed="false">Side by side</button><button type="button" data-mdview="preview" aria-pressed="false">Preview</button></span>
        </div>
        <div class="md split-edit" id="md">
          <textarea id="mdsrc" spellcheck="true">${esc(md)}</textarea>
          <div class="mdprev prose" id="mdprev"></div>
        </div>
        <div class="formacts"><span class="muted small" id="mdstate"></span><button class="btn primary" data-act="save-notes" ${v.notesFile || demo ? '' : ''}>Save notes</button></div>
      </div>
    </div>
    <div class="tabp" data-panel="board" hidden>
      <div class="card">
        <div class="rowhead"><h2>Past board questions solved in this video</h2><button class="btn primary sm" data-act="add-q">${I.plus} Add one</button></div>
        <div id="boardlist"></div>
      </div>
    </div>
    <div class="tabp" data-panel="transcript" hidden>
      <div class="form card">
        ${v.narrationJson ? '<p class="note">This video has a narration file in its folder; the site uses that for the transcript. Text saved here is used only if that file is removed.</p>' : ''}
        <label>Transcript <small>(one paragraph per line; leave empty to use the narration in the video's source)</small><textarea id="trsrc" rows="16">${esc(tr.join('\n'))}</textarea></label>
        <div class="formacts"><button class="btn primary" data-act="save-tr">Save transcript</button></div>
      </div>
    </div>
    <div class="tabp" data-panel="file" hidden>
      <div class="form card">
        <p>Current file: <span class="mono">${esc(v.mp4 || '(not on main)')}</span></p>
        <label>Replace with a new MP4 <small>(up to 95 MB from the browser)</small><input type="file" id="mp4" accept="video/mp4"></label>
        <p class="muted small">The site makes a new 720p web copy and poster when it next publishes. Bigger files: push them with git.</p>
        <div class="formacts"><span class="muted small" id="upstate"></span><button class="btn primary" data-act="replace-mp4">Upload and replace</button></div>
      </div>
    </div>`, `<a class="btn ghost" href="#videos">← All videos</a>`);

  // Notes editor with live preview.
  const src = $<HTMLTextAreaElement>('#mdsrc'), prev = $('#mdprev');
  const render = () => { prev.innerHTML = marked.parse(src.value.replace(/^#\s+.+\n/, '')) as string; };
  render();
  let dirty = false;
  src.oninput = () => { render(); dirty = true; $('#mdstate').textContent = 'Unsaved changes'; renderBoard(); };
  app.querySelectorAll<HTMLButtonElement>('[data-mdview]').forEach((b) => (b.onclick = () => {
    app.querySelectorAll('[data-mdview]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    $('#md').className = `md split-${b.dataset.mdview}`;
  }));
  app.querySelectorAll<HTMLButtonElement>('[data-tab]').forEach((b) => (b.onclick = () => {
    app.querySelectorAll('[data-tab]').forEach((x) => x.setAttribute('aria-selected', String(x === b)));
    app.querySelectorAll<HTMLElement>('[data-panel]').forEach((p) => (p.hidden = p.dataset.panel !== b.dataset.tab));
  }));
  const renderBoard = () => {
    const rows = parseBoard(src.value);
    $('#boardlist').innerHTML = rows.length ? `<table class="tbl"><thead><tr><th>Paper</th><th>Q</th><th class="num">Marks</th><th>Question</th><th>Answer</th></tr></thead><tbody>${rows.map((b) => `<tr><td>${esc(b.paper)}</td><td>${esc(b.q)}</td><td class="num">${b.marks}</td><td>${esc(b.question)}</td><td>${esc(b.answer)}</td></tr>`).join('')}</tbody></table><p class="muted small">To change or remove one, edit its row in the notes table.</p>`
      : '<p class="muted">None listed yet. Add one, or add a table with Paper, Q and Marks columns to the notes.</p>';
    const t = app.querySelector('[data-tab=board]'); if (t) t.textContent = `Board questions (${rows.length})`;
  };
  renderBoard();
  addEventListener('beforeunload', (e) => { if (dirty) e.preventDefault(); }, { once: true });

  const notesPath = v.notesFile || `${v.folder}/${v.id}_notes.md`;
  const saveNotes = async (btn: HTMLElement | null, message: string) => busy(btn, 'Saving…', async () => {
    const text = setTitleInMd(src.value, val('vtitle'));
    src.value = text; v.notesMd = text; v.title = val('vtitle'); v.board = parseBoard(text); v.notesFile = notesPath;
    await save([{ path: notesPath, text }], message);
    dirty = false; $('#mdstate').textContent = 'Saved';
  });
  app.onclick = async (e) => {
    const a = (e.target as HTMLElement).closest<HTMLElement>('[data-act]');
    if (!a) return;
    const act = a.dataset.act;
    if (act === 'save-notes') await saveNotes(a, `${v.id}: update notes`);
    if (act === 'add-q') {
      const b = await questionDialog();
      if (!b) return;
      src.value = appendBoardRow(src.value, b); render(); renderBoard();
      await saveNotes(a, `${v.id}: add board question ${b.year} Q${b.q}`);
    }
    if (act === 'save-tr') await busy(a, 'Saving…', async () => {
      const lines = $<HTMLTextAreaElement>('#trsrc').value.split('\n').map((s) => s.trim()).filter(Boolean);
      if (lines.length) data.transcripts[v.id] = lines; else delete data.transcripts[v.id];
      v.transcriptLen = lines.length;
      await save([{ path: 'packages/catalog/data/transcripts.json', text: JSON.stringify(Object.fromEntries(Object.entries(data.transcripts).sort()), null, 1) }], `${v.id}: update transcript`);
    });
    if (act === 'toggle-hide') {
      const h = new Set(data.site.hiddenVideos || []);
      const hide = !h.has(v.id);
      if (hide && !(await confirmBox('Hide this video?', `"${v.title}" will disappear from the website after the next publish. Nothing is deleted; you can show it again any time.`, 'Hide it'))) return;
      await busy(a, 'Saving…', async () => {
        hide ? h.add(v.id) : h.delete(v.id);
        data.site.hiddenVideos = [...h].sort();
        await save([{ path: 'packages/catalog/data/site.json', text: JSON.stringify(data.site, null, 2) + '\n' }], `${hide ? 'Hide' : 'Show'} ${v.id} on the site`);
        viewVideo(key);
      });
    }
    if (act === 'replace-mp4') {
      const f = $<HTMLInputElement>('#mp4').files?.[0];
      if (!f) return toast('Choose an MP4 file first.', 'err');
      if (f.size > 95 * 1024 * 1024) return toast(`That file is ${Math.round(f.size / 1048576)} MB. GitHub accepts up to about 95 MB from the browser; push bigger files with git.`, 'err');
      if (!(await confirmBox('Replace the video file?', `The current ${v.mp4 || 'file'} will be replaced by ${f.name}. The old version stays in the repository history.`, 'Replace it'))) return;
      await busy(a, 'Uploading…', async () => {
        const b64 = await fileToBase64(f, (p) => ($('#upstate').textContent = `Reading ${Math.round(p * 100)}%`));
        $('#upstate').textContent = 'Sending to GitHub… (this can take a minute)';
        const target = `${v.folder}/${v.mp4 || `${v.folder.split('/').pop()}.mp4`}`;
        await save([{ path: target, base64: b64 }], `${v.id}: replace video file`);
        $('#upstate').textContent = 'Done';
      });
    }
  };
}

function questionDialog(preset?: Partial<Board>): Promise<Board | null> {
  return new Promise((res) => {
    const d = $<HTMLDialogElement>('#qdlg');
    const f = $<HTMLFormElement>('#qform');
    f.reset();
    if (preset?.year) (f.elements.namedItem('year') as HTMLInputElement).value = String(preset.year);
    $('#q-cancel').onclick = () => { d.close(); res(null); };
    f.onsubmit = (e) => {
      e.preventDefault();
      const g = (n: string) => ((f.elements.namedItem(n) as HTMLInputElement).value || '').trim();
      const year = +g('year');
      d.close();
      res({ year, paper: g('paper') || `SSLC ${year}`, q: g('q'), marks: +g('marks'), question: g('question'), answer: g('answer') });
    };
    d.showModal();
  });
}

function viewNewVideo() {
  const chs = data.chapters.chapters;
  shell('new-video', 'Add a video', `
    <form class="form card" id="nv">
      <p class="lead muted">Create the video's folder with its MP4 and notes in one step. The website lists it automatically after the next publish.</p>
      <div class="row3">
        <label>Chapter<select name="ch">${chs.map((c) => `<option value="${c.n}">Ch ${c.n} · ${esc(c.title)}</option>`).join('')}</select></label>
        <label>Video number<input name="num" type="number" min="1" max="30" required></label>
        <label>Title<input name="title" required placeholder="e.g. Sum of First n Terms"></label>
      </div>
      <p class="muted small">Folder: <span class="mono" id="nv-folder"></span></p>
      <label>Video file (MP4, up to 95 MB)<input type="file" name="mp4" accept="video/mp4" required></label>
      <label>Notes <small>(you can change these later)</small><textarea name="notes" rows="16" id="nv-notes"></textarea></label>
      <div class="formacts"><span class="muted small" id="nv-state"></span><button class="btn primary" type="submit">${I.plus} Create the video</button></div>
    </form>`);
  const f = $<HTMLFormElement>('#nv');
  const ch = () => chs.find((c) => c.n === +val('ch'))!;
  const nextNum = () => Math.max(0, ...data.videos.filter((v) => v.chapter === +val('ch')).map((v) => v.n)) + 1;
  const folderOf = () => `Ch${pad(+val('ch'))}_${pad(+val('num') || 1)}_${(val('title') || 'Title').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '')}`;
  let touched = false;
  const template = () => `# Ch${pad(ch().n)}_${pad(+val('num') || 1)} · ${ch().title} · ${val('title') || 'Title'}\n\nWhat this video covers, in one or two sentences.\n\n## Board questions in this video\n\n| Paper | Q | Marks | Question | Answer |\n|---|---|---|---|---|\n\n## Practice (try these, then check)\n\n1. First practice question. **Answer:** its answer\n`;
  const refresh = () => {
    $('#nv-folder').textContent = `videos/ch${pad(ch().n)}-${ch().slug}/${folderOf()}/`;
    if (!touched) $<HTMLTextAreaElement>('#nv-notes').value = template();
  };
  $<HTMLInputElement>('[name=num]').value = String(nextNum());
  $<HTMLSelectElement>('[name=ch]').onchange = () => { $<HTMLInputElement>('[name=num]').value = String(nextNum()); refresh(); };
  f.oninput = (e) => { if ((e.target as HTMLElement).id === 'nv-notes') touched = true; refresh(); };
  refresh();
  f.onsubmit = async (e) => {
    e.preventDefault();
    const file = $<HTMLInputElement>('[name=mp4]').files?.[0];
    if (!file) return toast('Choose the MP4 file.', 'err');
    if (file.size > 95 * 1024 * 1024) return toast(`That file is ${Math.round(file.size / 1048576)} MB. GitHub accepts up to about 95 MB from the browser; push bigger files with git.`, 'err');
    const id = `Ch${pad(ch().n)}_${pad(+val('num'))}`;
    if (data.videos.some((v) => v.id === id) && !(await confirmBox(`${id} already exists`, 'A video with this chapter and number is already on the site. Creating another will make two videos with the same number.', 'Create anyway'))) return;
    await busy($('#nv button[type=submit]'), 'Uploading…', async () => {
      const folder = `videos/ch${pad(ch().n)}-${ch().slug}/${folderOf()}`;
      const b64 = await fileToBase64(file, (p) => ($('#nv-state').textContent = `Reading the file ${Math.round(p * 100)}%`));
      $('#nv-state').textContent = 'Sending to GitHub… (large files take a minute)';
      const notes = $<HTMLTextAreaElement>('#nv-notes').value;
      await save([{ path: `${folder}/${folderOf()}.mp4`, base64: b64 }, { path: `${folder}/${id}_notes.md`, text: notes }], `Add ${id}: ${val('title')}`);
      data.videos.push({ id, chapter: ch().n, n: +val('num'), title: val('title'), folder, notesFile: `${folder}/${id}_notes.md`, notesMd: notes, duration: null, board: parseBoard(notes), transcriptLen: 0, mp4: `${folderOf()}.mp4` });
      data.videos.sort((a, b) => a.chapter - b.chapter || a.n - b.n);
      location.hash = `#video-${vidKey(id)}`;
    });
  };
}

function viewQuestions() {
  const items = data.videos.flatMap((v) => v.board.map((b) => ({ ...b, v })));
  const seen = new Set<string>();
  const uniq = items.filter((x) => { const k = `${x.year}-${x.q}-${x.v.chapter}`; if (seen.has(k)) return false; seen.add(k); return true; }).sort((a, b) => b.year - a.year || parseFloat(a.q) - parseFloat(b.q));
  const years = [...new Set(uniq.map((x) => x.year))].sort((a, b) => b - a);
  shell('questions', 'Board questions', `
    <p class="lead muted">Every past-paper question solved in a video. They feed the Past papers page and the Practice flashcards (questions with an answer become flashcards). Each one lives in its video's notes.</p>
    <div class="filters">
      <input type="search" id="qq" placeholder="Search the wording">
      <select id="qy"><option value="">All years</option>${years.map((y) => `<option>${y}</option>`).join('')}</select>
      <select id="qc"><option value="">All chapters</option>${data.chapters.chapters.map((c) => `<option value="${c.n}">Ch ${c.n} · ${esc(c.short || c.title)}</option>`).join('')}</select>
      <span class="muted" id="qcount"></span>
    </div>
    <div class="card flush"><table class="tbl"><thead><tr><th>Year</th><th>Q</th><th class="num">Marks</th><th>Question</th><th>Answer</th><th>Video</th></tr></thead><tbody>
      ${uniq.map((x) => `<tr data-y="${x.year}" data-c="${x.v.chapter}" data-t="${esc(`${x.question} ${x.answer}`.toLowerCase())}"><td>${x.year}</td><td>${esc(x.q)}</td><td class="num">${x.marks}</td><td>${esc(x.question) || '<span class="muted">(wording not given)</span>'}</td><td>${esc(x.answer) || '<span class="pill warn">no answer</span>'}</td><td><a href="#video-${vidKey(x.v.id)}">${x.v.id}</a></td></tr>`).join('')}
    </tbody></table></div>`, `<button class="btn primary" data-act="add-q-any">${I.plus} Add a board question</button>`);
  const apply = () => {
    const q = ($<HTMLInputElement>('#qq').value || '').toLowerCase(), y = $<HTMLSelectElement>('#qy').value, c = $<HTMLSelectElement>('#qc').value;
    let n = 0;
    app.querySelectorAll<HTMLElement>('tbody tr').forEach((tr) => { const ok = (!y || tr.dataset.y === y) && (!c || tr.dataset.c === c) && (!q || tr.dataset.t!.includes(q)); tr.hidden = !ok; if (ok) n++; });
    $('#qcount').textContent = `${n} of ${uniq.length}`;
  };
  $('#qq').oninput = apply; $('#qy').onchange = apply; $('#qc').onchange = apply; apply();
  app.onclick = async (e) => {
    if (!(e.target as HTMLElement).closest('[data-act=add-q-any]')) return;
    const d = $<HTMLDialogElement>('#pickv');
    $('#pickv-list').innerHTML = `<select id="pickv-sel">${data.videos.map((v) => `<option value="${vidKey(v.id)}">${v.id} · ${esc(v.title)}</option>`).join('')}</select>`;
    $('#pickv-go').onclick = () => { const k = $<HTMLSelectElement>('#pickv-sel').value; d.close(); location.hash = `#video-${k}`; setTimeout(() => (app.querySelector<HTMLElement>('[data-tab=board]')?.click()), 600); };
    $('#pickv-cancel').onclick = () => d.close();
    d.showModal();
  };
}

function viewSite() {
  const s = data.site;
  shell('site', 'Site content', `
    <form class="form" id="sf">
      <div class="card">
        <div class="rowhead"><h2>Announcement bar</h2><label class="switch"><input type="checkbox" name="on" ${s.announcement.on ? 'checked' : ''}><span></span> Show it</label></div>
        <p class="muted small">A short message that pops up at the bottom of every page (students can close it): a new chapter, exam tips, a holiday notice.</p>
        <label>Message<input name="atext" value="${esc(s.announcement.text)}" maxlength="140"></label>
        <div class="row2"><label>Button text<input name="alinkText" value="${esc(s.announcement.linkText)}"></label><label>Button link <small>(a page on the site, like /maths/practice/, or a full web address)</small><input name="alink" value="${esc(s.announcement.link)}"></label></div>
        <div class="annprev" id="annprev"></div>
      </div>
      <div class="card">
        <h2>Home page headline</h2>
        <div class="row2"><label>First line<input name="htitle" value="${esc(s.hero.title)}"></label><label>Coloured line<input name="hhl" value="${esc(s.hero.highlight)}"></label></div>
        <label>Text under the headline<textarea name="hlede" rows="3">${esc(s.hero.lede)}</textarea></label>
        <div class="heroprev" id="heroprev"></div>
      </div>
      <div class="card">
        <h2>Footer note</h2>
        <label>Shown at the bottom of every page<textarea name="foot" rows="3">${esc(s.footerNote)}</textarea></label>
      </div>
      <div class="formacts sticky"><a class="btn ghost" href="${esc(ROOT)}" target="_blank" rel="noopener">${I.ext} Open the website</a><button class="btn primary" type="submit">Save site content</button></div>
    </form>`);
  const f = $<HTMLFormElement>('#sf');
  const prev = () => {
    const on = $<HTMLInputElement>('[name=on]').checked;
    $('#annprev').innerHTML = on && val('atext') ? `<div class="annbar"><i></i>${esc(val('atext'))} ${val('alink') ? `<u>${esc(val('alinkText') || 'Open')} →</u>` : ''}</div>` : '<p class="muted small">The bar is off.</p>';
    $('#heroprev').innerHTML = `<b>${esc(val('htitle'))}</b><b class="grad">${esc(val('hhl'))}</b><p>${esc(val('hlede'))}</p>`;
  };
  f.oninput = prev; prev();
  f.onsubmit = async (e) => {
    e.preventDefault();
    await busy($('#sf button[type=submit]'), 'Saving…', async () => {
      Object.assign(s, {
        announcement: { on: $<HTMLInputElement>('[name=on]').checked, text: val('atext'), linkText: val('alinkText'), link: val('alink') },
        hero: { ...s.hero, title: val('htitle'), highlight: val('hhl'), lede: val('hlede') },
        footerNote: val('foot'),
      });
      await save([{ path: 'packages/catalog/data/site.json', text: JSON.stringify(s, null, 2) + '\n' }], 'Update site content');
    });
  };
}

async function viewPublish() {
  shell('publish', 'Publishing', `
    <div class="card steps">
      <h2>How publishing works</h2>
      <ol>
        <li><b>You save</b> something here. It becomes a change (a commit) in the GitHub repository${curRole() === 'editor' ? ', on your own pull request that the owner approves and merges first' : reviewing() ? ', on a pull request you merge first' : ''}.</li>
        <li><b>GitHub rebuilds the site</b> with the Site workflow: it lists new videos, makes 720p web copies and posters, and builds every page. It takes about 3–5 minutes, longer when new videos need encoding.</li>
        <li><b>The new version goes live</b> on <a href="${esc(snap.liveUrl)}" target="_blank" rel="noopener">${esc(snap.liveUrl.replace(/^https:\/\//, ''))}</a>.</li>
      </ol>
      <div class="qa">${can('owner') ? `<button class="btn primary" data-act="publish">${I.rocket} Publish now</button>` : '<span class="muted small">Only the owner can start a publish.</span>'}<a class="btn" href="${esc(ghUrl('/actions/workflows/site.yml'))}" target="_blank" rel="noopener">${I.ext} Workflow on GitHub</a></div>
    </div>
    <div class="grid2">
      <div class="card"><h2>Recent publishes</h2><div id="p-runs"><p class="muted">${demo ? 'Connect GitHub to see this.' : 'Loading…'}</p></div></div>
      <div class="card"><h2>Hosting</h2><div id="p-host"><p class="muted">${demo ? 'Connect GitHub to see this.' : 'Loading…'}</p></div></div>
    </div>`);
  if (!gh || demo) return;
  const g = gh;
  const refresh = () => g.runs().then((r) => ($('#p-runs').innerHTML = runsList(r.workflow_runs))).catch((e) => ($('#p-runs').innerHTML = `<p class="muted">${esc(e.message)}</p>`));
  refresh();
  const t = setInterval(() => { if (!document.getElementById('p-runs')) return clearInterval(t); refresh(); }, 20000);
  const [pages, rel] = await Promise.all([g.pages(), g.release()]);
  const n720 = rel?.assets.filter((a) => a.name.endsWith('_720p.mp4')).length ?? 0;
  $('#p-host').innerHTML = `<ul class="list">
    <li>${pages ? '<span class="pill ok">On</span>' : '<span class="pill warn">Off</span>'} GitHub Pages ${pages ? `<a href="${esc(pages.html_url)}" target="_blank" rel="noopener">${esc(pages.html_url)}</a>` : `· turn it on in <a href="${esc(ghUrl('/settings/pages'))}" target="_blank" rel="noopener">Settings › Pages</a> (Source: GitHub Actions)`}</li>
    <li>${rel ? '<span class="pill ok">Ready</span>' : '<span class="pill warn">Not yet</span>'} Web copies of the videos: ${n720} of ${data.videos.length} ${rel ? `<a href="${esc(rel.html_url)}" target="_blank" rel="noopener">media release</a>` : '(made on the first publish)'}</li>
  </ul>`;
}

function viewSettings() {
  shell('settings', 'Settings', `
    <div class="card">
      <h2>GitHub connection</h2>
      ${demo || !gh ? `<p class="muted">Not connected. You're in demo mode.</p><a class="btn primary" href="#signin">Connect GitHub</a>`
        : `<p>Connected as <b>${esc(me?.login)}</b> to <a href="${esc(ghUrl())}" target="_blank" rel="noopener">${esc(`${gh.c.owner}/${gh.c.repo}`)}</a>.</p><button class="btn" data-act="signout">Sign out on this device</button>`}
    </div>
    <div class="card">
      <h2>Your role: ${ROLE_INFO[curRole()].label}</h2>
      <p class="muted">${esc(ROLE_INFO[curRole()].what)}</p>
      ${demo ? `<label class="inline">Preview the admin as <select id="demo-role">${(['owner', 'editor', 'viewer'] as Role[]).map((x) => `<option value="${x}" ${x === settings.demoRole ? 'selected' : ''}>${ROLE_INFO[x].label}</option>`).join('')}</select></label>` : can('owner') ? '<p class="small">Manage who has which role on <a href="#team">Team &amp; roles</a>.</p>' : ''}
    </div>
    ${curRole() === 'owner' ? `<div class="card form">
      <h2>When I save</h2>
      <label class="radio"><input type="radio" name="mode" value="direct" ${settings.saveMode === 'direct' ? 'checked' : ''}><span><b>Publish straight away</b><small>Changes go to main and the site updates in a few minutes. Simplest.</small></span></label>
      <label class="radio"><input type="radio" name="mode" value="review" ${settings.saveMode === 'review' ? 'checked' : ''}><span><b>Send for review first</b><small>Changes collect on a "${REVIEW_BRANCH}" branch with one pull request. Merge it on GitHub when you're happy.</small></span></label>
    </div>` : curRole() === 'editor' ? `<div class="card"><h2>When I save</h2><p class="muted">Your changes collect on your own branch${me ? ` (<span class="mono">${esc(editorBranch())}</span>)` : ''} with one pull request. The owner approves and merges it to publish. After it is merged, your next save starts a fresh one.</p></div>` : ''}`);
  const dr = app.querySelector<HTMLSelectElement>('#demo-role');
  if (dr) dr.onchange = () => { settings.demoRole = dr.value as Role; localStorage.setItem(LSS, JSON.stringify(settings)); toast(`Previewing as ${ROLE_INFO[settings.demoRole].label}.`, 'info'); viewSettings(); };
  app.querySelectorAll<HTMLInputElement>('[name=mode]').forEach((r) => (r.onchange = async () => {
    settings.saveMode = r.value as 'direct' | 'review';
    localStorage.setItem(LSS, JSON.stringify(settings));
    if (gh && !demo) { gh.c.branch = readBranch(); if (reviewing()) await gh.freshReviewBranch(REVIEW_BRANCH, 'main').catch(() => {}); await loadLive().catch(() => {}); }
    toast(settings.saveMode === 'review' ? 'Saves now go to a pull request for review.' : 'Saves now publish straight away.', 'info');
    viewSettings();
  }));
  app.onclick = async (e) => {
    if (!(e.target as HTMLElement).closest('[data-act=signout]')) return;
    if (!(await confirmBox('Sign out?', 'The token will be removed from this browser. You can paste it again any time.', 'Sign out'))) return;
    localStorage.removeItem(LS); sessionStorage.removeItem(LS); gh = null; me = null; conn = null;
    location.hash = '#signin'; route();
  };
}

// ------------------------------------------------------------------ team & roles (owner only)
const RULESET_NAME = 'ACE admin: protect main';
const rulesetBody = () => ({
  name: RULESET_NAME, target: 'branch', enforcement: 'active',
  conditions: { ref_name: { include: ['~DEFAULT_BRANCH'], exclude: [] } },
  // Repository admins (the owner) may still save straight to main and merge without a review.
  bypass_actors: [{ actor_id: 5, actor_type: 'RepositoryRole', bypass_mode: 'always' }],
  rules: [
    { type: 'deletion' },
    { type: 'non_fast_forward' },
    // Everyone else goes through a pull request that a code owner (see .github/CODEOWNERS) approves.
    { type: 'pull_request', parameters: { required_approving_review_count: 1, dismiss_stale_reviews_on_push: true, require_code_owner_review: true, require_last_push_approval: false, required_review_thread_resolution: false } },
  ],
});

async function viewTeam() {
  const owner = conn?.owner || snap.owner;
  const draft: Team = structuredClone(team);
  if (!listedRole(owner)) draft.users = { [owner]: 'owner', ...draft.users };
  const roleSel = (name: string, cur: Role, opts: Role[] = ['editor', 'viewer']) => `<select name="${esc(name)}">${opts.map((x) => `<option value="${x}" ${x === cur ? 'selected' : ''}>${ROLE_INFO[x].label}</option>`).join('')}</select>`;
  shell('team', 'Team & roles', `
    <p class="lead muted">Choose who can do what in this admin. GitHub enforces it: only the owner can change the live site directly; editors can only propose changes that the owner approves.</p>
    <div class="roles3">${(['owner', 'editor', 'viewer'] as Role[]).map((x) => `<div class="card role-card"><span class="role-chip ${x}">${ROLE_INFO[x].label}</span><p class="small">${esc(ROLE_INFO[x].what)}</p></div>`).join('')}</div>
    <div class="card" id="t-protect"><h2>1. Protect the live site</h2><p class="muted">${demo ? 'Connect GitHub to check this.' : 'Checking…'}</p></div>
    <form class="card form" id="t-form">
      <h2>2. People</h2>
      <table class="tbl"><thead><tr><th>GitHub username</th><th>Role</th><th>Access on GitHub</th><th></th></tr></thead><tbody id="t-rows"></tbody></table>
      <div class="row3 t-add">
        <label>Add someone <small>(their GitHub username)</small><input name="newlogin" placeholder="e.g. priya-k" autocomplete="off" pattern="[A-Za-z0-9-]{1,39}"></label>
        <label>Role${roleSel('newrole', 'editor')}</label>
        <div class="formacts"><button class="btn" type="button" data-act="t-add">${I.plus} Add</button></div>
      </div>
      <label class="inline">Anyone else who signs in gets ${roleSel('default', draft.default)}</label>
      <p class="muted small">Saving writes the list to <span class="mono">${TEAM_FILE}</span>. Editors also need write access on GitHub: use <b>Invite</b> after saving (or add them under <a href="${esc(ghUrl('/settings/access'))}" target="_blank" rel="noopener">Settings › Collaborators</a>). Viewers need no invitation.</p>
      <div class="formacts"><button class="btn primary" type="submit">Save the team</button></div>
    </form>`);
  let collab: Map<string, boolean> | null = null; // login -> has write
  let invites = new Map<string, number>();
  let accessErr = '';
  const rows = () => {
    $('#t-rows').innerHTML = Object.entries(draft.users).map(([login, r]) => {
      const isOwner = login.toLowerCase() === owner.toLowerCase();
      const has = collab?.get(login.toLowerCase());
      const inv = invites.get(login.toLowerCase());
      const access = isOwner ? '<span class="pill ok">Owner</span>'
        : collab == null ? `<span class="pill mute" title="${esc(accessErr)}">unknown</span>`
        : has ? '<span class="pill ok">Can write</span>' : inv ? '<span class="pill run">Invited</span>' : '<span class="pill mute">Read only</span>';
      const act = isOwner || demo ? '' : r === 'editor' && !has && !inv && collab ? `<button class="btn sm" type="button" data-act="t-invite" data-login="${esc(login)}">Invite</button>`
        : r !== 'editor' && (has || inv) ? `<button class="btn sm" type="button" data-act="t-revoke" data-login="${esc(login)}">Remove write access</button>` : '';
      return `<tr><td><a href="https://github.com/${esc(login)}" target="_blank" rel="noopener"><b>${esc(login)}</b></a></td>
        <td>${isOwner ? '<span class="role-chip owner">Owner</span>' : roleSel(`r:${login}`, r)}</td><td>${access}</td>
        <td class="acts-c">${act}${isOwner ? '' : ` <button class="btn sm ghost" type="button" data-act="t-del" data-login="${esc(login)}">Remove</button>`}</td></tr>`;
    }).join('');
  };
  rows();
  const f = $<HTMLFormElement>('#t-form');
  f.onchange = (e) => {
    const el = e.target as HTMLSelectElement;
    if (el.name.startsWith('r:')) draft.users[el.name.slice(2)] = el.value as Role;
    if (el.name === 'default') draft.default = el.value as Role;
    rows();
  };
  const refreshAccess = async () => {
    if (!gh || demo) return;
    try {
      const [cs, inv] = await Promise.all([gh.collaborators(), gh.invitations()]);
      collab = new Map(cs.map((c) => [c.login.toLowerCase(), !!c.permissions?.push]));
      invites = new Map(inv.filter((i) => i.invitee).map((i) => [i.invitee!.login.toLowerCase(), i.id]));
    } catch (e) { collab = null; accessErr = e instanceof Error ? e.message : String(e); }
    rows();
  };
  f.onsubmit = async (e) => {
    e.preventDefault();
    await busy($('#t-form button[type=submit]'), 'Saving…', async () => {
      const users = Object.fromEntries(Object.entries(draft.users).sort(([a, x], [b, y]) => RANK[y] - RANK[x] || a.localeCompare(b)));
      const out: Team = { default: draft.default, users };
      await save([{ path: TEAM_FILE, text: JSON.stringify(out, null, 2) + '\n' }], 'Admin: update team roles');
      if (!reviewing()) team = structuredClone(out);
    });
  };
  app.onclick = async (e) => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-act]');
    if (!b) return;
    const login = b.dataset.login || '';
    if (b.dataset.act === 't-add') {
      const l = val('newlogin');
      if (!/^[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}$/.test(l)) return toast('Type a GitHub username (letters, numbers and dashes).', 'err');
      if (listed(draft, l)) return toast(`${l} is already on the list.`, 'info');
      draft.users[l] = $<HTMLSelectElement>('[name=newrole]').value as Role;
      $<HTMLInputElement>('[name=newlogin]').value = '';
      rows();
      toast(`Added ${l}. Save the team to keep it${draft.users[l] === 'editor' ? ', then Invite them' : ''}.`, 'info');
    }
    if (b.dataset.act === 't-del') { delete draft.users[login]; rows(); }
    if (b.dataset.act === 't-invite' && gh) {
      await busy(b, 'Inviting…', async () => { await gh!.invite(login); toast(`Invited ${login}. They accept it on GitHub, then sign in here with a classic token (see the sign-in page).`, 'ok'); await refreshAccess(); });
    }
    if (b.dataset.act === 't-revoke' && gh) {
      if (!(await confirmBox(`Remove ${login}'s write access?`, 'They will no longer be able to push to the repository or open pull requests from its branches. They can still read it.', 'Remove access'))) return;
      await busy(b, 'Removing…', async () => {
        const id = invites.get(login.toLowerCase());
        if (id) await gh!.uninvite(id); else await gh!.removeCollaborator(login);
        toast(`${login} no longer has write access.`, 'ok'); await refreshAccess();
      });
    }
    if (b.dataset.act === 't-protect' && gh) {
      await busy(b, 'Turning on…', async () => {
        const id = Number(b.dataset.id || 0);
        if (id) await gh!.updateRuleset(id, rulesetBody()); else await gh!.createRuleset(rulesetBody());
        toast('The live site is protected. Only you can change main directly now.', 'ok'); await protect();
      });
    }
  };
  const protect = async () => {
    const box = $('#t-protect');
    if (!gh || demo) return;
    let rs: { id: number; name: string; enforcement: string }[] | null = null, err = '';
    try { rs = await gh.rulesets(); } catch (e) { err = e instanceof Error ? e.message : String(e); }
    const mine = rs?.find((r) => r.name === RULESET_NAME);
    const on = mine?.enforcement === 'active';
    box.innerHTML = `<div class="rowhead"><h2>1. Protect the live site</h2>${rs ? (on ? '<span class="pill ok">On</span>' : '<span class="pill warn">Off</span>') : ''}</div>
      <p class="muted">This GitHub rule is what makes the roles real. With it on, nobody but you can change <span class="mono">main</span> (the live site) directly. Editors' changes arrive as pull requests, and only your approval (you are the code owner) lets them merge. You can still save straight to main.</p>
      ${rs ? (on ? `<p class="small">Rule "${esc(RULESET_NAME)}" is active. <a href="${esc(ghUrl('/settings/rules'))}" target="_blank" rel="noopener">See it on GitHub</a></p>`
        : `<button class="btn primary" type="button" data-act="t-protect" data-id="${mine?.id || ''}">Turn on protection</button>`)
        : `<p class="small">Couldn't check the rules: ${esc(err)}</p><p class="small">Give your token <b>Administration: Read and write</b> to do this here, or set it up yourself in <a href="${esc(ghUrl('/settings/rules'))}" target="_blank" rel="noopener">Settings › Rules</a>: a branch ruleset for the default branch with "Require a pull request" (1 approval, code owner review), "Block force pushes" and "Restrict deletions", and Repository admin in the bypass list.</p>`}`;
  };
  await Promise.all([protect(), refreshAccess()]);
}
const listed = (t: Team, login: string) => Object.keys(t.users).some((k) => k.toLowerCase() === login.toLowerCase());

function viewHelp() {
  shell('help', 'Help', `
    <div class="grid2">
      <div class="card prose"><h2>Common jobs</h2>
        <p><b>Add a new video:</b> Add a video › pick the chapter, type the title, choose the MP4, save. It appears on the site after the next publish (a few minutes).</p>
        <p><b>Fix a typo in a lesson's notes or practice answers:</b> Videos › the video › Notes & practice › edit › Save notes.</p>
        <p><b>Add a past board question:</b> open its video › Board questions › Add one. It shows on the Past papers page and, with an answer, as a Practice flashcard.</p>
        <p><b>Post a notice for students:</b> Site content › Announcement bar › switch it on, write the message, save.</p>
        <p><b>Take a video down:</b> open it › Hide from the site. Nothing is deleted; Show brings it back.</p>
        <p><b>Change a chapter's description or marks:</b> Chapters › Edit.</p>
      </div>
      <div class="card prose"><h2>Good to know</h2>
        <p>Every save is a commit in GitHub, so nothing is ever lost: the History on GitHub has every earlier version.</p>
        <p>The admin page itself is public, but it can't change anything without a GitHub token with write access to the repository.</p>
        <p><b>Roles:</b> the owner can do everything; editors' saves become a pull request the owner approves; viewers can only look. The owner sets roles on Team &amp; roles.</p>
        <p>Videos larger than 95 MB can't be uploaded from a browser (GitHub's limit). Push those with git, in the same folder layout.</p>
        <p>Students' progress, notes and saved lessons live in their own browsers, so they aren't visible here.</p>
      </div>
    </div>`);
}

// ------------------------------------------------------------------ router
async function publishNow(btn: HTMLElement) {
  if (!can('owner')) return toast('Only the owner can publish the site.', 'err');
  if (demo || !gh) return toast('Demo mode: connect GitHub to publish.', 'info');
  if (!(await confirmBox('Publish the site now?', 'GitHub rebuilds the website from main. It usually takes 3–5 minutes.', 'Publish'))) return;
  await busy(btn, 'Starting…', async () => { await gh!.dispatch('site.yml', 'main'); toast('Publishing has started. It takes a few minutes.', 'ok', { href: ghUrl('/actions/workflows/site.yml'), text: 'Watch it' }); });
}

async function route() {
  const h = location.hash.slice(1) || 'dashboard';
  if (!gh && !demo && h !== 'signin') {
    if (conn) {
      app.className = ""; app.innerHTML = '<div class="signin"><div class="card si"><p><span class="spin"></span> Connecting to GitHub…</p></div></div>';
      try { await connect(conn); } catch (e) { toast(e instanceof Error ? e.message : String(e), 'err'); conn = null; return viewSignIn(); }
    } else return viewSignIn();
  }
  if (h === 'signin') return viewSignIn();
  app.onclick = null;
  scrollTo(0, 0);
  if (h === 'dashboard') await viewDashboard();
  else if (h === 'chapters') viewChapters();
  else if (h.startsWith('chapter-')) viewChapter(+h.slice(8));
  else if (h === 'videos') viewVideos();
  else if (h.startsWith('video-')) await viewVideo(h.slice(6));
  else if (h === 'new-video') can('editor') ? viewNewVideo() : await viewDashboard();
  else if (h === 'team') can('owner') ? await viewTeam() : await viewDashboard();
  else if (h === 'questions') viewQuestions();
  else if (h === 'site') viewSite();
  else if (h === 'publish') await viewPublish();
  else if (h === 'settings') viewSettings();
  else if (h === 'help') viewHelp();
  else await viewDashboard();
  document.title = `${$('.top h1')?.textContent || 'Admin'} · ACE Admin`;
}

document.addEventListener('click', (e) => {
  const a = (e.target as HTMLElement).closest<HTMLElement>('[data-act]');
  if (!a) return;
  if (a.dataset.act === 'demo') { demo = true; location.hash = '#dashboard'; route(); }
  if (a.dataset.act === 'publish') publishNow(a);
});
addEventListener('hashchange', route);
// Inside an embedded preview the GitHub API can't be reached: open straight into demo mode.
if (window.top !== window && !conn) demo = true;
route();
