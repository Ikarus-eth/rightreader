# Story-word pop-ups: link the first use of each term in each chapter to a short note (EPUB 3 noteref/footnote),
# and build an alphabetical "Story Words" page for the back of the book.
import re, html
TERMS = [  # (key, regex matching the text in the story, headword, explanation in story context)
 ('wattle-hill', r'Wattle Hill Farm', 'Wattle Hill Farm', 'The farm where Simona, Livi and their big family live, in the hills of New South Wales, Australia. Wattle is an Australian tree with fluffy yellow flowers.'),
 ('marshmallow', r'Marshmallow', 'Marshmallow', "Siana's fluffy white alpaca. Alpacas are related to camels and come from South America. Marshmallow loves carrots, hums when she is happy and spits at people she doesn't know."),
 ('bellbird-show', r'Bellbird Show', 'Bellbird Show', 'A country fair in the nearby town of Bellbird at the end of January. Farmers bring their best animals, vegetables and cakes to win prizes. Siana wants to win the alpaca obstacle course.'),
 ('bob', r'\bBob\b', 'Bob', "Sia's grey toy rabbit. She takes him everywhere, even into the bath."),
 ('houdini', r'\bHoudini\b', 'Houdini', 'The family goat. He is named after Harry Houdini, a real magician who could escape from anything. The goat can open every gate and door on the farm, but he never closes one.'),
 ('uncle-hans', r'Uncle Hans', 'Uncle Hans', "Mama's big brother. He was a police detective in Sydney for 35 years. Now he grows tomatoes in a cottage at the end of the farm road."),
 ('sergeant', r'\bSergeant\b', 'Sergeant', "Uncle Hans's cockatoo, a big white Australian parrot with a yellow crest. He learned police words from Hans's old police friends. A sergeant is also a rank in the police."),
 ('three-questions', r'three questions', 'the three questions', "Uncle Hans's way of starting every case: What do we know? What do we think? How can we check?"),
 ('gum-trees', r'gum trees', 'gum trees', 'The Australian name for eucalyptus trees. Many have smooth white trunks with peeling bark, and their leaves smell fresh, a bit like cough drops.'),
 ('cicadas', r'cicadas', 'cicadas', 'Insects that sit in trees and make a very loud buzzing sound on hot summer days.'),
 ('galaxy', r'the Galaxy', 'the Galaxy', "Jakob's favourite marble. It is dark blue with tiny silver specks, like the night sky."),
 ('magpies', r'\bmagpies\b', 'magpies', 'Australian magpies are black-and-white birds. In spring some of them swoop down at people to protect their nests.'),
 ('kookaburra', r'kookaburra', 'kookaburra', 'An Australian bird whose call sounds like loud laughing.'),
 ('cow-pat', r'cow pat', 'cow pat', 'A round, flat pile of cow poo in a field. Dogs think it smells wonderful. People do not.'),
 ('stockman', r"stockman's hut", "stockman's hut", 'A small hut where stockmen slept in the old days. Stockmen were Australian cowboys who looked after cattle. Simona, Livi and Jakob have promised to keep this one secret.'),
 ('bowerbird', r'satin bowerbird', 'satin bowerbird', 'A real Australian bird. The male is shiny blue-black with violet eyes. He builds a bower and decorates it with blue things to impress a female.'),
 ('bower', r'\bbower\b', 'bower', 'Not a nest. It is a little avenue of sticks that a male bowerbird builds and decorates, like a stage to show off on.'),
 ('golden-detectives', r'The Golden Detectives', 'The Golden Detectives', "Simona and Livi's detective agency, named after their golden retrievers, Nala and Mathilda. Jakob is the assistant."),
]

ONCE_PER_BOOK = {'wattle-hill','marshmallow','bellbird-show','bob','houdini','uncle-hans','sergeant','galaxy','golden-detectives'}
_seen_book = set()

