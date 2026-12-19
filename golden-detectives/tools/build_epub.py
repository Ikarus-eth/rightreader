import re, os, sys, subprocess
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
ART = ROOT/'art'
B = ROOT/'build'; IMG = B/'images'; IMG.mkdir(parents=True, exist_ok=True)
# usage: python3 tools/build_epub.py [--book 2] [path/to/manuscript.md]
#   Book 1 (default): manuscript/manuscript.md -> build/The Golden Detectives.epub
#   Book 2:           book2/manuscript.md      -> build/The Golden Detectives 2.epub
args = sys.argv[1:]
BOOK = 1
if '--book' in args:
    _i = args.index('--book'); BOOK = int(args[_i + 1]); del args[_i:_i + 2]
import sys as _s; _s.path.insert(0, str(Path(__file__).resolve().parent))
import book2
DEFAULT_MS = ROOT/'manuscript'/'manuscript.md' if BOOK == 1 else ROOT/'book2'/'manuscript.md'
md = Path(args[0] if args else DEFAULT_MS).read_text()
_c = Image.open(ROOT/'cover'/('cover-full-book.png' if BOOK == 1 else 'book2-cover.png')).convert('RGB')
_c.resize((int(_c.width*1600/_c.height), 1600), Image.LANCZOS).save(IMG/'cover.jpg', 'JPEG', quality=90)

# picture id -> (anchor text that ends the paragraph after which it goes, alt text)
PICS = [
 ('gd-01-breakfast', 'stood a goat.', 'Houdini the goat stands on the breakfast table eating Papa\'s toast while the family stares.'),
 ('gd-02-sock-stash', 'And a wooden spoon.”', 'Under the veranda, the twins find Mathilda\'s secret pile of socks while Jakob peers in with his magnifying glass.'),
 ('gd-03-hands-up', 'like a crown made of feathers.', 'Uncle Hans arrives in his rusty green ute while Sergeant the cockatoo screams and Paul puts his hands up.'),
 ('gd-04-woodpile', 'towards the trees along the creek.', 'Hiding behind the woodpile, the detectives watch a shiny blue-black bird take the blue bottle cap.'),
 ('gd-05-bower', 'feathers until it looked twice as big. It bobbed its head and jumped from side to side and buzzed and whirred.', 'The bowerbird dances in front of his bower full of blue treasures while the twins and Jakob watch.'),
 ('gd-06-hut', 'the hut almost disappeared into the bush.', 'Across the creek, Jakob points at the old stockman\'s hut hidden in the vines.'),
 ('gd-07-spit', 'noise like a surprised duck.', 'Marshmallow spits on Mr Pemberton\'s shiny shoes while Chloe holds Snowflake and the twins laugh on the fence.'),
 ('gd-08-empty-paddock', 'Houdini watched them over his fence', 'At sunrise the twins study the closed gate with a magnifying glass while Mathilda sniffs the ground and Houdini watches.'),
 ('gd-09-case-board', 'pinned the drawings to the door', 'The case board in the hay shed: a cabbage, a pair of shiny shoes and a bicycle.'),
 ('gd-10-ute-stakeout', 'pink sock hanging out of her mouth.', 'The stakeout in Lena\'s ute: Simona with binoculars, Livi with the snacks and the dogs fast asleep.'),
 ('gd-11-halter', 'suffered enough?', 'Mathilda carries the red halter out of Mr Bramble\'s cabbages while Mr Bramble shouts.'),
 ('gd-12-storm', 'Nine. Good.', 'Storm night by the oil lamp: cards on the table while Mama counts her nine children with the torch.'),
 ('gd-13-shed', 'fast asleep with his head under his wing.', 'Through the shed window the twins see Sam and Uncle Hans building the steady bridge.'),
 ('gd-14-snowflake', 'Then it spat at her.', 'Snowflake spits at Livi while Chloe and Uncle Hans try not to laugh.'),
 ('gd-15-make-up', 'That\'s how we work,', 'Back to back in the hay loft, each twin with a dog on her lap.'),
 ('gd-16-dino-sock', 'little tufts of soft white fluff.', 'Simona holds up the small muddy dinosaur sock covered in white alpaca fluff.'),
 ('gd-17-safe-house', 'came round the big rock and saw them all.', 'Marshmallow\'s safe house behind the vines, with Jakob arriving with his bucket.'),
 ('gd-18-sunset', 'one white alpaca, humming.', 'Walking home at sunset with Marshmallow, Jakob, Uncle Hans and the dogs.'),
 ('gd-19-show', 'everybody agreed with him.', 'At the Bellbird Show, Marshmallow crosses the bridge while the family cheers.'),
 ('gd-20-blue-sash', 'blue behind it.', 'The bowerbird flies off with the blue champion\'s sash while the twins and dogs watch from the veranda.'),
]
if BOOK == 2:
    PICS = book2.PICS
used, missing = [], []
for pid, anchor, alt in PICS:
    src = ART/f'{pid}.webp'
    if not src.exists():
        missing.append(pid); continue
    im = Image.open(src).convert('RGB'); im.save(IMG/f'{pid}.jpg', 'JPEG', quality=86)
    i = md.find(anchor)
    if i < 0: sys.exit(f'anchor not found for {pid}: {anchor}')
    end = md.find('\n\n', i)
    block = f'\n\n<div class="illus"><img src="images/{pid}.jpg" alt="{alt}" /></div>'
    md = md[:end] + block + md[end:]
    used.append(pid)

