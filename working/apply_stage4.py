#!/usr/bin/env python3
"""Stage 4 application: DEEP_RULING_SUPPLEMENT Group C — diagram program (C1),
continuation audit (C2), Duffley addition (C3), and decisions C4, C5, C6, C9, C10
(C7 and C8 were discharged in Stage 2 and are recorded in the register).
Every replacement is count-asserted; any failure aborts before writing."""
import sys, hashlib

PATH = 'working/GAS-2.1-working.md'
text = open(PATH, encoding='utf-8').read()
failures = []

def lit(label, old, new):
    global text
    n = text.count(old)
    if n != 1:
        failures.append(f'{label}: literal count {n} (expected 1)')
        return
    text = text.replace(old, new, 1)

# ---------------- C2: continuation-audit re-heads ----------------
lit('C2-Goldman', '——, *Soldier in the Rain*. New York: Atheneum Publishers, 1960 (22, 83)',
    'Goldman, William, *Soldier in the Rain*. New York: Atheneum Publishers, 1960 (22, 83)')
lit('C2-Hemingway', '——, "Introduction," *Men at War: The Best War Stories of All Time*. New York: Crown Publishers, Inc., 1942 (37, 232)',
    'Hemingway, Ernest, "Introduction," *Men at War: The Best War Stories of All Time*. New York: Crown Publishers, Inc., 1942 (37, 232)')
lit('C2-Hersey', '——, *Here to Stay*. New York: Alfred A. Knopf, Inc. 1963 (65, 72, 94)',
    'Hersey, John, *Here to Stay*. New York: Alfred A. Knopf, Inc. 1963 (65, 72, 94)')
lit('C2-Huxley', '——, *Brave New World*. New York: Harper & Brothers, Publishers, 1946 (1932) (92)',
    'Huxley, Aldous, *Brave New World*. New York: Harper & Brothers, Publishers, 1946 (1932) (92)')
lit('C2-Wilder', '——, *The Eighth Day*. New York: Harper & Row, Publishers, Inc., 1967 (203, 232)',
    'Wilder, Thornton, *The Eighth Day*. New York: Harper & Row, Publishers, Inc., 1967 (203, 232)')

# ---------------- C4: Ch. 2 frequency claims ----------------
lit('C4-C2-14', 'At least as frequent are *be*-kernels whose third slot holds a **predicate adjective**, attributing a quality rather than a new name to the subject:',
    'Less frequent—though central to this book’s concerns—are *be*-kernels whose third slot holds a **predicate adjective**, attributing a quality rather than a new name to the subject. The count is LGSWE’s (§5.5.4.1): over 50% of the complements of the copular verb *be* are noun phrases. The scope caveat belongs with the figure: LGSWE counts all copular *be* tokens, where this book’s *be*-kernels are a pedagogical subset of them:')
lit('C4-C2-17', 'Like *be*, these verbs take either a noun phrase or (much more commonly) an adjective phrase in Slot 3:',
    'Like *be*, these verbs take either a noun phrase or an adjective phrase in Slot 3—the adjective phrase is the commoner of the two with these verbs, though the nearest speaking source, LGSWE §5.5.4.1, counts noun phrases as the majority complement of copular *be* itself:')
lit('C4-C2-26', 'Pure isolated transitive kernels appear somewhat less frequently in narrative punctuation than Type 1 or Type 3 clauses',
    'Pure isolated transitive kernels appear, in this book’s exhibits, somewhat less often in narrative punctuation than Type 1 or Type 3 clauses—an impression from the samples collected here, not a corpus count')
lit('C4-C2-33', '*ornamented* is a verb coined from a noun, describing static visual arrangement.',
    '*ornamented* is a verb describing static visual arrangement.')

# ---------------- C5: Ch. 11 frequency claim ----------------
lit('C5', 'The noun-phrase appositive is the most frequent and most versatile kind, so we begin with it.',
    'The noun-phrase appositive is, in this book’s exhibits, the most versatile kind, and the one this chapter begins with; no count of its frequency against the other kinds is offered, here or in print.')

