# The Golden Detectives

This folder lives in the Right Reader repository but is separate from the reader app; nothing here changes the app.

Custom English detective books for Juna, read as EPUBs on her Kindle.

- Book 1, The Golden Detectives: Part One, The Blue Thief (chapters 1–2); Part Two, The Missing Alpaca (chapters 3–13).
- Book 2, The Bellbird Saboteur: Part One, The Champion's Sash (chapters 1–2); Part Two, The Bellbird Saboteur (chapters 3–14).

## Where things live

| What | Where |
|---|---|
| Manuscript (source of truth) | Claude doc https://claude.ai/artifact/9Q8sEstNHKcQcvekbQymYq |
| Outline, rules, clue map | Claude doc https://claude.ai/artifact/WsHLgLJ5RgrHVbZAP3XkiY |
| Snapshot of both docs | `manuscript/` (may be older than the docs) |
| Pictures (20 scenes, 16 Who's Who faces, references) | `art/` — copied from Blitzword_app branch `art/golden-detectives` |
| Cover Juna chose | `cover/cover-full-book.png` |
| Build tools | `tools/` |
| Latest EPUB | `The-Golden-Detectives.epub` — download: https://ikarus-eth.github.io/rightreader/golden-detectives/The-Golden-Detectives.epub |
| Project instructions for Claude | `PROJECT_INSTRUCTIONS.md` |
| Book 2 synopsis (The Bellbird Saboteur) | `book2/SYNOPSIS.md` |
| Book 2 manuscript (source of truth) | Claude doc https://claude.ai/artifact/Y1uayfZwGCxBHFn9UAjYPm |
| Book 2 outline, clue map, revision notes | Claude doc https://claude.ai/artifact/SYQNLBine1qLeZEdxio54h |
| Snapshot of both Book 2 docs | `book2/manuscript.md`, `book2/outline.md` (may be older than the docs) |
| Book 2 pictures (24 scenes `b2-*`, reference sheets `b2-ref-*`, new Who's Who faces) | `art/` — from Blitzword_app branch `art/golden-detectives` |
| Book 2 cover Juna chose (walking up the wet main street) | `cover/book2-cover.png` |
| Latest Book 2 EPUB | `The-Golden-Detectives-Book-2.epub` — download: https://ikarus-eth.github.io/rightreader/golden-detectives/The-Golden-Detectives-Book-2.epub |

## Build the EPUB

Needs Python 3 with Pillow, and pandoc. Check with `epubcheck` (`pip install epubcheck`).

Run everything from this `golden-detectives` folder.

1. Export the manuscript doc as Markdown and save it as `manuscript/manuscript.md` (or pass its path).
2. `python3 tools/build_epub.py [manuscript.md]`
3. `epubcheck "build/The Golden Detectives.epub"` — no output means it passed.
4. Copy the result to `The-Golden-Detectives.epub` in this folder and push it. Send it to Juna's Kindle by email to her send-to-Kindle address and delete the older copy on the Kindle.

Book 2: export the Book 2 manuscript doc as Markdown to `book2/manuscript.md`, then `python3 tools/build_epub.py --book 2`, `epubcheck "build/The Golden Detectives 2.epub"`, and copy it to `The-Golden-Detectives-Book-2.epub`. `tools/book2.py` turns the plain export into the same layout (Who's Who with faces, Case Notes boxes) and holds the Book 2 `PICS`.

The Book 1 manuscript is expected in the doc's Markdown export format: `## Part ...` headings, `### Chapter N: Title` headings, `---` scene breaks, `> **CASE NOTES**` blockquotes, and `*THE END*`.

## Writing checks (from Book 3 on)

Juna caught two mistakes in Book 2 that the author missed on rereading: an object with no sensible owner (the rolls in the chapter 2 bread van) and two characters swapped (Simona and Siana pulling Houdini). Run these checks on every chapter after it is written or revised, and again before its pictures are queued.

1. Scene ledger. For each scene, write down who is there, where each person is, what each one holds, who owns every object that matters, and the state of things (doors open or shut, lights, wet or dry, time of day). Check every action and line of dialogue against the ledger and against the character's traits in the outline. Keep the ledgers in the book's outline doc, and write the picture prompts from them.
2. Cold read. A fresh Claude agent that has not seen the drafting reads the chapter with only the character list and summaries of the earlier chapters, never the solution, so it reads the way Juna does. It lists every point where a reader would ask "why?" or "who?", every action given to a person who is not there or would not do it, and every object that appears without explanation. Fix each point, or note in the outline doc why it stands.
3. Names. New characters get names that look different at a glance from the twins and the recurring family (different first letter and length). Where look-alike names already exist (Simona and Siana), do not give them similar actions in the same sentence, and add a tag such as "Siana, their big sister" when both are in a scene.

## Tools

- `tools/build_epub.py` — turns the manuscript into the EPUB: chapter and part pages, pictures (list `PICS`: picture id, the text that ends the paragraph it follows, alt text), Who's Who faces, Case Notes boxes, cover, metadata (en-GB).
- `tools/popups.py` — pop-up word notes. Each listed word links to a note for its first 5 appearances in the whole book; characters (Book 2 `storywords.CHARS2`) get 10, as Juna asked. One note per word per chapter, a "Words in this chapter" list at the end of each chapter, and a Word List with German at the back.
- `tools/gloss.py` — the difficult-word list: key, regex for its forms, headword, explanation in the story's context, German word. Add new words here. `GLOSS` is used by both books; `GLOSS2` holds the words and idioms that are new in Book 2 and is used only by the Book 2 build.
- `tools/book2.py` — Book 2 pictures (`PICS`), layout of the doc export, dedication, style and metadata.
- `tools/storywords.py` — the story's own names and places (Wattle Hill Farm, Houdini, Sergeant…) and the Who's Who page with round faces.

When you add a picture, add its line to `PICS` with an anchor sentence that is unique in the manuscript; the build prints `missing [...]` if an anchor is not found.

## New pictures

Pictures are made by Codex through the Blitzword_app art queue (`art-queue/golden-detectives.json` on branch `art/golden-detectives`; never merge that branch). Copy finished `.webp` files into `art/` here.

## Vocabulary from Juna's reading

Juna highlights words she does not know. Get them either from the Kindle app on a phone or Mac (open the book › Notebook › Share/Export by email; needs personal document syncing on) or over USB (`documents/My Clippings.txt`). Words she looked up are also in the Kindle's Vocabulary Builder (`system/vocabulary/vocab.db`). Use them to add pop-up notes in `tools/gloss.py` and to make learning lists.
