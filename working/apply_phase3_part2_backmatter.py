import re
W='working/GAS-2.1-working.md'
t=open(W,encoding='utf-8').read()
HI=t.index('# Bibliography-Index of Authors and Editions Quoted')
head, idx = t[:HI], t[HI:]

def rep(s, old, new, n=1):
    c=s.count(old); assert c==n, f'count {c} for {old[:60]!r}'
    return s.replace(old,new)

# 1. Repairs: 16 mangled continuations (corrected forms from the revision file;
#    McCarthy entry restores print's "Farrar, Straus & Cudahy")
REPAIRS=[
 ('>-*\u2014, Ulysses. New York: Random House (Modern Library), 1961 (1914) (221)*','\u2014\u2014\u2014, *Ulysses*. New York: Random House (Modern Library), 1961 (1914) (221)'),
 ('>-*\u2014, Poets of Action. London: Methuen & Co., Ltd., 1967 (18, 52)*','\u2014\u2014\u2014, *Poets of Action*. London: Methuen & Co., Ltd., 1967 (18, 52)'),
 ('>-*\u2014, The Saturnian Quest: A Chart of the Prose Works of John Cowper Powys. New York: Barnes and Noble, 1964 (50)*','\u2014\u2014\u2014, *The Saturnian Quest: A Chart of the Prose Works of John Cowper Powys*. New York: Barnes and Noble, 1964 (50)'),
 ('>-*\u2014, The Wheel of Fire. New York: Meridian Books, Inc., 1960 (80, 133)*','\u2014\u2014\u2014, *The Wheel of Fire*. New York: Meridian Books, Inc., 1960 (80, 133)'),
 ('>-*\u2014, A Separate Peace. New York: Macmillan Co., 1959 (88, 107, 155, 245\u2013246)*','\u2014\u2014\u2014, *A Separate Peace*. New York: Macmillan Co., 1959 (88, 107, 155, 245\u2013246)'),
 ('>-*\u2014, Sons and Lovers. New York: New American Library, Inc. (Signet Books), 1960 (1913) (81, 91, 93, 138, 155, 220, 239)*','\u2014\u2014\u2014, *Sons and Lovers*. New York: New American Library, Inc. (Signet Books), 1960 (1913) (81, 91, 93, 138, 155, 220, 239)'),
 ('>-*\u2014, Women in Love. New York: The Viking Press, 1960 (1920) (235\u2013236)*','\u2014\u2014\u2014, *Women in Love*. New York: The Viking Press, 1960 (1920) (235\u2013236)'),
 ('>-*\u2014, In Pursuit of the English. London: MacGibbon & Kee, Ltd., 1960 (57, 81)*','\u2014\u2014\u2014, *In Pursuit of the English*. London: MacGibbon & Kee, Ltd., 1960 (57, 81)'),
 ('>-*\u2014, Out of the Silent Planet. New York: Macmillan Co., 1943 (80)*','\u2014\u2014\u2014, *Out of the Silent Planet*. New York: Macmillan Co., 1943 (80)'),
 (">-*\u2014, The Pilgrim's Regress. Grand Rapids, Mich.: William B. Eerdmans Publishing Co., 1958 (133)*", "\u2014\u2014\u2014, *The Pilgrim's Regress*. Grand Rapids, Mich.: William B. Eerdmans Publishing Co., 1958 (133)"),
 ('>-*\u2014, That Hideous Strength. London: The Bodley Head, 1960 (1945) (19, 27, 101)*','\u2014\u2014\u2014, *That Hideous Strength*. London: The Bodley Head, 1960 (1945) (19, 27, 101)'),
 ('>-*\u2014, They Asked for a Paper. London: Geoffrey Bles, Ltd., 1962 (60)*','\u2014\u2014\u2014, *They Asked for a Paper*. London: Geoffrey Bles, Ltd., 1962 (60)'),
 ('>-*\u2014, Expression in America. New York: Harper & Brothers, Publishers, 1932 (111, 194-195)*','\u2014\u2014\u2014, *Expression in America*. New York: Harper & Brothers, Publishers, 1932 (111, 194-195)'),
 ('>-*\u2014, Near the Ocean: Poems. New York: Farrar, Straus & Giroux, Inc., 1967 (1963) (208)*','\u2014\u2014\u2014, *Near the Ocean: Poems*. New York: Farrar, Straus & Giroux, Inc., 1967 (1963) (208)'),
 ('>-*\u2014, Under the Volcano. Philadelphia: J. B. Lippincott Co., 1965 (1947) (208)*','\u2014\u2014\u2014, *Under the Volcano*. Philadelphia: J. B. Lippincott Co., 1965 (1947) (208)'),
 ('>-*\u2014, On the Contrary. New York: Farrar, Straus & Giroux, Inc., 1961 (1946) (247)*','\u2014\u2014\u2014, *On the Contrary*. New York: Farrar, Straus & Cudahy, Inc., 1961 (1946) (247)'),
]
for old,new in REPAIRS: idx=rep(idx,old,new)
# 17th artifact: stray > on the Time lead entry
idx=rep(idx,'>*Time*,','*Time*,')
print('repairs applied:', len(REPAIRS)+1)

