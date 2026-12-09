import { chapters, videoUrl } from './catalog';

// Every past board question solved in a video, merged across videos (one entry per year, question and chapter).
export type BoardItem = {
  key: string; year: number; paper: string; q: string; marks: number; question: string; answer: string;
  ch: number; chShort: string; vids: { url: string; title: string; n: number }[];
};

const map = new Map<string, BoardItem>();
for (const c of chapters) for (const v of c.videos) for (const b of (v as any).board as any[]) {
  const key = `${b.year}-${b.q}-${c.n}`;
  const it = map.get(key) ?? { key, year: b.year, paper: b.paper, q: b.q, marks: b.marks, question: b.question, answer: b.answer, ch: c.n, chShort: c.short, vids: [] };
  if (!it.question && b.question) it.question = b.question;
  if (!it.answer && b.answer) it.answer = b.answer;
  if (!it.vids.some((x) => x.url === videoUrl(c, v))) it.vids.push({ url: videoUrl(c, v), title: v.title, n: v.n });
  map.set(key, it);
}

export const boardItems = [...map.values()].sort((a, b) => b.year - a.year || parseFloat(a.q) - parseFloat(b.q));
// The flashcard deck: questions whose wording and answer are both known.
export const deck = boardItems.filter((i) => i.question && i.answer);
