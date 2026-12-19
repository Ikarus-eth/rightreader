# Book 2, The Bellbird Saboteur: pictures, layout of the doc export, dedication, style and metadata.
# Used by build_epub.py --book 2.
import re
import storywords
from gloss import GLOSS, GLOSS2

# picture id -> (anchor text that ends the paragraph after which it goes, alt text)
# Pictures from the art queue: art/b2-*.webp. An anchor must not come before the scene it shows.
PICS = [
 ('b2-01-bower', 'It was soft and shiny and about as long as her hand.', 'At dusk by the creek, Nala pushes her nose into the bower while Livi holds up a gold thread and the bowerbird glares down.'),
 ('b2-02-bread-box', 'threw a pea at Bob the rabbit.', 'At dinner Paul builds a tower of peas. Everybody laughs except Simona, who stares at him.'),
 ('b2-03-houdini-van', 'with an expression of deep and holy joy.', 'Houdini has his head in the bread rolls in the back of the bakery van while Mia, Simona and Livi pull him out, Siana keeps well back and Nala eats a pretzel in the front seat.'),
 ('b2-04-lost-property', 'because they could see Siana’s face.', "In the bakery's back room Siana hugs the blue sash while Rosie laughs so hard that the flour flies."),
 ('b2-05-rolls', 'which Papa discovered only by sitting on it.', 'The farm kitchen full of bread rolls: Simona with the timer, Livi with a hot tray, and Papa jumping up from the rolls on his chair.'),
 ('b2-06-wedding-sock', 'the finest sock collection in New South Wales.', "At Constable Nguyen's garden wedding, Mathilda sneaks off with a grey sock while Simona tries not to laugh."),
 ('b2-07-cold-fridge', 'The plug was lying on the floor.', "In the vet clinic's storeroom Dr Shah points at the unplugged alarm while Simona and Mathilda look at the gap under the bench."),
 ('b2-08-notebook', 'and which she had decided this was.', "While Senior Constable Briggs and Mia glare at each other, Simona copies a line from Mia's black notebook."),
 ('b2-09-flooded-cafe', 'Every drop the town could send you.”', 'In the flooded café the clock has stopped at ten past eight. Ollie bails with a saucepan and Gordon holds up a metal nut.'),
 ('b2-10-chloe-gate', 'said Chloe Pemberton. “Will you help me?”', 'At dusk Chloe stands at the farm gate with her bicycle, red-eyed, as the twins and the dogs come running.'),
 ('b2-11-veranda', 'and Mathilda sat beside her and leaned, which was Mathilda’s.', 'On the veranda at night Chloe tells her story, with Nala across her boots, while the twins and Uncle Hans listen.'),
 ('b2-12-nails', 'with a noise like hail on a tin roof.', "Sergeant screeches, Gordon drops a box of nails, and the crowd laughs. Simona studies the broken glass on the footpath."),
 ('b2-13-bins', 'She took a step towards the bins.', 'Livi hides behind the green bins holding Nala, who is about to sneeze, as Ms Lockwood turns round.'),
 ('b2-14-oil-roll', 'shook herself joyfully all over Chloe.', 'In the rainy back lane Nala, covered in oil, shakes herself all over Chloe while Simona looks at the dry patch.'),
 ('b2-15-accusation', 'a puppy that had just barked at its own reflection.', 'Outside the pub Livi points up at Ms Lockwood, who smiles down at her, while the little crowd stares.'),
 ('b2-16-sandbags', 'and light was coming through it.', 'In the rain by the war memorial, Rosie and Bree laugh together in the sandbag line while Gordon shouts orders.'),
 ('b2-17-torch', 'Somebody was down there in the flood, with a torch, in the dark.', 'By candlelight in the flat above the bakery, the girls and the dogs watch a single torch moving along the sandbag wall below.'),
 ('b2-18-wading', 'until Livi hissed at her and she came back.', 'Chloe and the twins wade along the flooded lane, holding hands, while far away a hooded figure lifts a sandbag.'),
 ('b2-19-keys', 'She sat down in the flood, up to her neck, and held it up.', 'Mathilda rises out of the dark water with the ring of keys in her mouth.'),
 ('b2-20-mia-window', 'and there was only the roar of the water.', 'Mia shouts down from the lit window and Alex flashes his torch, while Chloe guards the twins and Nala growls.'),
 ('b2-21-houdini-car', 'looking more satisfied than any goat had ever looked.', "Houdini eats the Harvest Mart papers on the back seat of Ms Lockwood's silver car while she shouts and the town laughs."),
 ('b2-22-ruby-steps', 'After a moment Mathilda lay down across her feet.', 'On the back steps of the hall the twins sit with Ruby and her mother. Nala rests her head in Ruby\'s lap.'),
 ('b2-23-bugle-photo', 'And that was the photograph they printed.', 'The newspaper photo: Simona, Chloe and Livi with the dogs and Marshmallow in her sash, Uncle Hans and Sergeant arriving, and Paul with his hands up.'),
 ('b2-24-tin', 'a bird flashed blue-black in the sunlight.', 'By the old stockman\'s hut the twins brush the sand off a rusty tin box while Nala digs and the bowerbird watches.'),
]

