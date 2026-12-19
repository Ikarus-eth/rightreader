# Pop-up notes: every listed word links to a note for its first 5 appearances in the whole book.
import re, html, collections
from storywords import TERMS
from gloss import GLOSS, CASE
MAX = 5

def prepare(terms, gloss):
    """Compile the story words (case-sensitive) and the word list (case-insensitive unless in CASE)."""
    story_keys = {t[0] for t in terms}
    entries = [(k, rx, h, e, None) for k, rx, h, e in terms] + list(gloss)
    comp = []
    for k, rx, h, e, de in entries:
        flags = 0 if (k in story_keys or k in CASE) else re.I
        comp.append((k, re.compile(rx, flags)))
    return comp, {k: (h, e, de) for k, rx, h, e, de in entries}

COMP, INFO = prepare(TERMS, GLOSS)  # Book 1

def note_html(key, nid, rid, info=None):
    h, e, de = (info or INFO)[key]
    g = f' <i>German: {html.escape(de)}</i>' if de else ''
    return (f'<aside epub:type="footnote" class="storyword" id="{nid}"><p><a href="#{rid}"><b>{html.escape(h)}</b></a>: '
            f'{html.escape(e)}{g}</p></aside>')

def apply(md, terms=None, gloss=None, limits=None):
    """Book 1 by default; pass terms and gloss for another book.
    limits: key -> how many appearances get a note (default MAX), e.g. 10 for characters."""
    limits = limits or {}
    comp, info = (COMP, INFO) if terms is None else prepare(terms, gloss)
    count = collections.Counter()
    parts = re.split(r'(?m)^(?=# Chapter \d+ )', md)
    out = []
    for part in parts:
        m = re.match(r'# Chapter (\d+) ', part)
        if not m:
            out.append(part); continue
        c = int(m.group(1))
        nx = re.search(r'(?m)^# (?!Chapter)', part)
        tail = part[nx.start():] if nx else ''
        part = part[:nx.start()] if nx else part
        paras = part.rstrip('\n').split('\n\n')
        order, firstref = [], {}
        for i, p in enumerate(paras):
            s = p.lstrip()
            if not s or s.startswith(('<', '#', '- ')):
                continue
            cands = []
            for k, rx in comp:
                for mm in rx.finditer(p):
                    cands.append((mm.start(), -(mm.end() - mm.start()), mm.end(), k))
            tags = [(t.start(), t.end()) for t in re.finditer(r'<[^>]*>', p)]
            cands = [c for c in cands if not any(a <= c[0] < b for a, b in tags)]
            cands.sort()
            pos, pieces, last = 0, [], -1
            for st, _, en, k in cands:
                if st < last or count[k] >= limits.get(k, MAX):
                    continue
                # never link inside markdown bold markers or an existing tag
                count[k] += 1
                nid = f'n{c}-{k}'
                if k not in firstref:
                    rid = f'r{c}-{k}'; firstref[k] = rid; order.append(k)
                    a = f'<a epub:type="noteref" class="sw" href="#{nid}" id="{rid}">'
                else:
                    a = f'<a epub:type="noteref" class="sw" href="#{nid}">'
                pieces.append(p[pos:st]); pieces.append(a + p[st:en] + '</a>')
                pos = last = en
            pieces.append(p[pos:])
            paras[i] = ''.join(pieces)
        notes = [note_html(k, f'n{c}-{k}', firstref[k], info) for k in order]
        txt = '\n\n'.join(paras)
        if notes:
            txt += '\n\n<p class="swhead">Words in this chapter</p>\n\n' + '\n\n'.join(notes)
        out.append(txt + '\n\n' + tail)
    md = ''.join(out)
    used = [k for k in info if count[k]]
    gl = ['# Word List {.storywords}', '',
          '<p class="swintro">All the words with pop-up notes in this book, from A to Z, with the German word. For any other word, press and hold it to open the dictionary.</p>', '']
    for k in sorted(used, key=lambda k: info[k][0].lower().removeprefix('the ').lstrip("'")):
        h, e, de = info[k]
        g = f' <i>German: {html.escape(de)}</i>' if de else ''
        gl.append(f'<p class="swentry"><b>{html.escape(h)}</b>: {html.escape(e)}{g}</p>'); gl.append('')
    return md, '\n'.join(gl), count
