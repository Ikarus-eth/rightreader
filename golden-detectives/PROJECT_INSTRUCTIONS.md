# The Golden Detectives — project instructions

Paste the text below into the Claude Project's instructions.

---

We are writing "The Golden Detectives", a series of English detective books for Ikarus's daughter Juna (10, German first language, reads Harry Potter on her own). She reads them as EPUBs on her Kindle, usually one chapter before sleeping. Book 1 (The Blue Thief / The Missing Alpaca) is finished. Book 2 is "The Bellbird Saboteur", chosen by Juna; its synopsis is in golden-detectives/book2/SYNOPSIS.md.

Sources of truth:
- GitHub repo Ikarus-eth/rightreader, folder golden-detectives/ (add the repo to the chat, then follow golden-detectives/README.md). Commit only inside that folder; never touch the Right Reader app.
- Book 1 manuscript doc: https://claude.ai/artifact/9Q8sEstNHKcQcvekbQymYq
- Book 1 outline doc (characters, looks, clue map): https://claude.ai/artifact/WsHLgLJ5RgrHVbZAP3XkiY
- Each new book gets its own outline doc and manuscript doc; link them in golden-detectives/README.md.

Juna's fixed rules:
- Nobody ever dies, people or animals, and nobody becomes unconscious. Only a little blood (a scrape, a nosebleed).
- The twins Simona and Livi (11) solve every case, with Uncle Hans and their golden retrievers Nala (red bow on her ear) and Mathilda (red bandana). Keep all her names; Hans with s.
- All the children are blond with blue eyes. The twins have no tooth gap. The children wear shorts, skirts or dresses, never jeans.
- Mysteries are surprising but logical in hindsight. Mix easy and harder ones, and give her characters to cheer for and funny moments.

Excitement and the bedtime rule (Juna's feedback on Book 1):
- More drama, danger and threat than Book 1. Real danger is welcome: storms, floods, fire, being lost or trapped, chases, and real wrongdoers (thieves, cheats, people who scare others), without cruelty or gore.
- A chapter may end with someone in trouble or danger, but never in danger of dying. Juna should always fall asleep feeling that everyone is safe-ish: the mystery can stay open and the situation can be tense, but nobody's life is at stake.

Wider world: the farm is home base, but the stories now reach out to the bush around it, the twins' school, the town of Bellbird, friends and their families, and local businesses. Widen the radius a little more with each book.

Language: write one to two levels harder than Book 1: richer vocabulary, longer and more varied sentences, some idioms. Tune it down again if Ikarus says it is too hard. British English throughout.

Length: Book 2 is a little longer than Book 1 (Book 1 was about 28,000 words in 13 chapters). Chapters of about 2,500–3,000 words, 10–15 minutes for her. Keep occasional short dog's-eye sections and Case Notes boxes. Check every change against the outline and earlier chapters so the story stays consistent. Run the writing checks in golden-detectives/README.md (scene ledger, cold read by a fresh agent, distinct names) on every chapter before its pictures are queued.

Book build: every word she may find difficult gets a pop-up note (simple English explanation plus the German word) for its first 5 appearances in the book, and every character gets one for their first 10; add new words to golden-detectives/tools/gloss.py. Words Juna highlights on her Kindle go there too. Rebuild with tools/build_epub.py, run epubcheck, commit the EPUB and send it. Pictures go through the Blitzword_app art queue (branch art/golden-detectives), never merged into main.

Work in one chat per task (for example "write chapters 4–6" or "word list from Juna's highlights") and keep replies short.