# drop doc title + byline; restructure headings
if BOOK == 1:
    md = re.sub(r'\A# The Golden Detectives\n\n.*?\n\n', '', md, flags=re.S)
    md = md.replace("## Who's Who at Wattle Hill Farm", "# Who's Who at Wattle Hill Farm {.whoswho}")
    md = md.replace('## Part One: The Blue Thief', '# Part One {.part}\n\n<p class="parttitle">The Blue Thief</p>')
    md = md.replace('## Part Two: The Missing Alpaca', '# Part Two {.part}\n\n<p class="parttitle">The Missing Alpaca</p>')
    md = re.sub(r'(?m)^\*THE END\*$', '<p class="theend">THE END</p>', md)
else:
    md, faces2 = book2.structure(md, ART, IMG)
md = re.sub(r'^### (Chapter \d+): (.+)$', r'# \1 {.chapter}\n\n<p class="chaptitle">\2</p>', md, flags=re.M)
# scene breaks
md = re.sub(r'^---$', '<p class="break">&#42;&#160;&#160;&#42;&#160;&#160;&#42;</p>', md, flags=re.M)
# case notes box
md = md.replace('> **CASE NOTES**', '> <p class="casehead">CASE NOTES</p>')
# story words
import storywords, popups
if BOOK == 1:
    md, glossary, counts = popups.apply(md)
else:
    _terms, _limits = storywords.book2_terms()
    md, glossary, counts = popups.apply(md, _terms, book2.gloss(), _limits)
print('popup links', sum(counts.values()), 'words', sum(1 for v in counts.values() if v))
if BOOK == 1:
    md, faces = storywords.whos_who(md, ART, IMG)
else:
    faces = faces2
print('faces', len(faces))
# dedication and ending
front = '# For Juna {.unlisted .dedication}\n\n<p class="dedication">For Juna,<br/>who wanted a story where nobody dies,<br/>there is not too much blood,<br/>and the dogs are detectives too.</p>\n\n'
if BOOK == 2:
    front = book2.DEDICATION
end = '\n'
md = front + md + '\n\n' + glossary + end
(B/'book.md').write_text(md)
css = '''
body { font-family: serif; line-height: 1.45; }
p { margin: 0; text-indent: 1.2em; }
h1 + p, .chaptitle + p, .break + p, .illus + p, blockquote p { text-indent: 0; }
h1 { text-align: center; font-size: 1.1em; font-weight: normal; letter-spacing: 0.15em; text-transform: uppercase; margin: 2.5em 0 0.2em 0; page-break-before: always; }
.chaptitle { text-align: center; font-size: 1.6em; font-weight: bold; text-indent: 0; margin: 0 0 1.6em 0; line-height: 1.2; }
h1.part { margin-top: 35%; font-size: 1.3em; }
.parttitle { text-align: center; font-size: 2em; font-weight: bold; text-indent: 0; }
.break { text-align: center; text-indent: 0; margin: 1em 0; }
.illus { text-align: center; margin: 1em 0; page-break-inside: avoid; }
.illus img { width: 100%; max-width: 100%; }
blockquote { border: 2px solid #555; border-radius: 6px; margin: 1.5em 0.5em; padding: 0.6em 0.9em; }
blockquote p { margin: 0.35em 0; }
.casehead { text-align: center; font-weight: bold; letter-spacing: 0.2em; }
.whoswho ~ ul, ul { padding-left: 1.2em; }
li { margin: 0.35em 0; }
a.sw { color: inherit; text-decoration: underline; }
.swhead { page-break-before: always; text-align: center; text-indent: 0; font-weight: bold; margin: 2em 0 1em 0; }
aside.storyword { font-size: 0.9em; margin: 0.6em 0; }
aside.storyword p, .swentry, .swintro { text-indent: 0; margin: 0.5em 0; }
.who { clear: both; margin: 0.7em 0; min-height: 4.8em; }
.who img.face { float: left; width: 4.6em; height: 4.6em; margin: 0 0.7em 0.3em 0; }
.whotext { text-indent: 0; }
.theend { text-align: center; text-indent: 0; letter-spacing: 0.3em; margin: 2em 0; }
.dedication, .tbc { text-align: center; text-indent: 0; font-style: italic; margin-top: 35%; line-height: 1.7; }
'''
if BOOK == 2:
    css += book2.CSS
(B/'style.css').write_text(css)
meta = '''---
title: "The Golden Detectives"
author: "Papa"
lang: en-GB
date: 2026-12-16
rights: "Written for Juna. Private family edition."
description: "A farm detective story set in Australia, starring the twins Simona and Livi and their golden retrievers Nala and Mathilda."
---
'''
if BOOK == 2:
    meta = book2.META
(B/'meta.yaml').write_text(meta)
out = B/('The Golden Detectives.epub' if BOOK == 1 else 'The Golden Detectives 2.epub')
cmd = ['pandoc', str(B/'meta.yaml'), str(B/'book.md'), '-f', 'markdown+smart-implicit_figures', '-t', 'epub3',
       '--css', str(B/'style.css'), '--epub-cover-image', str(IMG/'cover.jpg'), '--split-level=1', '--toc', '--toc-depth=1',
       '--resource-path', str(B), '-o', str(out)]
subprocess.run(cmd, check=True, cwd=B)
print('used', used); print('missing', missing); print(out, out.stat().st_size)
