#!/usr/bin/env python3
"""Stage 1 application: REVET Group A (31) + Group B (8), as amended.
All edits keyed to ORIGINAL line numbers of GAS-2.1-working.md
(840,008 bytes, SHA-256 124369a6...). Aborts before writing on any
failed assertion."""
import re, sys, hashlib

PATH = 'working/GAS-2.1-working.md'
raw = open(PATH, encoding='utf-8').read()
assert hashlib.sha256(raw.encode()).hexdigest().startswith('124369a6'), 'hash mismatch'
lines = raw.split('\n')
N = len(lines)
errors = []

def L(n):  # 1-based
    return lines[n-1]

subs = {}   # lineno -> list of (old, new, item, expected_count)
def sub(n, old, new, item, count=1):
    subs.setdefault(n, []).append((old, new, item, count))

def full(n, new, item):
    subs.setdefault(n, []).append((L(n), new, item, 1))

attr_new = {}  # attribution transforms, applied before subs on the same line
def attrfull(n, new, item):
    attr_new[n] = (new, item)

# ---------- Group B: equative propagation ----------
sub(812, 'active and equative series', 'active and Type 1 series', 'B1')
sub(818, 'deadpan Type 1 equations', 'deadpan Type 1 *be*-clauses', 'B2')
sub(847, '**Equative contrast → transitive action:**', '**Classifying contrast → transitive action:**', 'B3')
sub(898, 'an equative kernel locks', 'a specificational kernel locks', 'B4')
sub(940, 'the three-word equative kernel', 'the three-word specificational kernel', 'B5')
sub(1237, 'Chapter 2, in its section on equative clauses, showed', 'Chapter 2, in ‘Tautology and the *Be* Relations,’ showed', 'B6')
sub(1504, 'Chapter 2 showed metaphor made by the equative clause (*we are boats*)', 'Chapter 2 showed metaphor made by the classifying clause (*boats against the current*)', 'B7')
sub(5169, 'the base clause is an **equative clause** (one that says *X is Y*)', 'the base clause is a **specificational clause** (one that says *X is Y*, with the appositive supplying the value)', 'B8')

# ---------- Group A ----------
# A2 Sampson
sub(1759, 'says *you* three times', 'says *you* twice', 'A2')
# A3 Golding
sub(522, 'within a three-word frame', 'within a four-word frame', 'A3')
# A4 Lewis
sub(1642, '*a total abstainer* three places before *an alcoholic*', '*a total abstainer* two places before *an alcoholic*', 'A4')
# A5 Waugh / Leavis
sub(2272, 'in four words.', 'in three words.', 'A5a')
sub(2452, 'into six words.', 'into three compounds.', 'A5b')
# A6 Thoreau
sub(3899, 'And the closing content clause, *that I had not lived*, the object of *discover*, is interrupted just before its final verb by the temporal clause *when I came to die*.',
         'And the temporal clause *when I came to die* is held in suspension between *not* and *discover*, so that the closing content clause, *that I had not lived*, arrives as the sentence’s last, delayed disclosure.', 'A6')
# A7 Bailyn (+ A16 token on same line)
sub(7763, 'across seventy-four words', 'across sixty words', 'A7')
# A8 Krook
sub(8017, 'traverse sixty-four words of left-branching suspense', 'traverse forty-eight words of left-branching suspense', 'A8')
# A9 cross-reference
sub(4545, 'belongs as much to the next chapter as to this one', 'belongs as much to the chapter on the passive as to this one', 'A9a')
sub(4553, 'as the next chapter will argue', 'as the chapter on the passive will argue', 'A9b')
# A10 closing promise
sub(4992, ' It is the subject of the next.', '', 'A10')
# A11 direction slip (+ A15 centre token same line)
sub(5246, 'takes centre stage in later chapters', 'takes center stage in an earlier chapter', 'A11')
# A14 Ch.13 table
sub(6045, '*the department*', '*everyone in the department*', 'A14a')
sub(6047, '*by the department*', '*by everyone in the department*', 'A14b')
# A19 objective complement sites
sub(1165, 'and objective complement.', 'and object complement.', 'A19a')
full(1260, '### Object complement', 'A19b')
sub(1262, 'The objective complement, or object complement, is', 'The object complement, or objective complement, is', 'A19c')
sub(1283, '| Objective complement    | object complement', '| Object complement       | objective complement', 'A19d')
# A19 *** headings in Ch.3
for n in (1125, 1163, 1285, 1351, 1375, 1446, 1528, 1586, 1660, 1757, 1792):
    old = L(n)
    assert old.startswith('## ***') and old.endswith('***'), f'A19 heading shape line {n}: {old!r}'
    full(n, '## ' + old[6:-3], 'A19-head')