# ---------------- C9: Ch. 7 unsupported theses ----------------
lit('C9-a', 'Across modern fiction—and even at the close of essays and nonfiction books—writers turn with striking frequency to **coordination** in their final paragraphs.',
    'Across the exhibits collected here—modern fiction, and the close of essays and nonfiction books—writers turn again and again to **coordination** in their final paragraphs; the claim is made of these exhibits, and no count across modern fiction is offered.')
lit('C9-b', 'Accomplished writers—essayists as well as novelists—use them sparingly, letting clear thought and simpler coordinators carry most of the transitions.',
    'The counsel of this chapter is to use them sparingly, letting clear thought and simpler coordinators carry most of the transitions; as a claim about accomplished writers’ practice it should be read as counsel, not census—LGSWE (§10.4) finds conjunctive adverbs well established in academic prose.')

# ---------------- C10: Ch. 9 opener statistics ----------------
lit('C10', 'nearly 7 per cent begin with a coordinating conjunction such as *and* or *but*.',
    'nearly 7 per cent begin with a coordinating conjunction such as *and* or *but*. The figures for what precedes the subject exclude those coordinator openers: a coordinator does not stand before the subject in the sense meant here, since it links the whole sentence to the sentence before it, and the components of the count cohere only on that understanding.')

if failures:
    print('ABORT — no file written. Failures:')
    for f in failures: print(' -', f)
    sys.exit(1)

# ---------------- Line-level diagram insertions (C1) + Duffley (C3) ----------------
lines = text.split('\n')
lfail = []

def find_line(label, substr):
    idx = [i for i, l in enumerate(lines) if substr in l]
    if len(idx) != 1:
        lfail.append(f'{label}: anchor lines {len(idx)} (expected 1)')
        return None
    return idx[0]

def insert_after(label, substr, block_lines):
    i = find_line(label, substr)
    if i is None: return
    lines[i+1:i+1] = [''] + block_lines

def insert_before(label, substr, block_lines):
    i = find_line(label, substr)
    if i is None: return
    lines[i:i] = block_lines + ['']

# A-E3 — Ch. 2 sorting table, BEFORE the "Beyond tautology" paragraph
insert_before('A-E3', "Beyond tautology, the *be*-pattern's productive work", [
    'The distinction the reversal test draws can be set out as a table (after CGEL Ch. 4 §5.5.1 and *A Student’s Introduction to English Grammar* Ch. 4 §4.4.3):',
    '',
    '|  | Classifying (CGEL: ascriptive) | Specificational (CGEL: specifying) |',
    '|---|---|---|',
    '| Example | *Mike was a loyal party member.* | *The best person for the job was Jane.* |',
    '| What the clause does | Ascribes a **property** to the subject | Gives the **value** of a variable: “the x who was best for the job was: Jane” |',
    '| Second noun phrase | Non-referential — names a property/class, not a second person | Referential — *Jane* is a person, identified |',
    '| Companion example | *What they gave me was useless.* (says what it was *like*) | *What they gave me was a fountain pen.* (says what it *was*) |',
    '| With other verbs | *Mike became / seemed a loyal party member.* | \\**The best person for the job became Jane.* |',
    '',
    'A true equation—both sides referential, the clause reversible without residue, as in a stipulative definition chain—is what this book calls **equative**, and **defining** is the house word for the chain itself. CGEL files most such cases under specifying; the reversal test, displayed next, is what separates them in practice.',
])

# A-E4 — Ch. 2 reversal test, flagship
insert_after('A-E4', 'Sorted by the test, the exhibits divide.', [
    'The test itself, in CGEL’s canonical form (Ch. 4 §5.5.2):',
    '',
    '```',
    'SPECIFYING — reversal keeps the structure S – be – subject complement,',
    '             but subject and complement change functions and roles:',
    '',
    '    variable as subject — value as complement',
    '        What he wants is peace and QUIET.',
    '    value as subject — variable as complement',
    '        Peace and QUIET is what he wants.',
    '    (the question forms prove the first noun phrase is the subject in both:',
    '        Is what he wants peace and quiet? / Is peace and quiet what he wants?)',
    '',
    'CLASSIFYING — no such reversal:',
    '',
    '    theme as subject — property as complement',
    '        What he wants is unobtainable.',
    '    *Unobtainable is what he wants.',
    '',
    'THE LOOKALIKE — reversal by inversion, not by re-alignment:',
    '',
    '    Her third novel was even better.   →   Even better was her third novel.',
    '    (her third novel is still the subject — cf. Even better WERE her next',
    '     two novels — and *Was even better her third novel? is impossible.',
    '     This is subject–verb inversion, Ch. 9, not a specifying reversal.)',
    '```',
    '',
    'One further test, for identity questions: *Who is he?* can only be specificational — *who* cannot ask about a property; properties are asked with *what … like*, *what*, or *how*.',
])

