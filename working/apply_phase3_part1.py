# Phase 3, Part 1 — scripted items from PHASE3_FIX_LIST.md. Count-asserted.
import sys
P='working/GAS-2.1-working.md'
t=open(P,encoding='utf-8').read()
n=[0]
def rep(old,new,cnt=1):
    c=t.count(old); assert c==cnt, f'COUNT {c} != {cnt} for: {old[:70]!r}'
    n[0]+=1; return t.replace(old,new)
# A1 heading
t=rep('### Tautology and Equative Renaming','### Tautology and the *Be* Relations')
# A2 passage (span replace, exhibits verbatim)
lines=t.split('\n')
si=next(i for i,l in enumerate(lines) if l.startswith('Far more productive is the **equative clause**'))
ei=next(i for i,l in enumerate(lines) if 'austere contract with the reader.' in l)
ex0=next(i for i,l in enumerate(lines) if l.startswith('> Work was his life.'))
ex1=next(i for i,l in enumerate(lines) if 'James A. Michener, The Source, opening line' in l)
exhibits=lines[ex0:ex1+1]
P1=("Beyond tautology, the *be*-pattern's productive work is done by clauses that classify their subject, "
"specify it, or\u2014rarest of all\u2014equate with it. The three relations share a frame and differ in logic, "
"and a single test separates them: reversal. A **classifying** clause assigns the subject to a class; reverse "
"it and the claim changes or collapses\u2014*Harm is the norm* does not survive as *The norm is harm*. A "
"**specificational** clause answers a question the context has already posed\u2014*What had the child been to "
"the man?*\u2014by supplying the value that completes it; it reverses with the identification intact and only "
"the emphasis moved. An **equative** clause, the limiting case, joins two expressions for one and the same "
"referent, as the tautologies above do trivially; it reverses freely, because there is only one thing on both "
"sides of the verb.")
P2=("Sorted by the test, the exhibits divide. *Work was his life*, *Harm is the norm*, and *This is a novel* "
"classify: each assigns its subject to a class, and none reverses into the same claim. *The child had been "
"father to the man* specifies: it completes the open question, and its reversal keeps the identification while "
"moving its weight. Beerbohm's *I am no thaumaturgist* classifies by denial\u2014it refuses membership in a "
"class rather than equating two names for one man.")
P3=("Each example demonstrates how a minimal frame amplifies diction. In Nabokov's *Harm is the norm*, the "
"copula locks two grim monosyllables into a cold acoustic chime. Beerbohm's negative classifying clause uses "
"the plainest possible syntax to throw comic light on its exotic closing noun (*wonder-worker*), while "
"Michener's blunt three-word opening serves as an austere contract with the reader.")
newspan=[P1,'']+exhibits+['',P2,'',P3]
lines[si:ei+1]=newspan; t='\n'.join(lines); n[0]+=1
# A3, A4
t=rep('**Fronted contrast \u2192 Type 1 equation \u2192 Type 4 definition:**','**Fronted contrast \u2192 Type 1 classification \u2192 Type 4 definition:**')
t=rep('an *equative* Type 1 closer (*It is a miracle*) after a twenty-eight-word infinitive exclamation','a *classifying* Type 1 closer (*It is a miracle*) after a forty-three-word infinitive exclamation')
# B1 bridge note
anchor='With this grammar clear, we can inspect each of the four patterns in the hands of skilled writers.'
t=rep(anchor, anchor+'\n\nA reader coming from the companion exercises volume will find the same facts grouped differently: six patterns there, four Types here, the fourth divided into three sub-patterns (4a, 4b, 4c) that correspond to the exercises volume\u2019s Patterns 4, 5 and 6. The grouping here is the coarser one; the doctrine is the same.')
# C1 Seright note
anchor2='2. **Appositive adjectives and related adjectivals**, which usually fail it but behave like appositives in their detachment and their descriptive work.'
note=('> **A note on the width of this chapter\u2019s term.** The broad use above is this book\u2019s stated position, here as in the companion exercises volume. Its working boundary is the two-group structure just described: structures that pass Seright\u2019s substitution test, and detached adjectivals that fail it but do the same renaming and descriptive work. The strictest modern treatment (Huddleston and Pullum) narrows *apposition* further, to noun-phrase pairs whose substitution preserves not only grammaticality but the sentence\u2019s whole truth; that strict core sits inside this chapter\u2019s first group. A reader who meets the narrower term elsewhere should know the difference is one of width, deliberately chosen, not of error.')
t=rep(anchor2, anchor2+'\n\n'+note)
# D1 ditransitive (insert before heading)
t=rep('### Comparing meanings carefully','A ditransitive verb yields two passives, and both belong in a writer\u2019s ear. From *They gave Mary the book*, English promotes either object: the recipient (*Mary was given the book*) or the thing given (*The book was given to Mary*). The recipient passive, sometimes mistaken for an error because its active counterpart keeps a different order, is fully standard and centuries old; the choice between the two is a choice of what the sentence is about.\n\n### Comparing meanings carefully')
# D2 middles (insert before section 3)
mid=('### Not a passive: the middle\n\nOne construction is regularly mistaken for a passive, and it belongs in this survey precisely so that it is not. In *This bread cuts easily*, *The book reads well*, *The car handles beautifully*, the subject is the patient\u2014the bread is cut, the book is read\u2014yet the verb is active in form, no agent is expressed, and none can be added: *cuts easily by anyone* is impossible. These are **middles**. The clause credits the subject with the property that makes the event go as it does: the bread\u2019s texture, the book\u2019s prose, the car\u2019s steering. Where the passive backgrounds an agent who exists, the middle sets the agent aside as irrelevant; what matters is the thing. A writer who chooses *reads well* over *is read with pleasure* is making a claim about the book, not about its readers.\n\n')
t=rep('## 3. Discourse: what the passive lets a reader follow', mid+'## 3. Discourse: what the passive lets a reader follow')
# E ledger
t=rep('turns spoken words into solid substance in four syllables','turns spoken words into solid substance in five syllables')
t=rep('to sketch an entire neighborhood street in eleven words','to sketch an entire neighborhood street in nine words')
t=rep('Robert Graves\u2019s *Man Does, Woman Is* pits a three-letter intransitive against a two-letter *be*-kernel to suggest, in four monosyllables, a stark opposition','Robert Graves\u2019s *Man Does, Woman Is* pits a four-letter intransitive against a two-letter *be*-kernel to suggest, in five syllables\u2014three of them monosyllables\u2014a stark opposition')
t=rep('cuts cleanly across a thirty-four-word indictment','cuts cleanly across a forty-one-word indictment')
t=rep('This forty-six-word sentence contains','This forty-nine-word sentence contains')
t=rep('cuts twenty words without','cuts twenty-four words without')
t=rep('amid sixty words of setting','amid forty-odd words of setting')
t=rep('Chapter 5 addresses **prepositions** and prepositional glut','Chapter 5 takes up **adjectives and adverbs**; Chapter 6 addresses **prepositions** and prepositional glut')
t=rep('in less than a quarter of them (24.47 per cent)','in less than a quarter of them')
t=rep('Counts from a single essay by D. H. Lawrence show the usual proportions.','Counts from a single essay by D. H. Lawrence show broadly the usual proportions\u2014though he opens with a coordinating conjunction far oftener than the norm: 80 of his 439 sentences, over 18 per cent.')
t=rep('produces three subject\u2013auxiliary inversions','produces three inversions\u2014two of them subject\u2013verb inversions of the copula, one a subject\u2013auxiliary inversion')
t=rep('withholds its main clause through more than a dozen *when* clauses','withholds its main clause through ten *when* clauses')
t=rep('accumulate for more than a dozen units','accumulate for ten units')
t=rep("Fitzgerald's three-word base takes a noun cluster","Fitzgerald's four-word base takes a noun cluster")
t=rep('in nine words moving from the literal','in ten words moving from the literal')
t=rep('must traverse nearly fifty words of left-branching suspense','must traverse sixty-four words of left-branching suspense')
t=rep('drives five predicates across ninety words','drives five predicates across seventy-four words')
t=rep('a subsidiary list of nine items','a subsidiary list of eight items')
t=rep('*dedicated* (\u00d76)','*dedicated* (\u00d74 as a form; the lemma *dedicate* \u00d76)')
t=rep('After eight energetic verbs, *said* is a deliberate anticlimax','After seven energetic verbs, *said* is a deliberate anticlimax')
t=rep('the subject *so much* begins the sentence','the sentence opens with *Never*, its subject *so much* postponed behind the verb')
t=rep('Observe how five writers harness concluding coordination','Observe how four writers harness concluding coordination')
t=rep('Through ten *and*s, David performs','Through nine *and*s, David performs')
# X cross-references
t=rep('The next chapter develops that question by examining cohesion across larger stretches of prose.','Chapter 15 develops that question by examining cohesion across larger stretches of prose.')
t=rep('parallelism shades into what the next chapter calls **syntactic symbolism**','parallelism shades into what Chapter 16 calls **syntactic symbolism**')
t=rep('The right-branching, or cumulative, sentence (Chapter 8) states','The right-branching, or cumulative, sentence (Chapter 10) states')
t=rep('the sentence openers discussed in Chapter 8','the sentence openers discussed in Chapter 9')
# G fold-ins
t=rep('Three constructions require the stranded preposition:','Three constructions strand the preposition; of the three, only the passive strictly requires the stranding:')
there=('A distinction is worth drawing here, because the same word does two jobs. The sentences above are **existential**: *there* is a dummy, the verb is *be*, and the clause asserts that something exists. The Tolkien sentence below is **presentational**: *there* keeps a trace of its locative force, the verb is one of existing or appearing in a place, and the clause does not merely assert a hobbit but sets him on the scene. Modern grammar (CGEL \u00a76.3) keeps the two apart; this book follows it.\n\n')
t=rep('> In a hole in the ground *there lived a hobbit*.', there+'> In a hole in the ground *there lived a hobbit*.')
t=rep('by convention, a free participial phrase attaches to the grammatical subject of its clause','the reader recovers the clause\u2019s subject as the participle\u2019s understood subject\u2014an act of recovery, not a mechanical convention')
t=rep('In all these the left branches are, grammatically, *sentence modifiers*: they qualify the whole base clause and do not need a particular noun to lean on.','In most of these the left branches are, grammatically, *sentence modifiers*: they qualify the whole base clause and do not need a particular noun to lean on. A participial branch is the standing exception: it leans on the noun its understood subject names, as the Babbitt sentence earlier in this section shows, and its rule is the recovery rule of the dangling discussion, not this one.')
t=rep('The first example below is an *it*-inversion','The first example below is an *it*-extraposition')
t=rep('Placing *criticism* first gives it great prominence, but strictly speaking this is inversion, not chiasmus.','Placing *criticism* first gives it great prominence. Strictly speaking this is fronting, not inversion\u2014no element has exchanged places with the subject\u2014and not chiasmus, since nothing in it is mirrored.')
t=rep('## Three Levels: Parallelism, Balance, Rhythm','The figures this chapter adds to the grammatical account\u2014epistrophe, anadiplosis, chiasmus, the tricolon\u2014are drawn from rhetorical and literary scholarship, not from the reference grammars, and are used in their traditional literary senses.\n\n## Three Levels: Parallelism, Balance, Rhythm')
t=rep('## 1. What a syntactic symbol is','A note on this chapter\u2019s basis: its central notion, *iconicity*, comes from rhetorical and literary scholarship\u2014from Peirce\u2019s account of the icon and Haiman\u2019s development of it\u2014not from the reference grammars, which do not treat the subject. It is stated on that basis throughout.\n\n## 1. What a syntactic symbol is')
t=rep('since their morphology is identical.','since their morphology is identical. The section headings below keep the traditional names as labels for functions, not as claims about distinct forms.')
open(P,'w',encoding='utf-8').write(t)
print('Part 1 replacements applied:',n[0])
