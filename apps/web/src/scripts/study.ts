// One student's study data, kept in this browser only (localStorage). Every read tolerates missing or broken data.
export type Watch = Record<string, { t: number; d?: number; done?: boolean; at?: number }>;
export type Card = { s: 'got' | 'again'; n: number; at: number };
export type Note = { text: string; at: number };

const get = <T>(k: string, fallback: T): T => {
  try { const v = JSON.parse(localStorage.getItem(k) || 'null'); return v && typeof v === 'object' ? v : fallback; } catch { return fallback; }
};
const put = (k: string, v: unknown) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };

export const study = {
  watch: () => get<Watch>('ace:watch', {}),
  saved: () => get<Record<string, number>>('ace:saved', {}),
  toggleSaved(id: string) {
    const s = study.saved();
    if (s[id]) delete s[id]; else s[id] = Date.now();
    put('ace:saved', s);
    return !!s[id];
  },
  notes: () => get<Record<string, Note>>('ace:notes', {}),
  setNote(id: string, text: string) {
    const n = study.notes();
    if (text.trim()) n[id] = { text, at: Date.now() }; else delete n[id];
    put('ace:notes', n);
  },
  cards: () => get<Record<string, Card>>('ace:cards', {}),
  rate(key: string, s: Card['s']) {
    const c = study.cards();
    c[key] = { s, n: (c[key]?.n || 0) + 1, at: Date.now() };
    put('ace:cards', c);
  },
  // Days in a row (ending today or yesterday) with any lesson watched or card practised.
  streak() {
    const days = new Set<string>();
    const day = (t?: number) => t && days.add(new Date(t).toDateString());
    Object.values(study.watch()).forEach((w) => day(w.at));
    Object.values(study.cards()).forEach((c) => day(c.at));
    let n = 0; const d = new Date();
    if (!days.has(d.toDateString())) d.setDate(d.getDate() - 1);
    while (days.has(d.toDateString())) { n++; d.setDate(d.getDate() - 1); }
    return n;
  },
  clear() { ['ace:watch', 'ace:saved', 'ace:notes', 'ace:cards'].forEach((k) => { try { localStorage.removeItem(k); } catch {} }); },
};
