#!/usr/bin/env python3
"""Main book, two-pass print build (modelled on the exercises book's).
Pass 1: WeasyPrint with target-counter TOC (physical pages).
Compute arabic numbers (physical - front_count), inject data-pg into the
Contents anchors, pass 2 renders literal numbers via leader + attr(data-pg).
Folios come from custom counters (folioR roman in front group, folioA arabic
in main group), so they are correct in both passes."""
import re, subprocess, os, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
WP = [os.path.expanduser('~/.local/bin/weasyprint')]
ENV = dict(os.environ, PYTHONPATH=os.path.expanduser('~/.local/lib/python3.12/site-packages'))
CH1 = 'Chapter 1: The Relation of Grammar to Style'

def render(html, css, out):
    subprocess.run(WP + [html, out, '-s', css], env=ENV, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def parse_toc(pdf):
    def page_layout(n):
        return subprocess.run(['pdftotext', '-layout', '-f', str(n), '-l', str(n), pdf, '-'],
                              capture_output=True, text=True).stdout
    toc = []
    buf = None
    for n in range(3, 12):
        got = 0
        for line in page_layout(n).split('\n'):
            m = (re.match(r'^\s*[•◦]\s*(.+?)\s*(?:\.\s*){2,}(\d+|[ivx]+)\s*$', line)
                 or re.match(r'^\s*[•◦]\s*(.+?)\.\s+(\d+|[ivx]+)\s*$', line))
            if m:
                title = m.group(1)
                if buf:
                    title = buf + ' ' + title
                    buf = None
                toc.append((re.sub(r'\s+', ' ', title).strip(), pgval(m.group(2))))
                got += 1
                continue
            m2 = re.match(r'^\s*[•◦]\s*(.+?)\s*$', line)
            if m2 and not re.search(r'\d+\s*$', line):
                buf = re.sub(r'\s+', ' ', m2.group(1)).strip()
            else:
                m3 = re.match(r'^\s+(.+?)\s*(?:\.\s*){2,}(\d+|[ivx]+)\s*$', line)
                if m3 and buf:
                    toc.append((buf + ' ' + re.sub(r'\s+', ' ', m3.group(1)).strip(),
                                pgval(m3.group(2))))
                    buf = None
                    got += 1
        if n > 3 and not got:
            break
    return toc


def pgval(s):
    if s.isdigit():
        return int(s)
    vals = {'i': 1, 'v': 5, 'x': 10}
    total, prev = 0, 0
    for ch in reversed(s):
        v = vals[ch]
        total += -v if v < prev else v
        prev = max(prev, v)
    return total

def roman(n):
    vals = [(10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]
    out = ''
    for v, r in vals:
        while n >= v:
            out += r
            n -= v
    return out

# pass 1
render('interior.html', 'print.css', 'pass1.pdf')
toc = parse_toc('pass1.pdf')
front_count = next(v for k, v in toc if k == CH1) - 1
print('pass1: toc entries', len(toc), '| front pages:', front_count)

ci = None
h = open('interior.html', encoding='utf-8').read()
ci = h.find('<h1 id="contents"'); cj = h.find('<h1', ci + 10)
seg = h[ci:cj]

def norm_title(t):
    t = t.lower()
    t = re.sub(r'[^a-z0-9]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()
from collections import defaultdict, deque
phys_q = defaultdict(deque)
for k, v in toc:
    phys_q[norm_title(k)].append(v)
count = 0
def anchor_repl(m):
    global count
    idv, inner = m.group(1), m.group(2)
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner).strip())
    key = norm_title(txt)
    q = phys_q.get(key)
    if q:
        count += 1
        p = q.popleft()
        if p <= front_count:
            pg = roman(p)
        else:
            pg = str(p - front_count)
        return '<a href="#%s" data-pg="%s">%s</a>' % (idv, pg, inner)
    return m.group(0)
seg2 = re.sub(r'<a href="#([^"]+)">(.+?)</a>', anchor_repl, seg, flags=re.S)
print('anchors given literal pages:', count)
h2 = h[:ci] + seg2 + h[cj:]
open('interior2.html', 'w', encoding='utf-8').write(h2)

with open('pass2.css', 'w', encoding='utf-8') as f:
    f.write(open('print.css', encoding='utf-8').read())
    f.write("\n#contents + ul li a::after, #contents + ul li li a::after "
            "{ content: leader('. ') attr(data-pg); }\n")
render('interior2.html', 'pass2.css', 'GAS-print-interior.pdf')

# stability check: chapter 1 physical page must be unchanged between passes
def chapter1_physical(pdf):
    out = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
    pages = out.split('\f')
    for i, p in enumerate(pages):
        lines = [l.strip() for l in p.split('\n') if l.strip()]
        if any(l.startswith(CH1) for l in lines[:3]):
            return i + 1
    return None
fc2 = chapter1_physical('GAS-print-interior.pdf') - 1
print('pass2: chapter 1 physical page implies front pages:', fc2)
if fc2 != front_count:
    print('WARNING: pagination shifted between passes; numbers may be off by', fc2 - front_count)
    sys.exit(2)
print('pagination stable; build complete')