# A-E5 — Ch. 2 object or complement
insert_after('A-E5', 'Here, even in imperative mood (with the implied subject *you* omitted)', [
    'Four contrasts tell an object from a complement (after *A Student’s Introduction to English Grammar* Ch. 4 §§4.4–4.4.1):',
    '',
    '| Test | Object | Subject/object complement |',
    '|---|---|---|',
    '| Example | *Stacy found a good speaker.* (two people) | *Stacy was a good speaker.* (one person; the NP names a property) |',
    '| Can be an adjective phrase? | \\**He hired so anxious.* | *He became so anxious.* |',
    '| Can be a bare role noun? | \\**She knew treasurer.* | *She became treasurer.* |',
    '| Becomes subject of a passive? | *A friend of mine was insulted by Ed.* | \\**A friend of mine was become by Ed.* |',
    '| Nominative pronoun possible (formal)? | \\**She accused they.* | *It was they who started it.* (alongside everyday *It was them…*) |',
])

# A-E6 — Ch. 3 object properties
insert_after('A-E6', '## Noun Phrases in Basic Positions', [
    'An object can be told from an adjunct by five properties: an object (i) is licensed by the verb; (ii) is obligatory with some verbs; (iii) typically becomes the subject of the corresponding passive; (iv) can be a personal pronoun, in the accusative; (v) stands immediately after the verb, with nothing normally intervening. An adjunct fails the tests (after *A Student’s Introduction to English Grammar* Ch. 4 §4.3.1):',
    '',
    '```',
    'OBJECT:    Ed  told      the manager.     → The manager was told (by Ed). / Ed told him.',
    'ADJUNCT:   Ed  arrived   last week.       → *Last week was arrived (by Ed). / *Ed arrived it.',
    '           (and: Ed arrived unexpectedly last week — an adverb may intervene;',
    '            *Ed told unexpectedly the manager — it may not.)',
    '```',
])

# A-E9 — Ch. 4 verb paradigm (column head corrected to "Present")
insert_after('A-E9', 'A **finite verb** anchors a clause to tense or mood', [
    'The verb’s forms in one paradigm (after CGEL Ch. 3 §1.1):',
    '',
    '|  | Plain form | *-ing* form (gerund-participle) | Past participle | Preterite | Present |',
    '|---|---|---|---|---|---|',
    '| *take* | take | taking | taken | took | takes |',
    '| *want* | want | wanting | wanted | wanted | wants |',
    '| *hit* | hit | hitting | hit | hit | hits |',
    '| *can* (modal) | — | — | — | could | can |',
    '| *be* | be | being | been | was/were | am/is/are |',
    '',
    'The empty cells are the information: a modal has no secondary (non-finite) forms at all, which is why \\**I have could swim* and \\**to can swim* are impossible; and the shared shapes (*wanted* = preterite and past participle; *hit* = three forms in one) are one form doing several jobs, not several forms that happen to sound alike.',
])

# A-E12 — Ch. 12 conforming: split the Interrogative row of the existing table
i = find_line('A-E12-row', '| Interrogative | *Is the door open?*')
if i is not None:
    lines[i] = '| Closed interrogative | *Is the door open?*     | Asks a closed (yes/no) question             |\n| Open interrogative | *How wide is the door?* | Asks an open question                       |'
insert_after('A-E12-note', '| Exclamative   | *How wide the door is!*', [
    'Clause type is form; speech act is use, and the alignment in the third column is *characteristic*, not invariable: *Could you please open the door?* is closed-interrogative in form and a directive in use, and *Turn up late and you’ll be fired* is imperative in form and no directive at all—it means *if you turn up late…*. Interrogative is two types, closed and open, which behave differently under embedding (Chapter 8) and inversion (Chapter 9). (After *A Student’s Introduction to English Grammar* Ch. 10 §10.1.)',
])