# 2. Misspelled headwords -> the text's own spellings (index region only)
for old,new in [('Belloch, Hillaire','Belloc, Hilaire'),('Kreiger, Murray','Krieger, Murray'),
                ('Tolkein, J. R. R.','Tolkien, J. R. R.'),('Woolcott, Alexander','Woollcott, Alexander'),
                ('Wilen, Marcia','Wiley, Marcia')]:
    idx=rep(idx,old,new)
print('misspelling repairs applied: 5')

# 3. Prunes: candidates from Section II of the revision file, minus the 29
#    re-adjudicated retains (works restored by the Ch.8/Ch.12 blocks or
#    verified present in the current text)
RETAIN={7594,7607,7755,7782,7795,7920,7936,7973,7993,8031,8046,8127,8147,8208,
        8264,8285,8287,8308,8359,8406,8420,8454,8470,8500,8542,8553,8569,8571,8589}
rev=open('research/biblio-index-revision.md',encoding='utf-8').read()
sec2=rev[rev.index('## II. PRUNE LIST'):rev.index('## III. REPAIRS')]
cands=[]
for m in re.finditer(r'\*\*\[line (\d+)\]\*\*\s*(.+?)\s*$', sec2, re.M):
    cands.append((int(m.group(1)), m.group(2).strip()))
assert len(cands)==135, f'candidate count {len(cands)}'
lines=idx.splitlines()
def norm(s):
    s=s.strip().lstrip('>').replace('*','')
    s=re.sub(r'^[\u2014\u2013-]{1,3},', 'DASH,', s)
    s=re.sub(r'\s+',' ',s)
    return s
normlines=[norm(l) for l in lines]
pruned=0
for ln,entry in cands:
    if ln in RETAIN: continue
    e=norm(entry)
    hits=[i for i,nl in enumerate(normlines) if nl==e]
    assert len(hits)==1, f'prune line {ln}: {len(hits)} matches for {e[:60]!r}'
    i=hits[0]; lines[i]=None; normlines[i]='\x00PRUNED\x00'; pruned+=1
print('pruned:', pruned, '(expected 106)')
assert pruned==106
lines=[l for l in lines if l is not None]
idx='\n'.join(lines)

# 4. Additions at alphabetical slots (surname+forename key; leads only)
ADDS=[
 ('austen, jane', ['Austen, Jane, *Emma*.','\u2014\u2014\u2014, *Pride and Prejudice*.']),
 ('child, lee', ['Child, Lee, *Killing Floor*.']),
 ('didion, joan', ['Didion, Joan, "The White Album" (1979)','\u2014\u2014\u2014, *The Year of Magical Thinking* (2005)']),
 ('ellmann, lucy', ['Ellmann, Lucy, *Ducks, Newburyport* (2019)']),
 ('halliday, m. a. k.', ['Halliday, M. A. K., and Ruqaiya Hasan, *Cohesion in English*. London: Longman, 1976']),
 ('ishiguro, kazuo', ['Ishiguro, Kazuo, *The Remains of the Day* (1989)']),
 ('kafka, franz', ['Kafka, Franz, *The Trial*, trans. Willa and Edwin Muir.']),
 ('kincaid, jamaica', ['Kincaid, Jamaica, "Girl" (1978)']),
 ('mccarthy, cormac', ['McCarthy, Cormac, *Blood Meridian*.','\u2014\u2014\u2014, *The Road* (2006)']),
 ('mccormack, mike', ['McCormack, Mike, *Solar Bones* (2016)']),
 ("o'brien, tim", ["O'Brien, Tim, *The Things They Carried* (1990)"]),
 ('provost, gary', ['Provost, Gary, *100 Ways to Improve Your Writing* (1985)']),
 ('pullum, geoffrey k.', ['Pullum, Geoffrey K., "Fear and Loathing of the English Passive," *Language and Communication*, 2014. DOI: 10.1016/j.langcom.2013.08.009']),
 ('strunk, william', ['Strunk, William, Jr., *The Elements of Style*.']),
]
lines=idx.splitlines()
def key_of(line):
    s=line.strip()
    if s.startswith('\u2014'): return None
    parts=s.split(',')
    if len(parts)>=2: return (parts[0]+','+parts[1]).lower().strip()
    return parts[0].lower().strip()
for key,newlines in ADDS:
    done=False
    for i,l in enumerate(lines):
        k=key_of(l)
        if k is not None and k>key:
            lines[i:i]=newlines; done=True; break
    assert done, f'no slot found for {key}'
    print('added:', key)
idx='\n'.join(lines)

# 5. Index of Terms appended
draft=open('research/index-of-terms-draft.md',encoding='utf-8').read().splitlines()
i0=next(i for i,l in enumerate(draft) if l.startswith('Abstraction, level of'))
i1=next(i for i,l in enumerate(draft) if l.startswith('*Verbal icon*'))
entries=[]
for l in draft[i0:i1+1]:
    if l.startswith('## Printed'): continue
    l=re.sub(r'\s*\u26a0\d+','',l)
    entries.append(l)
while entries and not entries[-1].strip(): entries.pop()
idx=idx.rstrip('\n')+'\n\n# Index of Terms\n\n'+'\n'.join(entries)+'\n'
open(W,'w',encoding='utf-8').write(head+idx)
print('back matter applied; Index of Terms entries lines:', len([e for e in entries if e.strip()]))