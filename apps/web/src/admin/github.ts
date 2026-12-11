// A small GitHub REST client for the admin portal. Everything the portal saves becomes a commit in the repo;
// the Site workflow then rebuilds and publishes the website. The token stays in this browser.

export type Conn = { token: string; owner: string; repo: string; branch: string };
export type FileChange = { path: string; text?: string; base64?: string; delete?: boolean };

const API = 'https://api.github.com';

export class GitHubError extends Error {
  constructor(public status: number, message: string) { super(message); }
}

const b64 = (s: string) => {
  const bytes = new TextEncoder().encode(s);
  let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
};
const unb64 = (s: string) => new TextDecoder().decode(Uint8Array.from(atob(s.replace(/\n/g, '')), (c) => c.charCodeAt(0)));

export function fileToBase64(file: File, onProgress?: (p: number) => void): Promise<string> {
  return new Promise((resolve, reject) => {
    const r = new FileReader();
    r.onprogress = (e) => e.lengthComputable && onProgress?.(e.loaded / e.total);
    r.onerror = () => reject(r.error);
    r.onload = () => resolve(String(r.result).split(',')[1] || '');
    r.readAsDataURL(file);
  });
}

export class GitHub {
  constructor(public c: Conn) {}

  get repoPath() { return `/repos/${this.c.owner}/${this.c.repo}`; }

  async req<T = any>(path: string, init: RequestInit = {}): Promise<T> {
    const res = await fetch(path.startsWith('http') ? path : API + path, {
      ...init,
      headers: { Accept: 'application/vnd.github+json', Authorization: `Bearer ${this.c.token}`, 'X-GitHub-Api-Version': '2022-11-28', ...(init.body ? { 'Content-Type': 'application/json' } : {}), ...init.headers },
    });
    if (res.status === 204) return undefined as T;
    const body = await res.json().catch(() => ({}));
    if (!res.ok) {
      const msg = res.status === 401 ? 'GitHub did not accept the token. Check that it is correct and has not expired.'
        : res.status === 403 ? `GitHub refused this (${body.message || 'no permission'}). The token may need more permissions.`
        : res.status === 404 ? 'Not found. Check the repository name, or that the token can see this repository.'
        : res.status === 409 || res.status === 422 ? `GitHub could not apply the change: ${body.message || res.status}. Reload and try again.`
        : body.message || `GitHub error ${res.status}`;
      throw new GitHubError(res.status, msg);
    }
    return body as T;
  }

  user() { return this.req<{ login: string; avatar_url: string; name: string }>('/user'); }
  repoInfo() { return this.req<{ full_name: string; default_branch: string; owner: { login: string }; permissions?: { admin?: boolean; maintain?: boolean; push?: boolean; pull?: boolean } }>(this.repoPath); }

  async read(path: string, ref = this.c.branch): Promise<{ text: string; sha: string } | null> {
    try {
      const f = await this.req<{ content: string; sha: string; encoding: string; download_url: string; size: number }>(`${this.repoPath}/contents/${encodeURI(path)}?ref=${encodeURIComponent(ref)}`);
      if (f.encoding === 'base64' && f.content) return { text: unb64(f.content), sha: f.sha };
      // Files over 1 MB come without content: fetch the raw blob.
      const blob = await this.req<{ content: string }>(`${this.repoPath}/git/blobs/${f.sha}`);
      return { text: unb64(blob.content), sha: f.sha };
    } catch (e) {
      if (e instanceof GitHubError && e.status === 404) return null;
      throw e;
    }
  }

  async readJSON<T>(path: string): Promise<T | null> {
    const f = await this.read(path);
    return f ? (JSON.parse(f.text) as T) : null;
  }

  // Every file in the branch (paths only).
  async tree(): Promise<{ path: string; type: string; size?: number }[]> {
    const t = await this.req<{ tree: { path: string; type: string; size?: number }[] }>(`${this.repoPath}/git/trees/${encodeURIComponent(this.c.branch)}?recursive=1`);
    return t.tree;
  }

  // Commit several files at once (one commit, all or nothing). Binary files go as base64.
  async commit(files: FileChange[], message: string, branch = this.c.branch): Promise<{ sha: string; url: string }> {
    const ref = await this.req<{ object: { sha: string } }>(`${this.repoPath}/git/ref/heads/${encodeURIComponent(branch)}`);
    const head = await this.req<{ tree: { sha: string } }>(`${this.repoPath}/git/commits/${ref.object.sha}`);
    const tree = [];
    for (const f of files) {
      if (f.delete) { tree.push({ path: f.path, mode: '100644', type: 'blob', sha: null }); continue; }
      const blob = await this.req<{ sha: string }>(`${this.repoPath}/git/blobs`, { method: 'POST', body: JSON.stringify({ content: f.base64 ?? b64(f.text ?? ''), encoding: 'base64' }) });
      tree.push({ path: f.path, mode: '100644', type: 'blob', sha: blob.sha });
    }
    const newTree = await this.req<{ sha: string }>(`${this.repoPath}/git/trees`, { method: 'POST', body: JSON.stringify({ base_tree: head.tree.sha, tree }) });
    const commit = await this.req<{ sha: string; html_url: string }>(`${this.repoPath}/git/commits`, { method: 'POST', body: JSON.stringify({ message, tree: newTree.sha, parents: [ref.object.sha] }) });
    await this.req(`${this.repoPath}/git/refs/heads/${encodeURIComponent(branch)}`, { method: 'PATCH', body: JSON.stringify({ sha: commit.sha }) });
    return { sha: commit.sha, url: commit.html_url };
  }

