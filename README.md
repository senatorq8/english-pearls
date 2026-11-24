# English Pearls of Kuwait – Interactive Books

Interactive versions of the Kuwait MOE English course books **English Pearls of Kuwait**
for **Grade 6 (6A)** and **Grade 7 (7A)**: 4 units and 28 lessons per book, with word cards,
read-aloud, reading, grammar, listening, speaking and writing practice, games, points and badges,
and a teacher mode with answers and lesson notes.

**Prepared by: Abdullah Alenezi**

الكتب التفاعلية لسلسلة «English Pearls of Kuwait» للصف السادس (6A) والصف السابع (7A).
إعداد: أ. عبدالله العنزي

---

## Open the site

After GitHub Pages is switched on (see below) the books are at:

- Library: `https://senatorq8.github.io/english-pearls/`
- Grade 6A: `https://senatorq8.github.io/english-pearls/g6/`
- Grade 7A: `https://senatorq8.github.io/english-pearls/g7/`

### Switch on GitHub Pages (one time)

1. Open the repository on GitHub → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to *Deploy from a branch*.
3. Choose branch **main** and folder **/docs**, then **Save**.
4. Wait 1–2 minutes and open the link above.

تفعيل الموقع (مرة واحدة): Settings ← Pages ← Source: Deploy from a branch ← Branch: main ← Folder: /docs ← Save.

## What works

- Works on iPad, iPhone, Android, Chromebook and computers (Safari 11+ / Chrome 61+).
- Install as an app (Add to Home Screen); works offline after the first visit.
- Voice recording with the microphone (after the browser asks for permission).
- Progress, points and badges are saved on each device (no accounts).
- Read-aloud uses the device's own English voice (a generated voice, not the book recording).
- The book's own listening recordings play inside the listening lessons.
- Every grammar lesson has two Extra Practice screens: a **Grammar Lab** (buttons and a slider
  change a pop-up sentence live) and **Predict, Then Reveal** (a common mistake: predict, then lift a paper flap).
- Up to 3 stars per unit (a "star passport"); mistakes never take stars or points away.
- Arrow keys or a sideways swipe move between lesson steps. Dark mode (Settings or the Contents menu).
- Teacher mode: "Show on board" shows one activity alone, big, for the class screen.

Not included: automatic pronunciation scoring.

## Voice Studio (the teacher's own voice)

`https://senatorq8.github.io/english-pearls/studio/` (not linked from the library) lists every text the books read aloud
(11,006 texts). Record each one with the microphone, then press **Save takes to a file** to download a .zip.
Run `python3 tools/voice-own.py voice-takes-….zip` and `npm run build`: the books use your voice wherever you recorded
a text, and Lily's voice for the rest, so you can record a little at a time.

## Repository layout

```
engine/            the app (app.js, styles.css, page templates, library page, service worker template)
books/g6/, g7/     each book: book.js (table of contents), theme.css, data/u1–u4.js (lessons), glossary,
                   data/labs.js (Grammar Lab + Predict for each grammar lesson; list every sentence with
                   `node tools/lab-dump.js g7`)
docs/              the built website that GitHub Pages serves (+ book page scans and pictures in docs/<book>/img)
tools/             build.py, validate.js, SCHEMA.md (lesson data format)
```

## Edit a lesson and rebuild

```bash
npm install            # once (esbuild + es-check)
npm run validate       # checks every lesson file
npm run build          # writes docs/g6/index.html, docs/g7/index.html, docs/sw.js
git add -A && git commit -m "Update lessons" && git push
```

The build makes the code compatible with older iPads and phones and refuses to finish if it is not.

## Copyright

The book texts and page images are © Ministry of Education – State of Kuwait. This site is an
interactive classroom version. The pages are marked `noindex` so search engines do not list them.

## Augmented reality (tooling kept, no book uses it now)

The AR pilot ran on the old Grade 8 book (Unit 10) and was removed with that book (see commit 08db4a4).
The tools remain: `ar/scan.html` (MindAR page scanning), `ar/words.html` (3D words with model-viewer),
`tools/ar/models.js` (original low-poly models), `tools/ar/render.js` and `tools/ar/make.js`.
To use it again: add a set to `tools/ar/sets.config.js`, add `BOOK.ar = { uN: { set, pages } }` to the book's `book.js`,
then `npm install && npm run ar`.