# C-E09 then A-E18 — Ch. 13 §3, after the shared anchor paragraph
insert_after('CE09-AE18', 'That is one reason the passive cannot be assessed by counting auxiliaries alone.', [
    'The distribution behind this section’s advice, from Biber and his colleagues (*Longman Grammar of Spoken and Written English*, §6.4.1, Figure 6.7, printed p. 476):',
    '',
    '| Register | Finite passives per million words (c.) | Passives as a share of all finite verbs (c.) |',
    '|---|---|---|',
    '| Conversation | — | **2%** |',
    '| Fiction | — | between conversation and news |',
    '| News | **12,000** | **15%** |',
    '| Academic prose | **18,500** | **25%** |',
    '',
    'Two riders from the same findings: passives are *most common in the registers that have the fewest finite verbs overall*—the academic rate is a rate of compression, not of clause-making; and the *get*-passive is extremely rare everywhere, accounting for only c. 0.1% of verbs even in conversation, the register where it is at home.',
    '',
    'The same preference, stated as a checkable constraint (after *A Student’s Introduction to English Grammar* §16.2.3; compare Pullum’s formulation in this section):',
    '',
    '```',
    '    A storm damaged the roof.        The roof was damaged by a storm.   (both fine)',
    '',
    '    I bought a new guitar.           ?*A new guitar was bought by me.',
    '                                     (after “I’ve been shopping…”)',
    '',
    '    THE CONSTRAINT: in a passive, the subject must not be NEW information',
    '    while the by-phrase is OLD information. Old-before-new is the passive’s',
    '    whole discourse job; reverse it, and the passive sounds wrong even',
    '    though every word is grammatical.',
    '```',
])

# C-E10 — Ch. 13 §2 distribution tables, flagship
insert_after('C-E10', '## 2. Recognizing the different passive constructions', [
    'The taxonomy that follows has a distribution, and the distribution is part of the knowledge. Finite clauses, occurrences per million words (LGSWE, §11.3, Table 11.9, printed p. 939; numbers verified against the rendered page image):',
    '',
    '| Passive type | Conversation | Fiction | News | Academic prose |',
    '|---|---|---|---|---|',
    '| Short, with stative verb | 1,000 | 1,000 | 1,000 | 1,500 |',
    '| Short, with dynamic verb | 1,000 | 2,500 | 5,000 | 10,500 |',
    '| *Get*-passive | <250 | <250 | <250 | <250 |',
    '| Other copula passive | <250 | <250 | <250 | <250 |',
    '| Long (with *by*-phrase) | <250 | 500 | 1,500 | 1,500 |',
    '',
    'Non-finite passives, occurrences per million words:',
    '',
    '| Position | Conversation | Fiction | News | Academic prose |',
    '|---|---|---|---|---|',
    '| As postmodifier in a noun phrase — short | <250 | 1,000 | 1,500 | 3,500 |',
    '| As postmodifier in a noun phrase — long | <250 | 500 | 1,000 | 1,000 |',
    '| As verb complement — short | 1,000 | 500 | 500 | 500 |',
    '| As verb complement — long | <250 | <250 | <250 | <250 |',
    '| In other constructions — short | <250 | 500 | 1,000 | 500 |',
    '| In other constructions — long | <250 | <250 | <250 | <250 |',
    '',
    'Three facts in the tables discipline the chapter’s practical advice: the short dynamic passive is the whole story; the long passive is a small minority everywhere (at its commonest, in news and academic prose, roughly one finite passive in seven); and the passive’s second home is inside the noun phrase, where, in academic prose, short passive postmodifiers alone outnumber conversation’s finite passives of every kind.',
])

