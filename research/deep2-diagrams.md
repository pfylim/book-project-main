# Deep Second Pass — Diagram Census, Non-Flagship Emulations

Reports only. No book or control file was edited. The five flagships
(A-E4, A-E23, B-E19, C-E10, D-E1) and the two discrepancy claims at the
head of the consolidated census are excluded throughout, per the brief.

---

## 1. Count verification — the census's arithmetic is WRONG: 78 emulations, not 74

Emulation headings were counted mechanically in each part file
(`### E…` headings in the emulations section) and in Part II of the
consolidated census:

| Group | Part file | Consolidated, Part II | IDs |
|---|---|---|---|
| A | 28 | 28 | E1–E28, complete, no gaps |
| B | 23 | 23 | E1–E23, complete, no gaps |
| C | **18** | **18** | E-02, E-04, E-05, E-06, E-07, E-08, E-09, E-10, E-12, E-13, E-14, E-17, E-19, E-21, E-22, E-23, E-24, E-25 |
| D | 9 | 9 | E1–E9, complete, no gaps |
| **Total** | **78** | **78** | |

**The part files and the consolidated census agree exactly** — same IDs,
same count, and (checked block by block) the same emulation text; the
only textual differences are that each part file's last emulation block
runs on into its own reject list, which the consolidated file carries
separately as Part III. There is no missing or extra emulation.

**The error is in the consolidated census's own summary line**
(diagram-census.md, "Combined tallies"):

> "Emulations written: 28 (A) + 23 (B) + 14 (C) + 9 (D) = **74**"

The C figure is wrong. Group C's own tally line (diagram-census-C.md,
§1) reads "ADOPT 4 … ADAPT 14 … 4 + 14 + 8 = 26 ✓" — i.e. 18 C displays
were adopted/adapted, and the C part file duly writes 18 emulations,
one per ADOPT/ADAPT item (C has no combining). The consolidated line
appears to have taken C's **ADAPT count (14)** in place of its
**emulation count (18)**. Correct line: 28 + 23 + 18 + 9 = **78**.

Everything else in the combined tallies checks out: censused
42 + 54 + 26 + 36 = 158 ✓; ADOPT 17, ADAPT 78, REJECT 63, summing to
158 ✓; each group's ADOPT + ADAPT + REJECT equals its censused total ✓.
(Note the coincidence that probably invited the slip: the ADAPT total
is also 78 — but that is a count of source displays, not emulations;
95 ADOPT/ADAPT source displays are folded into 78 emulations.)

**Count verdict: the census contains 78 emulations, not 74. Any
downstream document quoting "74" (or the per-group "14 (C)") should be
corrected to 78 (18 for C).**

---

## 2. Fidelity sample — 15 non-flagship emulations

Structured sample: A-E2, A-E9, A-E10, A-E17 · B-E3, B-E6, B-E13, B-E15 ·
C-E09, C-E13, C-E17, C-E19 · D-E5, D-E7, D-E9. Every LGSWE and Quirk
table/figure in the sample was read from a rendered PDF page image,
not the OCR layer.

### A-E2 — Canonical patterns as a two-way grid (CGEL Ch. 4 §1.1 [9], p. 218)
**Verdict: FAITHFUL.**
CGEL [9] (text layer, unambiguous): ordinary row *I left. (S–P)* /
*I took the car. (S–P–O)* / *I gave Jo a key. (S–P–O–O)*; complex row
*I got better. (S–P–PC)* / *I kept it hot. (S–P–O–PC)*, ditransitive cell
empty. The emulation transposes the grid (objects as rows), reproduces
all five examples and formulas exactly, leaves exactly the three
impossible cells empty, and discloses in its own parenthesis that the
*be*/linking split in the complex-intransitive cell is the house's
six-pattern subdivision, not CGEL's. No distortion.
*Placement:* Ch. 2, after Table 1 "The Four Canonical Kernel Patterns"
(working copy l. 385 ff.) — the table exists, is a one-dimensional list,
and no grid form exists anywhere in Ch. 2. ✓ Not a duplication.