DEDICATION = ('# For Juna {.unlisted .dedication}\n\n<p class="dedication">For Juna,<br/>who chose the saboteur,<br/>'
              'asked for floods and danger,<br/>and wanted everybody home safe by bedtime.</p>\n\n')

CSS = '''
.whosub { text-align: center; text-indent: 0; font-weight: bold; letter-spacing: 0.1em; margin: 1.4em 0 0.6em 0; }
.who img.face.pair { width: 9.2em; }
'''

META = '''---
title: "The Golden Detectives: The Bellbird Saboteur"
author: "Papa"
lang: en-GB
date: 2026-12-18
rights: "Written for Juna. Private family edition."
description: "The second Golden Detectives book: a bakery, a flood and a saboteur in the little country town of Bellbird, with the twins Simona and Livi and their golden retrievers Nala and Mathilda."
---
'''

# The Case Notes boxes are plain paragraphs in the doc. A box starts with "CASE NOTES" and ends at a heading,
# a scene break, or one of these story paragraphs that follow a box directly.
CASE_END = ('Simona drew a line under the notes', 'Livi put the notebook down')
LABEL = re.compile(r'^([A-Z][^:.?!]{0,30}:)(?:\s|$)')


def gloss():
    return list(GLOSS) + list(GLOSS2)


def _case_line(p, suspects):
    if p.startswith('The Case of'):
        return f'**{p}**'
    if p == 'Solved.':
        return '**Solved.**'
    m = LABEL.match(p)
    if m:
        return f'**{m.group(1)}** {p[m.end():]}'.rstrip()
    if suspects:
        n = re.match(r'^((?:\S+ ){0,2}\S+?\.)\s', p)
        if n:
            return f'**{n.group(1)}** {p[n.end():]}'
    return p


def case_notes(md):
    paras = md.split('\n\n')
    out, i, boxes = [], 0, 0
    while i < len(paras):
        if paras[i].strip() != 'CASE NOTES':
            out.append(paras[i]); i += 1; continue
        box, i, suspects = ['**CASE NOTES**'], i + 1, False
        while i < len(paras):
            p = paras[i].strip()
            if p.startswith('#') or p == '---' or p.startswith(CASE_END) or p.startswith('<'):
                break
            if p.startswith('Suspects:'):
                suspects = True
            elif LABEL.match(p) or p.startswith('Who could'):
                suspects = False
            box.append(_case_line(p, suspects)); i += 1
        out.append('\n>\n'.join('> ' + b for b in box)); boxes += 1
    print('case notes boxes', boxes)
    return '\n\n'.join(out)


def structure(md, art, img):
    """Turn the doc's Markdown export into the layout the build expects (as for Book 1)."""
    md = re.sub(r'\A# The Golden Detectives[^\n]*\n\n[^\n]*\n\n', '', md)
    m = re.search(r"(?ms)^## Who[’']s Who\n\n(.*?)(?=^## Part )", md)
    who, faces = storywords.whos_who2(m.group(1), art, img)
    md = md[:m.start()] + '# Who’s Who {.whoswho}\n\n' + who + '\n\n' + md[m.end():]
    md = re.sub(r'(?m)^## (Part \w+): (.+)$', r'# \1 {.part}\n\n<p class="parttitle">\2</p>', md)
    md = re.sub(r'(?m)^THE END$', '<p class="theend">THE END</p>', md)
    md = case_notes(md)
    return md, faces