# A-E19 — Ch. 9 there display, after the Stage 2 split paragraph
insert_after('A-E19', 'Modern grammar (CGEL §§6.1, 6.3) keeps the two apart on exactly this test; this book follows it.', [
    'The constructions, displayed (after *A Student’s Introduction to English Grammar* Ch. 16 §16.4; the “extended existential” rows are subtypes of this book’s existential construction):',
    '',
    '| Kind | Example | Basic counterpart? |',
    '|---|---|---|',
    '| Bare existential | *There is a god.* / *There has been no news of them.* | **None** — \\**A god is*, \\**No news of them has been* |',
    '| Extended existential — locative | *There’s a snake in the grass.* | *A snake is in the grass.* |',
    '| Extended existential — temporal | *There’s another meeting this afternoon.* | *Another meeting is this afternoon.* |',
    '| Extended existential — predicative adjective | *There are still some seats available.* | *Some seats are still available.* (only temporary-state adjectives: *available, present, missing, wrong*… — \\**There are some politicians honest*) |',
    '| Extended existential — hollow infinitival | *There is poor old Albert to consider ___.* | **None** — \\**Poor old Albert is to consider* |',
    '| Presentational | *There remain many problems.* / *There emerged in Russia a desire…* | *Many problems remain.* — verb is not *be* but *remain, emerge, appear, follow…* |',
    '',
    'Preferences to note: indefinite displaced subjects favour the existential (*There are two holes in my sock* / \\**Two holes are in my sock*); definite ones favour the plain construction (*Your mother is here* / ?*There’s your mother here*)—unless the definite noun phrase is itself the news (*Well, there’s Professor Sachs, I suppose*).',
])

# A-E23 — Ch. 9 subjecthood matrix, flagship
insert_after('A-E23', 'nearly 7 per cent begin with a coordinating conjunction such as *and* or *but*.', [
    'Who is the subject here? The question has tests, and the tests can be tabulated (after CGEL Ch. 4 §3.2.1):',
    '',
    '```',
    '    (i) She took the others.   (ii) The others were taken by her.   (iii) The others she took.',
    '',
    '    Subject property          (i) she / others    (ii) her / others    (iii) she / others',
    '    ─────────────────────────────────────────────────────────────────────────────────────',
    '    Basic position (before VP)      ✓ / ✗              ✗ / ✓               ✓ / ✗',
    '    Nominative case if pronoun      ✓ / ✗              ✗ / ✓               ✓ / ✗',
    '    Verb agrees with it             ✓ / ✗              ✗ / ✓               ✓ / ✗',
    '    Follows auxiliary in inversion  ✓ / ✗              ✗ / ✓               ✓ / ✗',
    '    Pronoun in the tag              ✓ / ✗              ✗ / ✓               ✓ / ✗',
    '    Must be present                 ✓ / ✗              ✗ / ✓               ✓ / ✗',
    '```',
    '',
    'The companion result, in one sentence: in *It was obvious that he loved her* and *There are several options open to us*, the same matrix gives every ✓ to the dummy *it*/*there* and none to the clause or noun phrase that follows the verb—the dummy is the subject; the other element is displaced, not subject.',
])

# B-E19 + C6 naming — Ch. 15 thematic progressions
insert_after('B-E19-C6', 'The second passage is the most closely analyzed short text in American prose', [
    'The shapes these chains take have names in the literature. They are Daneš’s **thematic progressions**: in the **linear progression** (Quirk’s crescendo figure, §19.12, draws each clause as a left-pointing triangle—theme at the point, rheme widening to the base), each sentence’s rheme returns as the next sentence’s theme; in the **constant-theme progression**, one theme carries a succession of new rhemes. Williams’s name for the constant-theme pattern, in *Style: Lessons in Clarity and Grace*, is the **topic string**: the chain of topics a reader follows through a passage, whose steadiness this chapter’s exhibits keep displaying. A third shape, **rhematic connection** (Quirk §19.14), leaves the themes unrelated and parallels the rhemes: *Caroline arrived on TUESDAY and Roger finished the thesis on FRIDAY.*',
    '',
    '```',
    'Linear (thematic) progression:   A—B,  B—C,  C—D',
    '   “…a high-stakes battle. The conflict occurs across… ocean… Their cargo is',
    '    ultimately intended for sale…”        (Reiss: each new item becomes the next given)',
    'Constant-theme progression:      A—B,  A—C,  A—D',
    '   “A weasel is wild. … He sleeps in his underground den… Sometimes he lives in',
    '    his den for two days… Outside, he stalks rabbits…”   (Dillard: one theme, new rhemes)',
    '```',
])