### A-E9 — The verb's forms in one paradigm (CGEL Ch. 3 §1.1 [1]–[3], pp. 74–75)
**Verdict: FAITHFUL-WITH-CORRECTION.**
All forms check against CGEL [1]–[3]: *take/want/hit* rows exact;
*can* has only primary forms (preterite *could*, present *can*, all
secondary cells empty — CGEL [2] and the text "*I have could swim since
I was three"); *be* secondary forms *be/being/been*, preterite
*was/were*. **Correction:** the last column is headed "Present
(3rd sg.)", which is wrong for two of its five rows — *can* is a single
present form for all persons (CGEL says so explicitly), and the *be*
cell prints *am/is/are*, i.e. all persons. Head the column "Present"
and the table is exact.
*Placement:* Ch. 4 opening, before "The Present Participle" (l. 1836).
Verified: Ch. 4 (ll. 1806–2153) contains **no markdown table at all** —
the emulation's claim "Ch. 4 currently has no table of any kind" is
true. ✓

### A-E10 — The NICE tests (CGEL Ch. 3 §2.1, pp. 92–101)
**Verdict: FAITHFUL.**
CGEL [3] sets the four constructions against auxiliary *have* vs
lexical *see* (*He has not seen it* / \**He saw not it*; *Has he seen
it?* / \**Saw he it?*; code *I have too* / \**I saw too*; emphasis
*he HAS seen it* / \**he SAW it*), with *do*-insertion as the repair.
The emulation substitutes *be/read* examples; every substituted pair
is a correct instance of the same contrast, including the hedged code
cell ("*…and he read too* (in this sense)"). Dropping the semi-modal
edge cases is disclosed in the rationale. House terms unaffected.
*Placement:* Ch. 4, at "The Infinitive" (l. 2022) — section exists;
no NICE or auxiliary test appears anywhere in the book. ✓

### A-E17 — The passive family at its edges (CGEL Ch. 14 §2.3; SI §16.2.7–16.3)
**Verdict: FAITHFUL-WITH-CORRECTION** (content sound; pinpoint and
placement need corrections).
Content, item by item, verified: (b) SI [16]–[17] — *The matter is
being looked into*, *We were taken advantage of*, \**Some old letters
were come across*, *This bed has been slept in* vs \**…slept near*,
with SI's "significant EFFECT … or significant PROPERTY" condition
rendered accurately. (c) SI [18] — all three pairs exact, incl.
\**Several shots got heard*; *get* informal, involved/affected
implication, and *do*-support all in SI's text. (d) SI [21]–[22] —
*Her phone was broken* event/state continuations and the
*looked broken / stayed married* test are SI's own. (a) CGEL [16] —
*The house needs painting / to be painted* exact, and the
concealed-vs-hollow distinction is CGEL's [18]–[20].
**Corrections:** (i) the intervening-NP example *He needs his hair
cutting* is not in §2.3 (pp. 1199 ff.) — it is CGEL Ch. 14 §3.2.3,
p. 1206; the pinpoint should cite both. (ii) The "Not this" hollow
example, *The house needs someone painting it*, is invented; CGEL's
hollow exemplar is *The article is worth reading*. The invented
sentence is grammatical and does contrast, but it should not ride
under CGEL's pinpoint unmarked.
*Placement — PARTIAL DUPLICATION, contrary to the rationale's
framing:* Ch. 13 §2 exists (l. 6088) with all four named subsections,
and the book already states much of this content in prose: the
concealed passive is named with the *needs to be washed* paraphrase
("A less familiar passive form"); the prepositional-passive
subsection already gives Pullum's **state-affecting condition** with
the very same *This bed has been slept in* example — so (b)'s
unspecified half duplicates, and the rationale's claim that the
affectedness condition is what the display "adds" is wrong; the
*get*-subsection already states informality and the affected/involved
implication; the participial-adjective subsection already gives the
event/state ambiguity with a *seem* test (*The door seemed locked*).
What is genuinely new: the specified-preposition examples and the
\**come across* restriction, the *got heard* minimal pair and
*do*-support fact, the hollow-active contrast, and SI's
*look/stay* examples. Adopt as a consolidation of §2, not as the
gap-fill the rationale describes.

### B-E3 — Premodifier zones (Quirk Table 17.114, §17.114, p. 1340)
**Verdict: DISTORTED.**
Read from the rendered page image (Quirk PDF p. 1352). Quirk's table
has ten clean rows; the emulation's five rows conflate them and
mis-zone individual items:
- Source row: determinative *our* · Zone I *numerous* · Zone II
  *splendid* · Zone IV *African tourist* · head *attractions*. The
  emulation prints determinative "all these" over this row's items and
  makes the head "tourist attractions" (source: *tourist* is prehead,
  head is *attractions* alone).
- The *London tourist attractions* row (no determinative, no Zone II
  item) is merged with the *splendid* row above it.
- *a certain* belongs to the row *a · certain · grey · church ·
  tower*; the emulation puts it in the row with *costly / social /
  security*, whose determinative is *all this*, not *this*. The
  *grey church tower* and *crumbling grey Gothic church towers* rows
  disappear entirely.
- Source: *some · intricate (II) · old interlocking (III, both words)
  · Chinese · designs*. Emulation: determinative "some the",
  *old* alone in Zone III, *interlocking* demoted to a parenthesis.
- Source: *both the · major (Zone I, precentral) · Danish political
  (Zone IV) · parties*. Emulation: *major* sits in the Zone II
  (central) column, and *political* is attached to the head
  ("political parties") instead of the prehead.
As printed, a reader row-wise reconstructs noun phrases Quirk never
printed (*all these numerous splendid African tourist attractions*;
*this a certain costly social security*) and learns two wrong zone
assignments. The display must be re-set from the page image before
any use.
*Placement:* Ch. 3, "The Long Noun Phrase with Bound Modifiers"
(l. 1660) exists, and the chapter's NP slot table (Determiner |
Premodifiers | Head | Postmodifiers) exists earlier in Ch. 3 — the
zone refinement is genuinely absent. ✓ (placement sound; content is
the problem).