# A20 *** headings in Ch.12
for n, new in ((5596, '## The Interrogative'), (5774, '## The Imperative'), (5939, '## The Exclamatory Sentence')):
    full(n, new, 'A20')
# A21 Table 2 negations (line 396)
sub(396, 'Inserts *not* / *no*', 'Negation: *not* with the verb, or *no* before a noun', 'A21')
# A22 Pullum dedup
full(6130, '> — Pullum, §2.2.2.', 'A22')
# A23 middles star
sub(6234, '*cuts easily by anyone* is impossible', '*\\*This bread cuts easily by anyone* is impossible', 'A23')
# A24 fused-relative row
sub(2732, '| Clause ', '| Fused relative ', 'A24')
# A25 finite clause
sub(3827, 'Every clause contains a subject and a predicate.', 'A finite clause in full form contains a subject and a predicate.', 'A25')
# A26 Pattee frame sentence prepended to l.4023 paragraph
sub(4023, 'This single embedding may cause no problems',
    'The frame here is not itself a relative clause but a content clause (*that women could write…*), the object of *admit*, with a relative clause embedded inside it; it is the piling of clause within clause, of either kind, that taxes the reader. This single embedding may cause no problems', 'A26')
# A27 zero-marker: subject qualification + Kerr re-label
sub(3869, 'altogether whenever the clause boundary remains clear',
          'altogether—though only where the missing word is not the clause’s subject—whenever the clause boundary remains clear', 'A27a')
sub(3874, 'and *the harness is removed from their backs* (for *when the harness is removed*) are equally dependent',
          'and *the harness is removed from their backs*—a zero relative, its marker dropped after *the moment*—are equally dependent', 'A27b')
# A28 closing sentence for the If section: new paragraph after l.3899 (insertion below)
# A29 smaller Ch.7 items
sub(3505, '| Exclusive alternative', '| Presents a bounded choice', 'A29a')
sub(3417, 'links three short clauses without conjunctions', 'links three short clauses asyndetically', 'A29b')
sub(3339, 'a cascade of deliberate comma splices', 'a cascade of deliberate asyndetic parataxis', 'A29c')
sub(3284, 'cannot link words or phrases (*\\*cold for winter*)',
          'cannot link words or phrases, and a *for*-clause cannot be fronted (*\\*For the storm broke early, we cancelled the crossing*)', 'A29d')
# A30 Blackmur back-reference: replace l.5971 prose; delete quote lines (deletions below)
full(5971, 'Exclamative force can also help a passage turn from description to interpretation—as in the two sentences quoted at the end of the Imperative section.', 'A30')
# A31: strip terminal period on addition entry lines (uniform minimal form)
for n in (8089, 8090, 8244, 8547, 8645, 8952):
    old = L(n)
    assert old.endswith('.'), f'A31 line {n} does not end with period: {old!r}'
    full(n, old[:-1], 'A31')

# ---------- A15/A16 British-spelling sweeps (line-targeted) ----------
spell = [
 (4207,'honouring','honoring'), (4303,'labours','labors'), (4480,'emphasise','emphasize'),
 (4553,'centre','center'), (4568,'capitalise','capitalize'), (4570,'recognised','recognized'),
 (4661,'generalisation','generalization'), (4760,'organised','organized'),
 (4801,'italicised','italicized'), (4811,'italicised','italicized'), (4819,'italicised','italicized'),
 (4844,'italicised','italicized'), (5015,'italicised','italicized'), (5020,'characterisation','characterization'),
 (5041,'emphasise','emphasize'), (5069,'organised','organized'), (5181,'generalisation','generalization'),
 (5313,'summarising','summarizing',2), (5324,'summarising','summarizing'), (5324,'analyse','analyze'),
 (5423,'recognise','recognize'), (5547,'generalising','generalizing'),
 (6084,'generalisations','generalizations'), (6088,'Recognising','Recognizing'), (6143,'emphasises','emphasizes'),
 (6258,'favours','favors'), (6421,'criticised','criticized'), (6476,'criticised','criticized'),
 (6463,'nominalisations','nominalizations'), (6533,'analyses','analyzes'),
 (6898,'dramatises','dramatizes'), (6914,'metre','meter'), (7216,'characterisation','characterization'),
 (7218,'organising','organizing'), (7278,'organises','organizes'), (7470,'organises','organizes'),
 (7400,'organisation','organization'), (7410,'behaviour','behavior'), (7424,'nominalisations','nominalizations'),
 (7449,'italicised','italicized'), (7458,'analysed','analyzed'), (7516,'mechanised','mechanized'),
 (7558,'analysed','analyzed'), (7721,'summarises','summarizes'), (7763,'civilisations','civilizations'),
 (8011,'analysing','analyzing'), (8066,'italicised','italicized'),
]
for entry in spell:
    n, brit, amer = entry[0], entry[1], entry[2]
    cnt = entry[3] if len(entry) > 3 else 1
    sub(n, brit, amer, 'A15/A16-spell', cnt)