# C-E13 — Ch. 8 relatives by register (Conversation share cell deleted per second pass)
insert_after('C-E13', 'A long relative clause beginning with *that* suspends the main point of the next sample:', [
    'Where the two kinds actually live (LGSWE, §8.5.1, Figure 8.11 and Corpus Findings, printed p. 603; numbers verified against the rendered page image):',
    '',
    '| Register | Relative clauses per million words (c., thousands of noun phrases) | Of which non-restrictive |',
    '|---|---|---|',
    '| Conversation | 3.8 | — (the source does not separate the two kinds in conversation) |',
    '| Fiction | 11.5 | c. 15% |',
    '| News | 13.0 | c. 30% |',
    '| Academic prose | 10.3 | c. 15% |',
    '',
    'Two facts a stylist can use: relatives of either kind are three times commoner in any written register than in conversation; and the non-restrictive relative—this book’s free-modifier workhorse in Chapter 10—reaches its highest *share* not in literary prose but in news, where it tacks on newsworthy-but-incidental information.',
])

# C-E14 — Ch. 6 PP vs relative, after the rebuilt stranding table
insert_after('C-E14', 'the passive is the one construction in the table that strictly requires the stranding', [
    'A companion count belongs with this chapter’s argument. As postmodifier of a noun, the prepositional phrase does the relative clause’s work, by a ratio of hundreds to one (LGSWE, §8.9.2, Corpus Findings, printed p. 637; numbers verified against the rendered page image):',
    '',
    '| Construction, as postmodifier of a noun | Frequency |',
    '|---|---|',
    '| Prepositional phrase (in academic prose) | c. **68,000** per million words |',
    '| Full relative clause whose verb is *have*, or *be* + a preposition (*the man who was in the room; the house that has a garden*) | **fewer than 100** per million words — in **every** register |',
    '',
    'The full relative is nevertheless chosen, predictably, when: the meaning is non-restrictive (the *which was at the other end of the lane* type); the postmodifier has been separated from its head noun, where a bare prepositional phrase would invite misparsing; or a past-tense form is crucial to the intended meaning.',
])

# B-E3 RE-SET — Quirk Table 17.114 in Ch. 3 (from the page image)
insert_after('B-E3', '## The Long Noun Phrase with Bound Modifiers', [
    'Quirk’s zone table (Table 17.114, printed p. 1340; transcribed from the page image) refines the premodifier slot into four zones—precentral, central, postcentral, prehead—behind the determinative:',
    '',
    '| Determinative | Zone I: Precentral | Zone II: Central | Zone III: Postcentral | Zone IV: Prehead | Head |',
    '|---|---|---|---|---|---|',
    '| — | — | — | — | — | attractions |',
    '| — | — | — | — | tourist | attractions |',
    '| — | — | — | — | London tourist | attractions |',
    '| — | — | splendid | — | African tourist | attractions |',
    '| our | numerous | splendid | — | African tourist | attractions |',
    '| all this | — | — | costly | social | security |',
    '| a | certain | — | grey | church | tower |',
    '| these | — | — | crumbling grey | Gothic church | towers |',
    '| some | — | intricate | old interlocking | Chinese | designs |',
    '| all the | — | small | carved | Chinese jade | idols |',
    '| both the | major | — | — | Danish political | parties |',
    '',
    'Read row-wise, the eleven printed noun phrases run: *attractions; tourist attractions; London tourist attractions; splendid African tourist attractions; our numerous splendid African tourist attractions; all this costly social security; a certain grey church tower; these crumbling grey Gothic church towers; some intricate old interlocking Chinese designs; all the small carved Chinese jade idols; both the major Danish political parties.*',
])
insert_after('B-E3-xref', 'Adjectives, however, are the primary vehicle for catalogs, and their punctuation governs their tempo:', [
    'The order in which stacked adjectives fall is set out in Chapter 3’s zone table (Quirk’s Table 17.114), at “The Long Noun Phrase with Bound Modifiers.”',
])