  async ensureBranch(name: string, from = this.c.branch) {
    try { await this.req(`${this.repoPath}/git/ref/heads/${encodeURIComponent(name)}`); return; } catch (e) { if (!(e instanceof GitHubError && e.status === 404)) throw e; }
    const base = await this.req<{ object: { sha: string } }>(`${this.repoPath}/git/ref/heads/${encodeURIComponent(from)}`);
    await this.req(`${this.repoPath}/git/refs`, { method: 'POST', body: JSON.stringify({ ref: `refs/heads/${name}`, sha: base.object.sha }) });
  }

  // A review branch is reused while its pull request is open. Once that PR is merged or closed, the branch
  // starts again from main, so new edits don't carry old (already merged or rejected) commits.
  async freshReviewBranch(name: string, from = 'main') {
    await this.ensureBranch(name, from);
    const open = await this.openPRsFrom(name);
    if (open.length) return;
    const base = await this.req<{ object: { sha: string } }>(`${this.repoPath}/git/ref/heads/${encodeURIComponent(from)}`);
    await this.req(`${this.repoPath}/git/refs/heads/${encodeURIComponent(name)}`, { method: 'PATCH', body: JSON.stringify({ sha: base.object.sha, force: true }) });
  }

  openPRsFrom(branch: string) {
    return this.req<{ html_url: string; number: number }[]>(`${this.repoPath}/pulls?head=${encodeURIComponent(`${this.c.owner}:${branch}`)}&state=open`);
  }

  openPR(head: string, base: string, title: string, body: string) {
    return this.req<{ html_url: string; number: number }>(`${this.repoPath}/pulls`, { method: 'POST', body: JSON.stringify({ head, base, title, body }) });
  }

  commits(n = 8) { return this.req<{ sha: string; html_url: string; commit: { message: string; author: { name: string; date: string } } }[]>(`${this.repoPath}/commits?sha=${encodeURIComponent(this.c.branch)}&per_page=${n}`); }

  runs(workflow = 'site.yml', n = 8) {
    return this.req<{ workflow_runs: { id: number; status: string; conclusion: string | null; html_url: string; created_at: string; event: string; head_commit?: { message: string } }[] }>(`${this.repoPath}/actions/workflows/${workflow}/runs?per_page=${n}`);
  }

  dispatch(workflow = 'site.yml', ref = 'main') {
    return this.req(`${this.repoPath}/actions/workflows/${workflow}/dispatches`, { method: 'POST', body: JSON.stringify({ ref }) });
  }

  release(tag = 'media') {
    return this.req<{ html_url: string; assets: { name: string; size: number }[] }>(`${this.repoPath}/releases/tags/${tag}`).catch(() => null);
  }

  // ---- team management (owner only; the token needs "Administration: Read and write")
  collaborators() { return this.req<{ login: string; avatar_url: string; permissions?: { admin: boolean; push: boolean } }[]>(`${this.repoPath}/collaborators?per_page=100`); }
  invitations() { return this.req<{ id: number; invitee: { login: string } | null }[]>(`${this.repoPath}/invitations?per_page=100`); }
  invite(login: string) { return this.req(`${this.repoPath}/collaborators/${encodeURIComponent(login)}`, { method: 'PUT', body: JSON.stringify({ permission: 'push' }) }); }
  uninvite(id: number) { return this.req(`${this.repoPath}/invitations/${id}`, { method: 'DELETE' }); }
  removeCollaborator(login: string) { return this.req(`${this.repoPath}/collaborators/${encodeURIComponent(login)}`, { method: 'DELETE' }); }
  rulesets() { return this.req<{ id: number; name: string; enforcement: string; target: string }[]>(`${this.repoPath}/rulesets?per_page=100`); }
  createRuleset(body: unknown) { return this.req<{ id: number }>(`${this.repoPath}/rulesets`, { method: 'POST', body: JSON.stringify(body) }); }
  updateRuleset(id: number, body: unknown) { return this.req<{ id: number }>(`${this.repoPath}/rulesets/${id}`, { method: 'PUT', body: JSON.stringify(body) }); }

  pages() { return this.req<{ html_url: string; status: string; build_type: string }>(`${this.repoPath}/pages`).catch(() => null); }
}