def link_chapter(text, cno):
    """text = markdown of one chapter. Returns text with links and the asides appended."""
    paras = text.split('\n\n')
    notes = []
    done = set()
    for i, p in enumerate(paras):
        s = p.lstrip()
        if not s or s.startswith(('<', '#', '>')):
            continue
        for key, rx, head, expl in TERMS:
            if key in done or (key in ONCE_PER_BOOK and key in _seen_book):
                continue
            m = re.search(rx, p)
            if not m:
                continue
            word = m.group(0)
            nid, rid = f'sw-c{cno}-{key}', f'swref-c{cno}-{key}'
            link = f'<a epub:type="noteref" class="sw" href="#{nid}" id="{rid}">{html.escape(word)}</a>'
            p = p[:m.start()] + link + p[m.end():]
            done.add(key)
            if key in ONCE_PER_BOOK: _seen_book.add(key)
            notes.append(f'<aside epub:type="footnote" class="storyword" id="{nid}"><p><a href="#{rid}"><b>{html.escape(head)}</b></a>: {html.escape(expl)}</p></aside>')
        paras[i] = p
    head = '<p class="swhead">Story words in this chapter</p>'
    return '\n\n'.join(paras) + ('\n\n' + head + '\n\n' + '\n\n'.join(notes) if notes else ''), [k for k, *_ in TERMS if k in done]

def apply(md):
    parts = re.split(r'(?m)^(?=# Chapter \d+ )', md)
    out, used = [], set()
    for part in parts:
        m = re.match(r'# Chapter (\d+) ', part)
        if not m:
            out.append(part); continue
        cno = int(m.group(1))
        # keep the chapter's trailing case-notes/next-heading untouched: notes go at the chapter's end
        linked, keys = link_chapter(part.rstrip('\n'), cno)
        used.update(keys)
        out.append(linked + '\n\n')
    md = ''.join(out)
    gl = ['# Story Words {.storywords}', '', '<p class="swintro">Words from this book and what they mean in the story. For any other word, press and hold it to open the dictionary.</p>', '']
    for key, rx, head, expl in sorted((t for t in TERMS if t[0] in used), key=lambda t: t[2].lower().removeprefix('the ')):
        gl.append(f'<p class="swentry"><b>{html.escape(head)}</b>: {html.escape(expl)}</p>')
        gl.append('')
    return md, '\n'.join(gl)

# --- Who's Who with round portraits -------------------------------------------------
WHO = ['who-simona','who-livi','who-nala','who-mathilda','who-mama','who-papa','who-lena','who-sam','who-siana',
       'who-alex','who-jakob','who-paul','who-sia','who-hans','who-houdini','who-marshmallow']

def whos_who(md, art_dir, img_dir):
    """Turn the Who's Who bullet list into entries with round faces (where the portrait exists)."""
    from PIL import Image, ImageDraw
    m = re.search(r"(# Who's Who at Wattle Hill Farm[^\n]*\n\n)((?:- [^\n]*\n?)+)", md)
    if not m: return md, []
    items = [l[2:].strip() for l in m.group(2).strip().split('\n')]
    out, used = [], []
    for i, txt in enumerate(items):
        name, _, rest = txt.partition('. ')
        pid = WHO[i] if i < len(WHO) else None
        src = art_dir / f'{pid}.webp' if pid else None
        img = ''
        if src and src.exists():
            im = Image.open(src).convert('RGB').resize((360, 360), Image.LANCZOS)
            mask = Image.new('L', (360*4, 360*4), 0); ImageDraw.Draw(mask).ellipse((8, 8, 360*4-8, 360*4-8), fill=255)
            mask = mask.resize((360, 360), Image.LANCZOS)
            bg = Image.new('RGB', (360, 360), (255, 255, 255)); bg.paste(im, (0, 0), mask)
            bg.save(img_dir / f'{pid}.jpg', 'JPEG', quality=88)
            img = f'<img class="face" src="images/{pid}.jpg" alt="{html.escape(name)}" />'
            used.append(pid)
        out.append(f'<div class="who">{img}<p class="whotext"><b>{html.escape(name)}.</b> {html.escape(rest)}</p></div>')
    return md[:m.start(2)] + '\n\n'.join(out) + '\n\n' + md[m.end(2):], used