### B-E6 — Verb-string formula + finiteness scale (UEG Ch. 4; Quirk §3.52)
**Verdict: FAITHFUL-WITH-CORRECTION.**
The formula half is exact: UEG's verb-expansion rule is
"VP = T (M) (have + -en) (be + -ing) MV", tense carried by the first
word — the emulation's rendering and its three worked strings are
correct. The finiteness half is a recast, not Fig. 3.52. Quirk's
figure (page image, printed p. 150) scores four rows against **five**
criteria: (a) independent-clause use, (b) tense contrast, (c) person/
number concord, (d) operator first word / DO-support, (e) mood —
Indicative +++++, Subjunctive +?−−+, Imperative +−−?+, Infinitive
−−−−−. The emulation substitutes three columns of its own
("Finite verb? / Subject–auxiliary inversion? / Do-support?"):
inversion is **not one of Quirk's criteria at all**, and the note
"The ? cells are Quirk's own" is false as placed — Quirk's two ?
cells are subjunctive-under-(b) (tense contrast) and
imperative-under-(d); the emulation's subjunctive ? sits under
*do*-support, a cell Quirk scores −. The scale's ordering
(indicative fully finite → subjunctive/imperative marginal →
infinitive nonfinite) survives, so the correction is mechanical:
either print Quirk's five criteria or relabel the table as the
census's own tests and move the subjunctive ?. (Minor: the source
line cites "Q Fig. 3.55" for the formula; Fig. 3.55 is Quirk's
finite-VP combination table — the formula is UEG's, as the same line
also says.)
*Placement:* Ch. 4, head of the participle/gerund/infinitive
sequence — the chapter and sequence exist (ll. 1806–2153); neither
the formula nor a finiteness scale appears in the book. ✓