# ---------- A17/A18 attribution normalisation (programmatic, by range) ----------
ATTR_RANGES = [(1806, 2152, 'A18'), (4560, 4992, 'A17'), (4993, 5569, 'A17'), (5570, 6019, 'A17')]
attr_count = 0
for a, b, item in ATTR_RANGES:
    for n in range(a, b + 1):
        l = L(n)
        if re.match(r'^> —', l):
            new = l
            if new.startswith('> — '):
                new = '> —' + new[4:]
            if new.endswith('.'):
                new = new[:-1]
            if new != l:
                attrfull(n, new, item)
                attr_count += 1
print(f'attribution lines normalised: {attr_count}')

# ---------- Deletions ----------
deletions = set()
# A1 furniture lines, matched by stripped content
furniture = [
 "— Stevenson's two hazards (Interrogative, opening)",
 '— The interior question in fiction: the exhibit series',
 '— The interior question in nonfiction: topic-directing questions',
 '**Anchor:** follows Block 2 (same markdown anchor: “The questions create movement because each advances the thought; question marks alone would not do so.”)',
 '— Questions as titles',
 '— The over-concentration warning, the Handlin batteries, and the full Glazer series',
 '— Leading questions: the negative form, and the rhetorical-question series',
 '— The five types of imperative',
 '— The closing cohesion passage (Blackmur)',
 '— The exclamation collection',
]
for i, l in enumerate(lines):
    if l.strip() in furniture:
        deletions.add(i + 1)
assert len([d for d in deletions]) == 10, f'A1 furniture found: {sorted(deletions)}'
# A1 closing-note block ll.6007-6017
assert L(6007).startswith('## Closing note'), f'A1 block start: {L(6007)!r}'
assert L(6019).startswith('Interrogatives, imperatives, and exclamatives are most revealing'), 'A1 concluding para moved'
for n in range(6007, 6018):
    deletions.add(n)
# A30 re-quotation lines 5973-5975
assert L(5973).startswith('> What an expression'), f'A30 quote: {L(5973)!r}'
assert L(5975).startswith('> —R. P. Blackmur'), f'A30 attrib: {L(5975)!r}'
deletions.update({5973, 5974, 5975})
# A12 Austen lines (moved, not lost)
assert L(8089).startswith('Austen, Jane'), 'A12 Austen lead'
assert L(8090).startswith('———,'), 'A12 Austen cont'
deletions.update({8089, 8090})

# ---------- Insertions (after original line number) ----------
insertions = {
 3899: ['', 'The same test—substitution and function—settles *why*, *when*, and *where*: each is a relative signal when the clause it opens attaches to a noun of reason, time, or place, and introduces a content clause when the clause as a whole completes a verb or a noun.'],
 8126: ['', 'Austen, Jane, *Emma*', '———, *Pride and Prejudice*'],
 8563: ['King, Martin Luther, Jr., "Letter from Birmingham Jail" (1963)'],
}

# ---------- Apply ----------
out = []
applied = []
for n in range(1, N + 1):
    if n in deletions:
        continue
    l = L(n)
    if n in attr_new:
        newl, item = attr_new[n]
        l = newl
        applied.append((n, item))
    if n in subs:
        for old, new, item, cnt in subs[n]:
            if l.count(old) != cnt:
                errors.append(f'line {n} [{item}]: expected {cnt} occurrence(s) of {old[:60]!r}, found {l.count(old)}')
            else:
                l = l.replace(old, new)
                applied.append((n, item))
    out.append(l)
    if n in insertions:
        out.extend(insertions[n])
        applied.append((n, 'INSERT'))

if errors:
    print('ABORT — no file written:')
    for e in errors: print(' ', e)
    sys.exit(1)

text = '\n'.join(out)
# Collapse 3+ blank runs to 2 within the Ch.12 span of the NEW text only:
# locate by chapter headings in output
idx12 = next(i for i, l in enumerate(out) if l.startswith('# Chapter 12'))
idx13 = next(i for i, l in enumerate(out) if l.startswith('# Chapter 13'))
seg = out[idx12:idx13]
collapsed = []
run = 0
for l in seg:
    if l == '':
        run += 1
        if run <= 2: collapsed.append(l)
    else:
        run = 0
        collapsed.append(l)
out = out[:idx12] + collapsed + out[idx13:]
text = '\n'.join(out)

open(PATH, 'w', encoding='utf-8').write(text)
print(f'APPLIED {len(applied)} edits/insertions; new size {len(text.encode())} bytes; sha256 {hashlib.sha256(text.encode()).hexdigest()[:12]}')
from collections import Counter
print(Counter(item for _, item in applied))