# --- Book 2 (The Bellbird Saboteur) ------------------------------------------------
# Story words for Book 2: the Book 1 words that come back, explained for Book 2, plus the town of Bellbird.
# Matched case-sensitively. The manuscript export uses curly apostrophes, so regexes accept both.
TERMS2 = [
 ('wattle-hill', r'Wattle Hill Farm', 'Wattle Hill Farm', 'The farm where Simona, Livi and their big family live, in the hills of New South Wales, Australia. Wattle is an Australian tree with fluffy yellow flowers.'),
 ('bellbird-town', r'\bBellbird\b(?! Show| Bugle| Creek| road| Vet)', 'Bellbird', 'The little country town nearest to Wattle Hill Farm, with one main street of old shops. A bellbird is a small green Australian bird whose call sounds like a tiny bell.'),
 ('kurrawong', r'\bKurrawong\b', 'Kurrawong', 'A bigger town over the hills from Bellbird. The high school and the big police station are there.'),
 ('harvest-mart', r'Harvest Mart', 'Harvest Mart', 'A big supermarket company from Sydney. Ms Lockwood works for it, and it wants to buy the shops on Bellbird’s main street.'),
 ('bugle', r'Bellbird Bugle', 'the Bellbird Bugle', 'Bellbird’s little weekly newspaper. A bugle is a small trumpet.'),
 ('blue-wren', r'Blue Wren Café', 'the Blue Wren Café', 'Bree Carter’s café on the main street. A blue wren is a tiny Australian bird; the male is bright blue.'),
 ('snowflake', r'\bSnowflake\b', 'Snowflake', 'The Pembertons’ beautiful white alpaca. She spat at Livi in the first book.'),
 ('marshmallow', r'Marshmallow', 'Marshmallow', "Siana's fluffy white alpaca. She won the champion's sash at the Bellbird Show, hums when she is happy and spits at people she doesn't know."),
 ('bellbird-show', r'Bellbird Show', 'Bellbird Show', 'The country fair in Bellbird at the end of January, where farmers show their best animals, vegetables and cakes. Marshmallow won the alpaca obstacle course there.'),
 ('bob', r'\bBob\b', 'Bob', "Sia's grey toy rabbit. She takes him everywhere."),
 ('houdini', r'\bHoudini\b', 'Houdini', 'The family goat. He is named after Harry Houdini, a real magician who could escape from anything. The goat can open every gate and door on the farm, but he never closes one.'),
 ('uncle-hans', r'Uncle Hans', 'Uncle Hans', "Mama's big brother. He was a police detective in Sydney for 35 years. Now he grows tomatoes in a cottage at the end of the farm road."),
 ('sergeant', r'\bSergeant\b(?! Briggs)', 'Sergeant', "Uncle Hans's cockatoo, a big white Australian parrot with a yellow crest. He learned police words from Hans's old police friends."),
 ('three-questions', r'three questions', 'the three questions', "Uncle Hans's way of starting every case: What do we know? What do we think? How can we check?"),
 ('gum-trees', r'gum trees', 'gum trees', 'The Australian name for eucalyptus trees. Many have smooth white trunks with peeling bark.'),
 ('stockman', r"stockman['’]s hut", "stockman's hut", 'A small old stone hut across the creek, where stockmen slept in the old days. Stockmen were Australian cowboys who looked after cattle.'),
 ('bowerbird', r'satin bowerbird', 'satin bowerbird', 'A real Australian bird. The male is shiny blue-black with violet eyes. He builds a bower and decorates it with blue things to impress a female.'),
 ('bower', r'\bbower\b', 'bower', 'Not a nest. It is a little avenue of sticks that a male bowerbird builds and decorates, like a stage to show off on.'),
 ('golden-detectives', r'(?:The|the) Golden Detectives', 'The Golden Detectives', "Simona and Livi's detective agency, named after their golden retrievers, Nala and Mathilda. Jakob is the assistant."),
]