### B-E13 — The passive, pattern by pattern (Quirk Table 2.21; UEG Ch. 5)
**Verdict: FAITHFUL.**
Quirk Table 2.21 (text layer legible and internally consistent):
all four active/passive pairs exact — *A number of people saw the
accident*, *My father gave me this watch* with passives (1) and (2),
*Queen Victoria considered him a genius*, *An intruder must have
placed the ladder there* — including Quirk's own note [b] that
passive (2) without *to* is unidiomatic in AmE, and the SVOC formula
S Vpass Cs, which is exactly the emulation's "object complement
becomes subject complement". UEG Ch. 5's passive step ("be + -en is
added to the verb formula … just before the main verb") matches the
formula line; writing *be/get* for UEG's *be* is disclosed in the
rationale as house conforming (STYLE_GUIDE: passive = *be/get* +
past participle), and middles are untouched.
*Placement:* Ch. 13 §2 exists (l. 6088). One qualification: §1
(l. 6076) already states the ditransitive's two passives in prose
(*Mary was given the book / The book was given to Mary*), so that
row consolidates rather than introduces; the pattern-by-pattern
table, the SVOC complement switch and the verb-string formula are
absent from the book. ✓ with that note.

### B-E15 — Relative pronouns as a two-way lookup (AEG Tables 3.3–3.4)
**Verdict: FAITHFUL.**
Both matrices were checked cell by cell against AEG Tables 3.3 and
3.4 (text layer): restrictive animate *who, that* / *that, who,
whom, Ø* / *who(m)/that/Ø … prep · prep. + whom*; inanimate *which,
that* / *that, which, Ø* / *which/that/Ø … prep · prep. + which*;
non-restrictive = the same grid with *that* and Ø removed — all
exact. The worked anchors are AEG's (130)–(132) examples (one,
*The people Ø we invited all came*, silently drops AEG's "to the
party" — harmless truncation, but unmarked). The emulation is
honest that fused relatives are not in AEG's tables.
*Placement:* Ch. 8, "Relative Clauses: Range and Risk" (l. 3982)
exists and treats all of this in prose; no pronoun-choice matrix
exists in the chapter. ✓

### C-E09 — Passive frequency by register (LGSWE §6.4.1, Fig. 6.7, printed p. 476)
**Verdict: FAITHFUL-WITH-CORRECTION** (pinpoint only; every number exact).
Page image (printed p. 476): the Corpus Findings box prints
"about 18,500 times per million words" (academic), "about 12,000"
(news), "c. 25% of all finite verbs in academic prose", "c. 15% …
in news", "only c. 2% … in conversation", *get*-passive "only about
0.1% of all verbs" in conversation, and "most common in the
registers that have the fewest total number of finite verbs" — the
emulation reproduces every one exactly, correctly leaves the
Fiction per-million figure blank (not stated in the box), and its
"Fiction share between conversation and news" is consistent with
Fig. 6.7's bars. **Correction:** the emulation's pinpoint says
"PDF p. 498"; printed p. 476 is PDF p. **499** in the local file
(PDF p. 498 is printed p. 475).
*Placement:* Ch. 13 §1 "What the passive does" (l. 6031) exists;
Ch. 13 contains no frequency figure of any kind. ✓