# D-E5 RE-SET — Attridge notation + the chapter's own Pope lines
insert_after('D-E5', 'once we know the sense, we project it onto the sound.', [
    'Attridge’s notation (*The Rhythms of English Poetry*, Ch. 4) makes the identity of form visible. Beats (B) are always separated by offbeats: a single offbeat is o, a double offbeat ǒ, a triple offbeat carries a doubled caron, and an offbeat implied but not realized is ô; a beat with no syllable to carry it is a virtual beat, [B]. Scanned in that notation, the two Alexandrines Pope sets against each other have the same form—twelve syllables, six beats each:',
    '',
    '```',
    'Flies o’er th’ un-bend-ing corn, and skims a-long the main.',
    ' B    o     B     o    o    B      o    B     o    B     o   B',
    '',
    'That, like a wound-ed snake, drags its slow length a-long.',
    ' o    B    o   B    o    B   ô   B    o    B    ǒ     B',
    '```',
    '',
    'The wounded-snake scansion is constructed for this book on Attridge’s stated rules—the implied offbeat ô stands between the adjacent beats on *snake* and *drags*, and *length a-* is a double offbeat before the final beat; it is not Attridge’s own scansion of the line. The heard slowness and speed are projected from the sense, exactly as Johnson said.',
])

# D-E1 — Ch. 16 two routes to foregrounding, flagship
insert_after('D-E1', 'while the words and context determine what that possibility becomes.', [
    'A passage can be made prominent in exactly two ways. It can break a pattern, or it can impose one (Leech and Short, *Style in Fiction*, §§1.4, 2.3–2.6, 4.6):',
    '',
    '| Route | What the writer does | The norm it works against | Chapters where this book studies it |',
    '|---|---|---|---|',
    '| **Deviation** | Departs from what the reader has been led to expect | The language at large; the conventions of the kind of writing; or—sharpest of all—the pattern this very text has set up so far (*internal deviation*) | 8, 9, 10, 12, 16 |',
    '| **Parallelism** | Repeats a structure beyond what the message requires, so that the repetition itself becomes noticeable | The ordinary run of varied, unpatterned prose | 7, 14, 15, 16 |',
    '',
    'Neither route works alone in the void. Deviation needs a norm to deviate from, and a text that deviates everywhere has none; parallelism needs unpatterned ground to stand out against, and a text that patterns everything patterns nothing. What a reader feels as a passage’s *prominence* is the product of the two together, and prominence is still not the effect itself: the analyst’s question is always the further one—what does this prominence *do* here?',
])

# C3 — Duffley addition, before the MacLeish paragraph
insert_before('C3-Duffley', 'MacLeish’s sequence similarly shows how infinitives can convey different relations in a few sentences:', [
    'One question the form itself raises is whether *to* means anything, or is only a marker. The specialist study of the infinitive on this book’s shelf, Patrick Duffley’s *The English Infinitive*, argues that *to* keeps a stable potential meaning of its own, abstracted from the preposition’s spatial sense of movement towards a point: *to* evokes a movement in time from a **before-position** to the point at which the event begins—the event is presented as an **after-position**, something not yet realized at the position from which it is viewed. The bare infinitive names the event that defines the movement’s end-point. Duffley’s diagram of the postulate (Ch. 5, read from the page image) is:',
    '',
    '```',
    'BEFORE-                          |  AFTER-',
    'POSITION    - - - - - - - -  to  |  POSITION',
    '                         ————————►|',
    '```',
    '',
    'Stated so, the meaning explains two uses this chapter has already met. A **purpose** infinitive (*to forge in the smithy of my soul*) names an event that lies ahead of the going, unrealized at the moment of departure—which is why the purpose construction feels prospective rather than accomplished. And in the idiom **have yet to** (*I have yet to hear myself defined*), the event is explicitly still on the far side of the present position: *have yet to hear* says the hearing has not happened, and Duffley’s before/after scheme is exactly the shape of that meaning. The contrast with the bare infinitive after modals follows too: *can go* presents the event as coincident potentiality, with no before-position evoked, because there is no *to* to evoke one.',
    '',
    'This is a meaning the form *makes available*, not a rule that overrides function: what an infinitive does in a sentence still comes from its place in the sentence. But a writer choosing between *to*-forms and other forms is choosing, among other things, whether the event is to be felt as in prospect or as in hand.',
])

if lfail:
    print('ABORT — no file written. Line-op failures:')
    for f in lfail: print(' -', f)
    sys.exit(1)

out = '\n'.join(lines)
open(PATH, 'w', encoding='utf-8').write(out)
print('Stage 4 applied. New size:', len(out.encode('utf-8')), 'SHA-256:', hashlib.sha256(out.encode('utf-8')).hexdigest())