# Who's Who faces for Book 2, by the start of each entry. One or two portraits from art/.
WHO2 = [
 ('Simona', ['who-simona']), ('Livi', ['who-livi']), ('Nala', ['who-nala']), ('Mathilda', ['who-mathilda']),
 ('Mama', ['who-mama', 'who-papa']), ('Lena', ['who-lena']), ('Sam', ['who-sam', 'who-siana']),
 ('Alex', ['who-alex']), ('Jakob', ['who-jakob']), ('Paul', ['who-paul']), ('Sia', ['who-sia']),
 ('Uncle Hans', ['who-hans']), ('Houdini', ['who-houdini', 'who-marshmallow']),
 ('Gordon', ['who-gordon']), ('Ruby', ['who-ruby']), ('Rosie', ['who-rosie']), ('Mia', ['who-mia', 'who-jonas']),
 ('Bree', ['who-bree']), ('Ollie', ['who-ollie']), ('Dr Anika Shah', ['who-shah']), ('Mr Reyes', ['who-reyes']),
 ('Mrs Edna Fairweather', ['who-fairweather']), ('Constable Mai Nguyen', ['who-nguyen', 'who-briggs']),
 ('Rob and Chloe', ['who-pemberton', 'who-chloe']), ('Ms Vanessa Lockwood', ['who-lockwood']),
]

def _round_face(src, size=360):
    from PIL import Image, ImageDraw
    im = Image.open(src).convert('RGB').resize((size, size), Image.LANCZOS)
    mask = Image.new('L', (size*4, size*4), 0); ImageDraw.Draw(mask).ellipse((8, 8, size*4-8, size*4-8), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    bg = Image.new('RGB', (size, size), (255, 255, 255)); bg.paste(im, (0, 0), mask)
    return bg

def whos_who2(section, art_dir, img_dir):
    """Book 2: the Who's Who section is plain paragraphs with two sub-headings.
    Returns HTML blocks: sub-headings, and one entry per paragraph with one or two round faces."""
    from PIL import Image
    out, used = [], []
    for para in [p.strip() for p in section.strip().split('\n\n') if p.strip()]:
        if not re.search(r'[.!?]$', para) and len(para) < 40:
            out.append(f'<p class="whosub">{html.escape(para)}</p>'); continue
        m = re.match(r'(.+?[.,])\s(.*)$', para, re.S)
        name, rest = (m.group(1), m.group(2)) if m else (para, '')
        pids = next((f for start, f in WHO2 if para.startswith(start)), [])
        faces = [_round_face(art_dir / f'{p}.webp') for p in pids if (art_dir / f'{p}.webp').exists()]
        img = ''
        if faces:
            fid = '-'.join(pids)
            if len(faces) == 1:
                faces[0].save(img_dir / f'{fid}.jpg', 'JPEG', quality=88); cls = 'face'
            else:
                both = Image.new('RGB', (720, 360), (255, 255, 255))
                both.paste(faces[0], (0, 0)); both.paste(faces[1], (360, 0))
                both.save(img_dir / f'{fid}.jpg', 'JPEG', quality=88); cls = 'face pair'
            img = f'<img class="{cls}" src="images/{fid}.jpg" alt="{html.escape(name.rstrip(".,"))}" />'
            used += pids
        out.append(f'<div class="who">{img}<p class="whotext"><b>{html.escape(name)}</b> {html.escape(rest)}</p></div>')
    return '\n\n'.join(out), used
