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

## Run the site locally

```
pnpm install
pnpm dev        # builds the catalog, then starts Astro on http://localhost:4321
pnpm build      # static site in apps/web/dist
```

Videos: the site streams the 720p copies from the `media` GitHub Release (no size or bandwidth limits, nothing heavy in the Pages build) and offers the 1080p original from the repo as "HD".
