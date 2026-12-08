import data from '../../../../packages/catalog/dist/catalog.json';

export type Video = (typeof data.chapters)[number]['videos'][number];
export type Chapter = (typeof data.chapters)[number];

export const catalog = data;
export const chapters = data.chapters as Chapter[];
export const allVideos = chapters.flatMap((c) => c.videos.map((v) => ({ ...v, chapterPath: c.path, chapterTitle: c.title, chapterShort: c.short })));

// One hue per chapter, used for its motif, glow and accents.
const HUES = [168, 200, 258, 32, 150, 330, 190, 278, 14, 222, 300, 46, 182, 348];
export const hue = (n: number) => HUES[(n - 1) % HUES.length];

export const pad = (n: number) => String(n).padStart(2, '0');
export const clock = (s?: number | null) => (s ? `${Math.floor(s / 60)}:${pad(Math.round(s % 60))}` : '');
export const mins = (s?: number | null) => (s ? `${Math.round(s / 60)} min` : '');

export const chapterUrl = (c: { path: string }) => `/maths/${c.path}/`;
export const videoUrl = (c: { path: string }, v: { slug: string }) => `/maths/${c.path}/${v.slug}/`;

export const latest = [...allVideos].sort((a, b) => b.chapter * 100 + b.n - (a.chapter * 100 + a.n));
