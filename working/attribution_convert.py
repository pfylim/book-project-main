import re, json
W='working/GAS-2.1-working.md'
t=open(W,encoding='utf-8').read()
BI=t.index('# Bibliography-Index')
body=t[:BI]
lines=body.splitlines()
idx=t[BI:]; idx=idx[:idx.index('# Index of Terms')]
namemap={}
for l in idx.splitlines():
    m=re.match(r"([A-Z][A-Za-z'\u2019.-]+), ([A-Z][A-Za-z. ]+?),", l)
    if m: namemap[m.group(1)]=m.group(2)
P=re.compile(r'^(\s*>?\s*)([—-])(\s?)\*([^*]+)\*(\s*\.?)\s*$')
TAIL=re.compile(r',\s*(p\. [\divx]+|pp\. [\divx]+|ch\. \d+|Chapter \d+|introduction|opening|closing|last paragraph|first paragraph|ed\. |trans\. |[A-Z][a-z]+ \d{1,2}, \d{4}|(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}|(?:Spring|Summer|Fall|Winter) \d{4}|Vol\. \d|\d{4}\.?$|\d+\.\d+\.?$)')
def split_tail(s):
    m=TAIL.search(s)
    if m: return s[:m.start()].rstrip(' ,'), s[m.start():].lstrip(', ')
    return s, None
def convert(b):
    b=b.strip()
    if b.endswith('.'): b=b[:-1]
    q=re.search(r'(\u201c[^\u201d]+\u201d|"[^"]+")', b)
    if q:
        author=b[:q.start()].rstrip(' ,')
        quoted=q.group(1)
        after=b[q.end():].lstrip(' ,')
        year=''
        ym=re.match(r'\((\d{4})\)\s*,?\s*', after)
        if ym: year=f' ({ym.group(1)})'; after=after[ym.end():]
        head=f'{author}, {quoted}{year}' if author else f'{quoted}{year}'
        if not after: return head+'.', None
        if year and re.fullmatch(r'(opening|closing|last|first) (line|paragraph|sentence|page)s?', after): return f'{head}, {after}.', None
        inprefix=''
        if after.startswith('in '): inprefix='in '; after=after[3:]
        cont, tail = split_tail(after)
        ym2=re.search(r'\((\d{4})\)$', cont)
        if ym2: cont=cont[:ym2.start()].rstrip(); year2=f' ({ym2.group(1)})'
        else: year2=''
        sep=' ' if quoted.endswith(',”') or quoted.endswith(',"') else ', '
        out=f'{head}{sep}{inprefix}*{cont}*{year2}'
        if tail: out+=f', {tail}'
        return out+'.', None
    parts=b.split(', ')
    if len(parts)>=3 and parts[0] in namemap and namemap[parts[0]].split()[0].rstrip('.') in parts[1]:
        author=f'{parts[1]} {parts[0]}'; remainder=', '.join(parts[2:])
    elif len(parts)>=3 and parts[1] in ('Jr.','Sr.','II','III'):
        author=', '.join(parts[:2]); remainder=', '.join(parts[2:])
    else:
        author=parts[0]; remainder=', '.join(parts[1:])
    if not remainder: return f'*{author}*.', None
    if re.match(r'(p\.|pp\.) ', remainder): return f'{author}, {remainder}.', None
    title, tail = split_tail(remainder)
    ym=re.search(r'\((\d{4})\)$', title)
    year=''
    if ym: title=title[:ym.start()].rstrip(); year=f' ({ym.group(1)})'
    out=f'{author}, *{title}*{year}'
    if tail: out+=f', {tail}'
    return out+'.', None
table=[]
for i,l in enumerate(lines):
    m=P.match(l)
    if not m: continue
    prefix, dash, sp, b, _ = m.groups()
    if dash=='-' and sp==' ': continue
    conv,_=convert(b)
    table.append((i+1, l, prefix+'\u2014'+conv))
print('targets:', len(table))
json.dump(table, open('/tmp/attr_table.json','w'))
with open('/tmp/attr_review.txt','w') as f:
    for ln,old,new in table: f.write(f'{ln}\n  OLD {old.strip()}\n  NEW {new.strip()}\n')
print('review file written')
