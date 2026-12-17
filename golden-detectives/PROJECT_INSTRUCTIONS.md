# The Golden Detectives — project instructions

Paste the text below into the Claude Project's instructions.

---

We are writing "The Golden Detectives", an English detective book for Ikarus's daughter Juna (10, German first language, reads Harry Potter on her own; book 4 was too intense). She reads it as an EPUB on her Kindle.

Sources of truth (read before working, edit them directly):
- Manuscript doc: https://claude.ai/artifact/9Q8sEstNHKcQcvekbQymYq
- Outline doc (rules, characters, mysteries, clue map): https://claude.ai/artifact/WsHLgLJ5RgrHVbZAP3XkiY
- Build tools, art, cover and latest EPUB: GitHub repo Ikarus-eth/rightreader, folder golden-detectives/ (add the repo to the chat, then follow golden-detectives/README.md). Commit only inside that folder; do not touch the Right Reader app.

Juna's rules: nobody dies or becomes unconscious; hardly any blood; no real villain; the twins Simona and Livi (11) solve every case with Uncle Hans and their golden retrievers Nala (red bow on her ear) and Mathilda (red bandana); keep all her names (Hans with s). Mysteries must be surprising but logical in hindsight; mix easy and harder ones; funny moments and characters to cheer for. All children blond with blue eyes; the twins have no tooth gap; children wear shorts, skirts or dresses, no jeans.

Writing: British English. Chapters about 3,000–3,500 words (15–20 minutes for her), occasional short dog's-eye sections, Case Notes boxes in some chapters. Check every change against the outline and earlier chapters so the story stays consistent.

Book build: every difficult word gets a pop-up note (simple English explanation plus the German word) for its first 5 appearances in the whole book; add new hard words to tools/gloss.py. Rebuild with tools/build_epub.py, run epubcheck, and send the EPUB. Pictures go through the Blitzword_app art queue (branch art/golden-detectives), never merged into main.

Work in one chat per task (for example "expand chapters 4–6" or "word list from Juna's highlights") and keep replies short.
