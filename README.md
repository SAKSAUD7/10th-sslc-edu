# ACE · Karnataka SSLC 10th

Free animated video lessons for Karnataka SSLC Class 10 (2027 exam), the research behind them, and the website that shows them.

## Layout (pnpm monorepo)

| Path | What it is |
|---|---|
| `apps/web/` | The website (Astro, static). Home → Maths → chapter → video pages, liquid-glass UI. |
| `packages/catalog/` | Scans `videos/` and writes `dist/catalog.json` for the site. `data/chapters.json` holds the 14 chapters, blueprint marks and past-paper marks. |
| `videos/` | One folder per video: `videos/chNN-<slug>/ChNN_NN_<Topic>/` with the mp4, notes or source sheet, and `source/`. |
| `tools/ace/` | The Manim + Kokoro render toolkit used to make the videos. |
| `tools/*.py` | Scripts that rebuild the research database. |
| `KARNATAKA_SSLC_MATHEMATICS_2027/` | Maths 81-E research database: 2026–27 textbooks, blueprint, board papers 2015–2026, question database. Start with `10_FINAL_RESEARCH/Complete_Mathematics_Research_Report.md`. |

## How a new video gets on the website

Nothing to register. Push the video folder to `main` in the usual place:

```
videos/chNN-<slug>/ChNN_NN_<Topic>/
  ChNN_NN_<Topic>.mp4  (or ..._1080p.mp4)
  ChNN_NN_notes.md     (or ChNN_NN_source_sheet.md)  first line "# ... · <Title>"
  ChNN_NN_narration.json (optional, gives a transcript)
  source/
```

The **Site** workflow then rebuilds the catalog, makes a 720p web copy and uploads it to the `media` release, makes the poster, and deploys GitHub Pages. In the notes, a `## Practice ...` or `## ... answers` section becomes the "Practice & answers" tab. A row in the chapter `README.md` table such as `| 05 | Word Problems | planned |` shows as an upcoming video until its folder lands.

Transcripts come from `narration.json` when there is one. Videos whose narration is written inside the Manim source (Ch5, Ch10–14 style, `with self.say(...)`) get theirs from `packages/catalog/data/transcripts.json`. After adding such videos, refresh it with `python3 packages/catalog/transcripts/build_all.py videos` (needs numpy; it runs each scene against a stand-in manim, so nothing renders) and commit the file.

## What students can do on the site

- Watch every lesson, with resume, speed, HD, up-next, keyboard shortcuts and a transcript.
- **Practice** (`/maths/practice/`): flashcards from the past board questions that have a known answer. Pick chapters and marks; cards marked "revise again" come back first.
- **Past papers** (`/maths/board-questions/`): every board question solved in a video, filtered by year, marks, chapter or wording.
- **My study** (`/me/`): lessons watched, day streak, progress per chapter, saved lessons, time-stamped notes written under any video, and questions to revise. All of it stays in the student's browser (localStorage); nothing is sent anywhere.
- Install it as an app (manifest + `sw.js`): pages already opened, styles and posters work offline. Videos still need a connection.

## Address

The site is served at **https://360devrise.online/** (GitHub Pages custom domain; `apps/web/public/CNAME`). DNS at Hostinger: four `A` records for `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153, and `www` `CNAME` → `saksaud7.github.io`. All links are relative, so the same build also works under `saksaud7.github.io/10th-sslc-edu/`.

## Admin portal (`/admin/`)

An admin area at `https://360devrise.online/admin/` for managing the site without touching code. It has no server: it talks to GitHub straight from the browser, and every save is one commit. The Site workflow then republishes the website in about 3–5 minutes.

**Sign in, once per device.** Create a fine-grained personal access token at GitHub → Settings → Developer settings → Fine-grained tokens: repository access *Only select repositories* → `10th-sslc-edu`, permissions **Contents**, **Actions** and **Pull requests** set to *Read and write*. Paste it on the admin's sign-in page. It is kept in that browser only. Without a token, "Look around in demo mode" shows everything but saves nothing.

| Screen | What you can do |
|---|---|
| Dashboard | Counts, things that need attention (missing notes, no board questions), last publishes, recent changes, quick actions. |
| Chapters | Edit each chapter's name, card text, textbook part and pages, card picture, blueprint (total marks worked out) and marks per year (`packages/catalog/data/chapters.json`). |
| Videos | Search and filter all videos. Per video: edit the title and notes in Markdown with a live preview, see and add board questions, edit the transcript, hide or show it on the site, replace the MP4 (up to 95 MB). |
| Add a video | Pick chapter and number, give a title, upload the MP4 and notes: creates `videos/chNN-…/ChNN_NN_<Title>/` in one commit. |
| Board questions | All past-paper questions in one table, filtered by year, chapter or wording; add one to any video. They feed Past papers and the Practice flashcards. |
| Site content | The announcement pop-up, the home page headline and the footer note (`packages/catalog/data/site.json`), with live previews. |
| Publishing | How publishing works, the last runs, Pages and media status, and "Publish now". |
| Settings | Save straight to `main` (live in minutes), or send changes to a `cms-edits` branch and pull request for review first. |

## Run the site locally

```
pnpm install
pnpm dev        # builds the catalog, then starts Astro on http://localhost:4321
pnpm build      # static site in apps/web/dist
```

Videos: the site streams the 720p copies from the `media` GitHub Release (no size or bandwidth limits, nothing heavy in the Pages build) and offers the 1080p original from the repo as "HD".