### C-E13 — Restrictive vs non-restrictive relatives by register (LGSWE §8.5.1, Fig. 8.11, printed p. 603)
**Verdict: FAITHFUL-WITH-CORRECTION.**
Page image: Fig. 8.11's stacked bars read c. 3.8k (CONV), 11.5k
(FICT), 13.0k (NEWS), 10.3k (ACAD) noun phrases per million words,
and the Corpus Findings box states exactly "about 15%" non-restrictive
in fiction and academic prose, "about 30%" in news — the emulation's
table is exact on all of these. **Correction:** the Conversation
cell "(smallest share)" is unsupported and should be deleted: the
text at the head of §8.5.1 states LGSWE do **not** attempt to
distinguish restrictive from non-restrictive relatives in
conversation (the corpus is not annotated for the prosodic features),
so no conversation share exists to be smallest.
*Placement:* Ch. 8, "Relative Clauses: Range and Risk" (l. 3982)
exists; the section contains no register or frequency content. ✓

### C-E17 — Positions of stance adverbials (LGSWE §10.3.4, Table 10.16, printed p. 872)
**Verdict: FAITHFUL.**
Dots counted on an enlarged crop of the page image, each dot = 5%:
CONV 3/11/6 dots = 15/55/30; FICT 5/11/4 = 25/55/20; NEWS 7/12/2 =
35/60/10; ACAD 6/13/1 = 30/65/5 — the emulation's percentage table
matches the pictogram **exactly**, row sums 100, and the qualitative
findings it quotes (all registers prefer medial; conversation the
most final; news particularly high initial; academic very low final)
are the printed Corpus Findings verbatim in substance.
*Placement:* Ch. 5 — the named neighbouring sections exist
("Intensifiers, Qualifiers, and Voice", l. 2545; "Adverbs and
Adverbials as Cohesive Devices", l. 2583); the book contains no
stance-adverbial position data (the word *stance* in Ch. 5 is
unrelated). ✓

### C-E19 — The two grammars, in function words (LGSWE §2.4.14, printed p. 91)
**Verdict: FAITHFUL.**
Page image: the §2.4.14 Corpus Findings box states, in order —
pronouns "by far the most frequent class of function word" in
conversation, "relatively rare in news and academic prose";
prepositions "the most frequent function word class in news and
academic prose; they are much less common in conversation";
determiners "much less common in conversation than in the written
registers"; auxiliaries and adverbial particles "more common in
conversation and fiction than in the other registers";
coordinators/subordinators vary "to a lesser extent across registers
than the other function word classes". All five emulation rows
match. The only addition is the gloss "they are the scaffolding of
the noun phrase" in the determiners cell — editorial, not a source
claim, and it does not distort one.
*Placement:* Ch. 6, "Prepositions in Quantity" (l. 3069) exists, as
does Ch. 1's "What Lies Ahead" (l. 268); no function-word register
display exists in either chapter. ✓

### D-E5 — Beat-and-offbeat scansion (Attridge, *Rhythms of English Poetry*, Ch. 4)
**Verdict: DISTORTED** (the notation is faithful; the worked display —
the part that would actually be printed — is not).
The notation definitions verify against Attridge's text: underlying
four-beat rhythm "B o B o B o B", single offbeat *o*, double offbeat
*ǒ*, implied offbeat *ô*, virtual beat [B]. But the emulation's own
scansions fail on their own terms:
- *When Ajax strives some rock's vast weight to throw* has ten
  syllables; its symbol row has **nine** symbols (5 B, 4 o) — the
  initial offbeat *When* carries no symbol at all, although the
  display states the symbols "stand under the syllables they belong
  to".
- *The line too labours, and the words move slow* gets ten symbols
  but only **four** beats (line, la-, words, slow), with the stressed
  verb *move* demoted to an offbeat. The two rows therefore show
  **different** metrical forms (5 beats vs 4) for the very pair whose
  identity of form is the display's whole argument ("set side by
  side, the two grids *are* Johnson's point").
- The premise misdescribes the book: Ch. 16 (l. 7588) quotes only
  the Camilla line and the wounded-snake line; the Ajax couplet
  appears nowhere in Ch. 16, and the Ajax lines are ten-syllable
  pentameters, not the "two Alexandrines" the rationale calls them
  (the Camilla row, 12 symbols / 6 beats, is the only correct row).
The scansion was constructed for the census (the emulation concedes
the Camilla line was "scanned … for this report"); it needs to be
re-done and re-aligned before the display can be used.
*Placement:* the Pope/Johnson paragraph exists at l. 7588 (in Ch. 16
§1's test-for-claims discussion; there is no section actually named
"sound or diction"), and no scansion display exists in the book. ✓
as a location; the content is the problem.

### D-E7 — The parts of this book, on the standard outline (CMOS 18 §§1.4, 1.42, 1.46, 1.50)
**Verdict: FAITHFUL.**
Checked against the genuine CMOS 18 text: §1.46 — in a book with
both, "the editor's preface … comes first and should bear the
editor's name at its conclusion", and a new-edition preface precedes
the original, which "is then usually retitled Preface to the First
Edition" — both exactly as the emulation states. §1.50 — brief
remarks on editorial method are "often better incorporated into an
editor's preface", while a fuller explanation of method "may appear
either in the front matter (usually as the last item there) or in
the back matter (as an appendix)" — exactly the two options the
emulation lays out, with its recommendation (editor's preface,
before the 1971 Preface) presented as a recommendation, not as
CMOS's ruling. §1.42 supports the Contents treatment claimed.
*Placement:* by its own statement this is not a book display but a
build specification for front/back matter — there is no chapter to
check; its folio column restates the book's own STYLE_GUIDE §5
conventions rather than a CMOS table, and it says so. No duplication
issue arises.

### D-E9 — *To*-infinitive against *-ing* (Duffley, *Linguistic Meaning Meets Linguistic Form*, §3.4, Table 3.2)
**Verdict: FAITHFUL.**
Duffley's Table 3.2 reads: "Meaning of to-infinitive: Movement
possibly or actually leading to the realization of the event denoted
by the infinitive / Meaning of gerund-participle: Event seen as a
homogenous whole, i.e. the totality of interior positions contained
between its beginning and its end-points" — the emulation's source
quotation and its two-row recast ("end-point of a movement …
possibly or actually reached" / "a whole — the totality of the event
between its beginning and its end") preserve both claims without
addition. Its examples (*managed/wanted to catch up*; *remember
catching up*) are invented but are correct instances of Duffley's
analysis (and of his §3.4.3.1 point that the bare infinitive's event
coincides with the matrix verb's, which the emulation also carries).
House conforming is real: the table says *gerund-participle*, and
the closing sentence deliberately weakens Duffley's form-meaning
claim to a "presentation" tendency, as the rationale discloses.
Table 3.3 is rejected in the same block, with the reason (conflict
with Ch. 4's complement analysis) stated.
*Placement:* Ch. 4's "The Gerund" (l. 1958) and "The Infinitive"
(l. 2022) exist, with "The Economy of Nonfinite Forms" between them
containing the Moore passage where gerunds and infinitives work
together in one sentence — the named junction exists; no such
contrast table exists in Ch. 4 (the chapter has no tables at all,
see A-E9). ✓

---

## 3. Sample tally

| Verdict | Items |
|---|---|
| FAITHFUL (8) | A-E2, A-E10, B-E13, B-E15, C-E17, C-E19, D-E7, D-E9 |
| FAITHFUL-WITH-CORRECTION (5) | A-E9 (column head), A-E17 (pinpoint + partial duplication), B-E6 (finiteness criteria recast, one ? misplaced), C-E09 (PDF pinpoint off by one), C-E13 (conversation share unsupported) |
| DISTORTED (2) | B-E3 (Quirk Table 17.114 rows conflated, items mis-zoned), D-E5 (worked scansion defective and premise misdescribes Ch. 16) |

8 + 5 + 2 = 15. ✓

Placement summary: every sampled item's named chapter/section exists
in `GAS-2.1-working.md`, and no sampled display duplicates an existing
book **table**. Two items (A-E17, and B-E13's ditransitive row)
duplicate content the book already states in **prose** — flagged in
their entries above.
