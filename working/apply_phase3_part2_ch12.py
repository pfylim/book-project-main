import re
D=open('research/ch12-completion-draft.md',encoding='utf-8').read()
# split into blocks
parts=re.split(r'\n## Block (\d+)', D)
blocks={}
for i in range(1,len(parts),2):
    blocks[int(parts[i])]=parts[i+1]
def clean(txt):
    out=[]
    for line in txt.splitlines():
        s=line.strip()
        if s.startswith('**Anchor**'): continue
        if s=='---': continue
        if s.startswith('[') and s.endswith(']') and len(s)>1: continue  # whole-line editorial bracket
        if s.startswith('[New editorial prose'):
            line=line.split(':]',1)[1].strip()
            out.append(line); continue
        out.append(line)
    # trim leading/trailing blanks
    while out and not out[0].strip(): out.pop(0)
    while out and not out[-1].strip(): out.pop()
    return '\n'.join(out)
B={n:clean(t) for n,t in blocks.items()}
# Wright: print truncates with ellipses (printed p.183, verified)
assert 'You will find that.' in B[7]
B[7]=B[7].replace('add unwholesome subways. You will find that.','add unwholesome subways. You will find that. . . .')
# Lockridge footnote (printed p.185, verified): add after its attribution line
anchor_lr='>\u2014Ross Lockridge, Jr., *Raintree County*, p. 970.'
if anchor_lr not in B[7]:
    # attribution may not be blockquoted in draft; find the line
    lines=B[7].splitlines()
    idx=[i for i,l in enumerate(lines) if 'Ross Lockridge' in l]
    assert idx, 'Lockridge attribution not found'
    lines.insert(idx[0]+1,'\n\u00b9 And so on through twenty-seven more imperatives on the same page.\u2014Editor')
    B[7]='\n'.join(lines)
else:
    B[7]=B[7].replace(anchor_lr, anchor_lr+'\n\n\u00b9 And so on through twenty-seven more imperatives on the same page.\u2014Editor')
W='working/GAS-2.1-working.md'
t=open(W,encoding='utf-8').read()
def insert_after(anchor, block, label):
    global t
    c=t.count(anchor); assert c==1, f'{label}: anchor count {c}'
    i=t.index(anchor)
    # anchor may be mid-paragraph: find end of that line
    j=t.index('\n', i)
    t=t[:j+1]+'\n'+block+'\n'+t[j+1:]
    print(label,'inserted', len(block.splitlines()),'lines')
insert_after('That is not a reason to avoid questions. It is a reason to notice what a sequence of them is doing.', B[1], 'Block 1')
insert_after('The questions create movement because each advances the thought; question marks alone would not do so.', B[2]+'\n\n'+B[3], 'Blocks 2+3')
insert_after('It can be a deliberate way of organizing an argument.', B[4], 'Block 4')
insert_after('Their effect depends on whether the passage develops the issues it raises.', B[5], 'Block 5')
insert_after('make clear that the speaker is not neutrally seeking information.', B[6], 'Block 6')
insert_after('The same form can sound considerate, neutral, or peremptory according to the relationship between speaker and listener and the situation in which it is used.', B[7], 'Block 7')
insert_after('If the repeated form added nothing, it would risk becoming a mere drumbeat.', B[8], 'Block 8')
insert_after('The relevant question is not how many exclamation marks a genre permits, but what the pattern makes readers hear.', B[9], 'Block 9')
open(W,'w',encoding='utf-8').write(t)
print('Ch.12 insertions applied')
