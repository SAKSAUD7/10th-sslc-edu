// Makes the web media for every video in the catalog (needs ffmpeg):
//   posters  -> <posters dir>/<id>.webp        (always, small; shipped with the site)
//   720p     -> <encode dir>/<id>_720p.mp4     (only with --encode; uploaded to the "media" release)
//
// Usage: node src/media.mjs --posters <dir> [--encode <dir>] [--have <file listing assets already uploaded>]
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const pkg = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const repoRoot = path.resolve(pkg, '../..');
const args = Object.fromEntries(process.argv.slice(2).join(' ').split(/\s*--/).filter(Boolean).map((a) => a.split(/\s+/)));
const posters = path.resolve(args.posters?.[0] || path.join(repoRoot, 'apps/web/public/posters'));
const encodeDir = args.encode?.[0] && path.resolve(args.encode[0]);
const have = new Set(args.have ? fs.readFileSync(args.have[0], 'utf8').split(/\s+/).filter(Boolean) : []);
const catalog = JSON.parse(fs.readFileSync(path.join(pkg, 'dist/catalog.json'), 'utf8'));

const ff = (a) => execFileSync('ffmpeg', ['-v', 'error', '-y', ...a], { stdio: 'inherit' });
fs.mkdirSync(posters, { recursive: true });
if (encodeDir) fs.mkdirSync(encodeDir, { recursive: true });

for (const ch of catalog.chapters) for (const v of ch.videos) {
  const src = path.join(repoRoot, v.folder, v.sourceFile);
  if (!fs.existsSync(src)) { console.warn(`skip ${v.id}: ${src} not found`); continue; }
  const poster = path.join(posters, `${v.id}.webp`);
  if (!fs.existsSync(poster)) ff(['-ss', '6', '-i', src, '-frames:v', '1', '-vf', 'scale=960:-2', '-q:v', '80', poster]);
  const name = `${v.id}_720p.mp4`;
  if (encodeDir && !have.has(name)) {
    console.log(`encode ${name}`);
    ff(['-i', src, '-vf', 'scale=1280:-2', '-c:v', 'libx264', '-preset', 'medium', '-crf', '28', '-tune', 'animation',
      '-c:a', 'aac', '-b:a', '96k', '-ac', '1', '-movflags', '+faststart', path.join(encodeDir, name)]);
  }
}
console.log('media done');
