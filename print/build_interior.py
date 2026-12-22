#!/usr/bin/env python3
"""Main book: regenerate print-source.md (custom front pages + generated
Contents + manuscript from '# Editor's Note'), run pandoc, link the
Contents (anchors + chapter classes + front/main page groups).
Adapted from the exercises book's build_interior.py."""
import re, subprocess, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PANDOC = os.path.expanduser('~/.local/lib/python3.12/site-packages/pypandoc/files/pandoc')

CONTENTS = [
    'Editor’s Note',
    'Preface',
    'Chapter 1: The Relation of Grammar to Style',
    'Chapter 2: Kernel Sentences',
    'Chapter 3: Noun Phrases',
    'Chapter 4: Verb Phrases',
    'Chapter 5: Adjectives and Adverbs',
    'Chapter 6: Prepositions',
    'Chapter 7: Conjunctions and Coordination',
    'Chapter 8: Dependent Clauses',
    'Chapter 9: Sentence Openers and Inversion',
    'Chapter 10: Free Modifiers: Branching',
    'Chapter 11: The Appositive',
    'Chapter 12: Interrogative, Imperative, Exclamative',
    'Chapter 13: The Passive Transformation',
    'Chapter 14: Parallelism',
    'Chapter 15: Cohesion',
    'Chapter 16: Syntactic Symbolism: Grammar as Analogue',
    'Bibliography-Index of Authors and Editions Quoted',
    'Index of Terms',
]

# 1. print source = custom front pages + generated Contents + manuscript body
t = open('../working/GAS-2.1-working.md', encoding='utf-8').read()
i = t.find('# Editor')
assert i > 0, 'Editor’s Note heading not found in working copy'
body = t[i:]
front = open('front-matter.md', encoding='utf-8').read()
toc_md = '# Contents\n\n' + '\n'.join('- **%s**' % c for c in CONTENTS) + '\n\n'
src = front + toc_md + body

# The manuscript sets many headings directly after a text line; pandoc's
# blank_before_header would absorb them into the paragraph. Normalize the
# BUILD SOURCE only (control file untouched): blank line before every ATX
# heading that follows a non-blank line, outside fenced code blocks.
out, in_fence = [], False
for line in src.split('\n'):
    if line.lstrip().startswith('```'):
        in_fence = not in_fence
    if (not in_fence and re.match(r'^#{1,6} ', line)
            and out and out[-1].strip() != ''):
        out.append('')
    out.append(line)
src = '\n'.join(out)
open('print-source.md', 'w', encoding='utf-8').write(src)

# 2. pandoc to HTML
subprocess.run([PANDOC, '-f', 'markdown-yaml_metadata_block', 'print-source.md',
                '-o', 'interior.html', '--standalone',
                '--metadata', 'pagetitle=Grammar as Style'], check=True)
h = open('interior.html', encoding='utf-8').read()
# House rule: no border line on blockquotes — pandoc's embedded default
# style sets one and wins over the -s stylesheet, so strip it here.
h = h.replace('border-left: 2px solid #e6e6e6;', 'border-left: none;')

# 3. index headings in document order; matching is by queue so repeated
# titles resolve to successive headings.
from collections import defaultdict, deque

def norm(txt):
    txt = re.sub(r'<[^>]+>', '', txt).lower()
    txt = re.sub(r'[^a-z0-9]+', ' ', txt)
    return re.sub(r'\s+', ' ', txt).strip()

queues = defaultdict(deque)
for m in re.finditer(r'<h([123])[^>]*?\sid="([^"]+)"[^>]*>(.*?)</h\1>', h, re.S):
    queues[norm(m.group(3))].append(m.group(2))

def take(txt):
    q = queues.get(norm(txt))
    return q.popleft() if q else None

# 4. link Contents entries
ci = h.find('<h1 id="contents"'); cj = h.find('<h1', ci + 10)
assert ci > 0 and cj > ci, 'Contents h1 not found'
seg = h[ci:cj]
linked = 0
pat = re.compile(r'<li>((?:(?!</?li>|</?ul>).)*)</li>', re.S)

def do_link(m):
    global linked
    inner = m.group(1)
    if '<a ' in inner:
        return m.group(0)
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner).strip())
    target = take(txt)
    if target:
        linked += 1
        return '<li><a href="#%s">%s</a></li>' % (target, inner)
    return m.group(0)

for _ in range(3):
    seg = pat.sub(do_link, seg)

def ch_link(m):
    global linked
    if '<a ' in m.group(0):
        return m.group(0)
    txt = re.sub(r'\s+', ' ', m.group(2)).strip()
    target = take(txt)
    if target:
        linked += 1
        return '<li><a href="#%s"><strong>%s</strong></a>' % (target, m.group(2))
    return m.group(0)

seg = re.sub(r'<li><strong>(([^<]*))</strong>', ch_link, seg)
h = h[:ci] + seg + h[cj:]
print('contents links:', seg.count('<a href="#'))
assert seg.count('<a href="#') == len(CONTENTS), 'not all Contents entries linked'

# 5. classes: chapters
h = re.sub(r'<h1 id="chapter-', '<h1 class="chapter" id="chapter-', h)

# 6. front/main page groups: split at the Chapter 1 h1
m = re.search(r'<h1 class="chapter" id="chapter-1-', h)
assert m, 'chapter 1 h1 not found'
b0 = h.find('<body>')
bend = h.find('</body>')
inner = h[b0 + len('<body>'):m.start()]
rest = h[m.start():bend]
h = (h[:b0 + len('<body>')] + '<div class="front">' + inner + '</div>'
     + '<div class="main">' + rest + '</div>' + h[bend:])
open('interior.html', 'w', encoding='utf-8').write(h)
print('interior.html rebuilt: front/main groups in, chapter h1s:', h.count('class="chapter"'))
