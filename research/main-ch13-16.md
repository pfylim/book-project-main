# Main book Chapters 13–16 and the Bibliography-Index grounded in the reference grammars

Research note, 2026-12-09. Method: Chapters 13–16 and the Bibliography-Index of the
main-book markdown (`baseline/GAS-2.1.md`, Ch. 13 lines 5533–6142, Ch. 14 lines
6143–6723, Ch. 15 lines 6724–6996, Ch. 16 lines 6997–7589, Bibliography-Index lines
7590–8725) were read in full and their claims tested against the searchable texts of:

- **CGEL** — Huddleston & Pullum et al., *The Cambridge Grammar of the English Language* (2002)
- **SI** — Huddleston, Pullum & Reynolds, *A Student's Introduction to English Grammar*
- **Quirk** — Quirk, Greenbaum, Leech & Svartvik, *A Comprehensive Grammar of the English Language* (1985)
- **AEG** — Depraetere & Langford, *Advanced English Grammar: A Linguistic Approach*
- **K&G** — Kolln & Gray, *Rhetorical Grammar*
- **Williams** — Williams & Bizup, *Style: Lessons in Clarity and Grace*

Cross-book standard: the aligned exercises book (`working/GOSExercises-revised.md`,
post-alignment state) and `STYLE_GUIDE.md`. The printed 1971 book was checked
directly in `original-book.pdf` / `original-final-pages.txt` (PDF pp. 258–288 =
printed pp. 250–280; offset +8) for Ch. 16's ending and the Bibliography-Index.
Pinpoints give chapter/section as the headings appear in the extracted texts.
Every citation below was verified by grepping the .txt files; occurrence counts
are grep counts over the extracted texts.

The three register-confirmed Ch. 13 errors (line 5781 Churchill; lines 5792–5795
Jackson; lines 5558–5560 summary table) were confirmed present and are **not**
re-reported as new findings. Everything else below is new.

---

# Chapter 13: The Passive Transformation

## 1. What the authorities actually say

The authority positions are those established in the exercises-book batch
(`reference/research/ch13-16.md` §13.1), re-verified here at the points this
chapter turns on:

- **The *by*-phrase is a complement, not an adjunct** (CGEL Ch. 16 §10.1.1): the
  active subject becomes the **internalised complement** in the passive — "in the
  active Pat is the subject and hence external to the VP, but in the passive it
  is internal to the VP." Hence CGEL's **long** vs **short** passives. The word
  *internalised* occurs 44 times in the CGEL text layer.
- **Adjectival passives** (CGEL §10.1.3) are "passive only in a derivative sense";
  the *seem/very/un-* tests apply, and a *by*-phrase is **not** a decisive test —
  adjectival passives of stative verbs take *by*-phrases freely (*worried by the
  prospect*, *unnoticed by the guests*).
- **Get-passives** (CGEL §10.1.4; SI §16.2.8): dynamic verbs only, affectedness /
  subject involvement, informal register; *get* is not an auxiliary.
- **Concealed passives** (CGEL Ch. 14 §2.3): *needs washing* type, gerund-participle
  form with passive meaning, with *need/want/deserve*.
- **Prepositional passives** (CGEL §10.1.2): two types; the locative type is
  felicitous only where the event denotes a significant property or change in the
  subject-referent — the condition Pullum calls **state-affecting**.
- **Information structure** (CGEL §10.2): the *by*-phrase of a long passive
  normally denotes information at least as new as the subject.
- **Middles** (CGEL Ch. 4 §8.1.4(d), "'Middle' intransitives: *She doesn't
  frighten easily*"): "The term is certainly not applicable to English in this
  sense: there are just two categories in the syntactic system of voice in
  English, active and passive." The 'middle' intransitive is active in form with
  passive affinity; its implied causer cannot appear in a *by*-phrase
  (\**She doesn't frighten easily by noises*). Verified in the text layer:
  *frighten easily* occurs 6 times in `cgel.txt`; the "not applicable to English
  in this sense" wording is present. SI's *middle* hits are all non-technical
  (Middle East, "in the middle") — SI likewise recognises no middle voice.
- **"Impersonal passive"** occurrence counts across the shelf: CGEL 0, SI 0,
  Quirk 0, K&G 0, AEG 2 (hedged), Williams 1. It is a technical term in none of
  the modern authorities.

## 2. Where the authorities disagree

As in the exercises batch: AEG alone keeps "impersonal passive" as a (hedged)
category; Quirk §3.76 denies the *by*-phrase diagnostic status where CGEL's
structural analysis makes the question moot; K&G's *be* + participle identification
is the loosest on the shelf and is the conflation Pullum's article (the main
book's own chosen authority) exists to correct.

## 3. The main-book chapter against the authorities

This chapter is a **Pullum-based reworking**, and on doctrine it is the most
authority-conformant chapter in the main book. Verified conformant, item by item:

- The Jespersen correction at the chapter head (*become* + participle is a
  linking verb + adjective, not a passive auxiliary) matches CGEL.
- Long/short passives are presented in CGEL's own terms and examples
  (Pullum §2.1.1). The *by*-phrase is **never called an adjunct** (0 occurrences
  of *adjunct* in the chapter) and never used as a test for passivehood; it is
  treated semantically (agent / cause / experiencer / source) and structurally
  as "the participant corresponding to the active subject" — CGEL's
  internalised-complement analysis in substance, though the term itself is not
  used. *Complement* is used correctly where it appears (complement of *at*;
  complement clause).
- "Impersonal passive" is **never used as the chapter's own technical term**.
  Its occurrences are: Fowler's phrase reported and distanced (§5); Asimov's
  capitalised coinage "the Impersonal Passive," quoted and analysed as a label
  for a style, not a construction (§6); and the general stylistic vocabulary
  (*impersonal phrasing/effect/account*). Where extraposition appears
  (*It was alleged by the committee that…*, §1), *it* is called "a dummy subject"
  and the construction is not named a passive type. This conforms to
  STYLE_GUIDE §1.5 and matches the exercises book's post-alignment position.
- The adjectival-passive discussion (§2) uses CGEL's tests (*seem*, *very*),
  explicitly warns that adjectival participles take *by*-phrases (*The island
  was uninhabited by humans*), and hedges the Austen case (*acknowledged* as
  verbal passive or participial adjective) exactly as CGEL §10.1.3 requires.
- Get-passive properties (affectedness, involvement, informality; the Nobel
  Prize oddity; causative *got himself transferred* correctly excluded) match
  CGEL §10.1.4 / SI §16.2.8.
- Concealed passives (*needs washing*, *needs looking into by experts*, dialectal
  *needs washed*) match CGEL Ch. 14 §2.3.
- The state-affecting condition on locative prepositional passives (Churchill's
  chair vs Swindon) matches CGEL §10.1.2 / Pullum §2.4.1.
- The *by*-phrase newness preference (§3) is Pullum §2.4.2 / CGEL §10.2,
  accurately rendered, including the contrastive exception (*painted by me*).
- The misidentification table (§5) is correct in every row (existential *there*,
  copular *was dead*, active progressives and intransitives distinguished from
  the one true passive, *Mistakes were made*).
- End-focus and end-weight are defined as tendencies, not laws — CGEL/Quirk
  conformant.

**Gaps and divergences (new findings):**

1. **Middles are absent — from the chapter and from the whole book.** The
   book-wide census of *middle* (33 hits) resolves to **zero** grammatical
   uses: every hit is the ordinary word (middle of an assertion, middle-class,
   middle generation, middle sentences). *Middle voice/construction/intransitive*
   occurs 0 times book-wide. Ch. 13, which purports to survey the passive family
   and its misidentifications, never mentions the construction (*This book
   sells well; The fabric washes easily*) — the classic borderline case the
   STYLE_GUIDE (§1.5: "Middles are syntactically active") legislates for and
   CGEL treats at Ch. 4 §8.1.4(d). A coverage gap, not an error of commission.
2. **Ditransitive passives are not treated.** No *She was given the book*
   discussion; CGEL §10.1.2's first/second passive distinction (and its AmE
   restriction on the second passive) has no counterpart here. Minor coverage
   gap (the exercises book presents ditransitives, also without the restriction).
3. **The chapter's closing forward reference is wrong.** The last paragraph
   reads: "The next chapter develops that question by examining cohesion across
   larger stretches of prose." The next chapter is Ch. 14 (Parallelism);
   cohesion is Ch. 15. The reference skips a chapter. (See the cross-reference
   class collected under Ch. 16 below — this is instance 1 of 4.)
4. **British spellings in the chapter's own prose** (see the spelling class
   under Ch. 16): *organise* (of the Woodcock description), *emphasises /
   emphasise*, *criticised* ×2, *judgement* ×3, *generalisation*,
   *nominalisations*. Quoted matter (Orwell's *Defenceless*) is exempt and is
   not counted.

## 4. Revision implications

Ch. 13 needs the least doctrinal work of the four chapters: its Pullum base
already embodies the aligned position. The open items are the two coverage
gaps (middles; ditransitive passives), the closing cross-reference, and the
spelling layer — plus the three register items already logged. No taxonomy
rewrite is indicated; the chapter's section-by-section family (be-,
prepositional, bare/embedded, get-, adjectival, concealed) is substantively
the exercises book's inventory minus catenative raising, which the main book
treats without the label under "Bare and embedded passives."

---

# Chapter 14: Parallelism

## 1. What the authorities actually say

- **Coordination requires likeness of function, not identity of form.** CGEL
  Ch. 15 (§§3.1–3.2) permits coordination of unlike categories where the
  conjuncts fill the same function (*He is young and in love* — the main book's
  own example is the standard one). Quirk agrees. This is the doctrine the
  chapter's opening sections state, and it is correct.
- **Gapping** is a CGEL/Quirk category: *gapping* occurs 29 times in CGEL
  (Ch. 15 §4.2) and 16 times in Quirk. The chapter's Bacon, Lowry, and Maugham
  analyses are the standard treatment.
- **Right-node raising** is standard terminology (Quirk attests *right-node*
  once; the CGEL text layer does not use the hyphenated form). The Lowell and
  Bush examples are correctly analysed as shared-constituent constructions.
- **The named figures are mostly not grammar.** Occurrence counts across the
  shelf (Quirk / CGEL / K&G): antithesis 5 / 2 / 18; asyndeton 9 / 0 / 12;
  polysyndeton 2 / 0 / 7; parataxis 8 / 0 / 0; climax 16 / 1 / 11; zeugma 2 / 2 / 0;
  syllepsis 0 / 2 / 0; isocolon 0 / 0 / 6; **epistrophe 0 / 0 / 0; anadiplosis
  0 / 0 / 0; chiasmus 0 / 0 / 0; tricolon 0 / 0 / 0.** *Anaphora* is frequent in
  CGEL (203) but overwhelmingly in its grammatical sense (pronoun reference),
  not the rhetorical one. Quirk's §19 (esp. §§19.7, 19.59) is the only grammar
  treatment that touches the balance figures at all.

## 2. Where the authorities disagree

CGEL and Quirk agree on the coordination doctrine and on gapping. On
zeugma/syllepsis the shelf is agnostic (CGEL's footnote, per the exercises
research): the classical distinction (syllepsis = one word in two senses;
zeugma = one word governing two) is not enforced by either grammar.

## 3. The main-book chapter against the authorities

- The opening doctrine — parallelism as correspondence of function, not
  identical form or length — **verifies** against CGEL/Quirk and matches the
  exercises book's Ch. 14 exactly.
- The "deliberate departures" scale (Eliot, Crews, Nevins & Commager, Hoggart,
  Thomas, Steinbeck) is consistently analysed by the function test the chapter
  itself states. The Howe and Bowden "deliberate faults" are correctly split
  into a grammatical mismatch that is nonetheless grammatical (noun vs
  adjective as predicative complements) and a purely logical mismatch.
- Zeugma and syllepsis are presented as simple synonyms ("Zeugma, also called
  syllepsis"; table: "Zeugma (syllepsis)"). The Dickens example (*in a flood of
  tears and a sedan-chair*) is the classical syllepsis case. The conflation is
  defensible given the grammars' agnosticism, but it is stated as identity
  where the tradition distinguishes — a soft note, not an error.
- The Steiner example ("Not only *are they* just, *they are* rational") is
  labelled chiasmus "on purely grammatical patterns, such as the order of
  subject and verb." The first clause has the obligatory subject–auxiliary
  inversion after *not only*; calling the pair a chiasmus of word order is a
  judgment call, flagged lightly.

**Errors and divergences (new findings):**

1. **"Fronting" is mislabelled as inversion.** The Lees example (*Criticism it
   is, not biography, that…*) is introduced under the heading **Fronting** and
   then glossed: "strictly speaking this is inversion, not chiasmus." There is
   no inversion in the example — *it is* stands in normal order; a complement
   has been fronted within a cleft-like structure. STYLE_GUIDE §1.4 is explicit:
   "Fronting without inversion is not inversion and is not to be labeled as
   such." The passage contradicts both the guide and its own heading.
2. **A hard count error (King).** Of the *Letter from Birmingham Jail* sentence
   the chapter says "the *when you have . . .* clauses accumulate for more than
   a dozen units before the main clause arrives." In the standard text the
   sentence has **ten** semicolon-separated *when*-units (seen mobs; seen
   policemen; see the vast majority; find your tongue twisted; concoct an
   answer; take a cross-country drive; humiliated day in and day out; first
   name becomes…; harried by day…; forever fighting…). "More than a dozen" is
   reachable only by counting subordinate clauses inside the units, which is
   not what the sentence says. (The letter's full text is not on the reference
   shelf; the count is re-derived from the canonical text and the basis is
   stated here so it can be checked.)
3. **The conclusion's forward reference is wrong.** "…parallelism shades into
   what the next chapter calls **syntactic symbolism**." Syntactic symbolism is
   Ch. 16; the next chapter is Ch. 15 (Cohesion). Cross-reference class,
   instance 2 of 4.
4. **No basis statement.** Unlike the exercises book's Ch. 14 (which now states
   that its subject "belongs to rhetoric rather than grammar" and names its
   classical sources), the main book's Ch. 14 nowhere tells the reader that
   epistrophe, anadiplosis, chiasmus, tricolon, and isocolon have no backing
   in the reference grammars and rest on the classical rhetorical tradition.
   Cross-book divergence of apparatus; the doctrine is unaffected.
5. British spellings in own prose: *recognisably*, *organise* (conclusion),
   *characterisation*, *dramatises*, *judgement* ×2.

**Counts verified correct in this chapter:** Esslin's five *if a good play*
units ("states it five times over" ✓); Bainton's four frame-sentences before
the naming sentence ✓; Royce's three definitions of "encapsulated" ✓; the
Nevins & Commager "triple *oldest*" ✓ and closing triple *because* ✓.

## 4. Revision implications

Two corrections (the fronting label; the King count), one cross-reference,
and an optional basis sentence on the exercises book's model. The chapter's
grammatical core (function-matching, gapping, shared constituents) needs no
work.

---

# Chapter 15: Cohesion

## 1. What the authorities actually say

- **Cohesion vs coherence** is Quirk §19.2 doctrine: cohesion is the explicit
  network of surface ties; coherence is the conceptual unity. Quirk's text
  leans on Halliday & Hasan throughout §19 (*Halliday* occurs 27 times in the
  Quirk text layer; 4 in CGEL, where "cohesion" itself occurs only once, in a
  bibliography entry; 1 in K&G). Halliday & Hasan's five tie types — reference,
  substitution, ellipsis, conjunction, lexical cohesion — are the standard
  taxonomy the chapter reproduces.
- **Thematic progression** (Daneš): the terms *thematic progression* and
  *constant theme* occur **0 times in all six reference texts**. Williams's
  cognate term *topic string* occurs 3 times in *Style* and nowhere else on
  the shelf. The given→new relay and constant-theme pattern are Daneš's /
  Halliday's Prague-school apparatus, transmitted by the rhetoric tradition
  (K&G's known–new chapter describes both patterns without the terms).

## 2. Where the authorities disagree

CGEL is effectively silent on cohesion as a system; Quirk §19 (via Halliday &
Hasan) is the shelf's only full treatment. AEG teaches cohesion (its Ch. 6)
without the coherence term. There is no CGEL position for the chapter to
diverge from; Quirk/H&H is the court of appeal and the chapter follows it.

## 3. The main-book chapter against the authorities

- The cohesion/coherence distinction and the worked counter-example (the
  Lisbon chain: cohesive but incoherent) match Quirk §19.2 exactly.
- The Halliday & Hasan table reproduces the five categories accurately —
  with one defect: the **Conjunction** row's "typical means" ends with
  *across the valley*, a prepositional phrase that is not a conjunction or
  conjunctive of any kind. It reads as a stray fragment in the table (H&H's
  conjunction class does include spatial relations, but not in this form).
  Minor table flaw.
- The given→new relay (§3) is Daneš's linear progression in substance; the
  constant-theme pattern is exhibited in the Turner analysis (§4) but analysed
  there as **number-tracking** (plural *both/they* vs distributive *each*) —
  accurately, and the analysis is the chapter's own. Neither Daneš's terms nor
  Williams's *topic string* appears (0 occurrences). The exercises book's
  Ch. 15 covers the same Turner passage, names the constant-theme progression,
  and (post-alignment) adds Williams's topic string and priority rule.
  **Cross-book divergence of apparatus, not of doctrine:** the main book
  teaches the patterns without the names the sibling book now uses.
- The Van Deusen analysis ("Subject–complement, then complement–subject") is
  correct, and the second sentence is true subject–verb inversion, correctly
  so called (STYLE_GUIDE §1.4 conformant). The Lillard *there are* analysis
  (presentational delivery of new information at clause end) is CGEL-conformant.

**Errors and divergences (new findings):**

1. **Wrong chapter cross-reference.** §1: "(This is one practical application
   of the sentence openers discussed in Chapter 8.)" Sentence openers are
   Ch. 9 (*Sentence Openers and Inversion*); Ch. 8 is Dependent Clauses.
   Cross-reference class, instance 3 of 4.
2. **Gettysburg table: one mislabelled count.** The lexical-repetition row
   gives *dedicated* (×6). Re-derived from the quoted Bliss text: the form
   *dedicated* occurs **4** times; the lemma *dedicate/dedicated* occurs 6
   (with *dedicate* ×2). The neighbouring row entry *consecrate(d)* (×2) is
   correct and signals its lemma count with the "(d)"; the *dedicated* row
   carries no such signal, so the table is internally inconsistent. The other
   counts verify: *nation* ×5 ✓, *here* ×8 ✓ (including "who struggled here").
3. **Morrison "seven ties" — not derivable as stated (soft).** The analysis of
   the *Beloved* passage claims "Four short sentences, seven ties, and not one
   conjunction." The sentence count is right (4). The analysis itself names
   six ties (fragment ellipsis; *it*; *so did*; *each*; *the spite*; *its*).
   A seventh is reachable only by also counting *the house* ("The women in the
   house"), which the analysis presupposes ("*its* takes us back to the house
   itself") but does not enumerate. The claim is defensible; its derivation is
   not shown.
4. British spellings in own prose: *organisation*, *behaviour*,
   *nominalisations*, *characterise*.

**Counts verified correct in this chapter:** Bodsworth "four sentences, four
signposted relations" ✓; Wilder's six *Some* sentences ✓; Cox's "fourth
sentence" restoring the full noun ✓.

## 4. Revision implications

One cross-reference correction; one table label (*dedicated* → *dedicate/
dedicated* or ×4); the Conjunction row's stray item; and a decision for the
owner on whether to import the exercises book's Daneš/Williams terminology
(constant-theme progression, topic string) for cross-book consistency.

---

# Chapter 16: Syntactic Symbolism: Grammar as Analogue

## 1. What the authorities actually say — and where they are silent

The silence measured for the exercises book holds for the shelf as a whole:
*iconicity* occurs **0** times in CGEL, SI, AEG, and K&G, and **once** in Quirk
(the Haiman 1980 bibliography entry); *iconic* occurs once in CGEL and 6 times
in Quirk. Quirk's only substantive neighbour-doctrine is **sequence iconicity**
(§§19.8, 19.40, 19.57: order of clauses taken as order of events). No grammar
on the shelf treats syntax as symbolism. The chapter's real authorities are
outside the grammars: Peirce's sign taxonomy, Wimsatt's *The Verbal Icon*
(1954), Jakobson (1960s), Haiman's iconicity programme (sequence/order,
proximity/distance, quantity — the chapter's three principles are Haiman's),
Davie's *Articulate Energy* (1955), and Winters's "fallacy of imitative form"
(*Primitivism and Decadence*, 1937). None of these works is among the six
reference texts; their claims are **not locatable** on the shelf (see the
appendix) and were checked here only for internal accuracy of statement.

## 2. Where the authorities disagree

There is no inter-grammar disagreement to report: the grammars do not treat
the subject. The live disagreement the chapter itself reports — formal
linguists treating syntax as autonomous vs functionalists assigning resemblance
a large explanatory role — is an accurate statement of the field's divide, and
the chapter states it (§1, "A caution about the status of these principles").

## 3. The main-book chapter against the authorities

- The Peirce apparatus is correctly stated: symbol by convention, icon by
  resemblance, and the chapter's subject identified as **diagrammatic**
  iconicity (resemblance of relations, not of sound) — Peirce's own category.
  The retention of "syntactic symbolism" as a familiar name with "analogue" as
  the exact one mirrors the printed 1971 text's own caution.
- The three everyday principles (Order, Distance, Quantity) are Haiman's,
  correctly rendered, and each worked analysis names its principle and passes
  the chapter's own three-question test (form / resemblance / rewrite). The
  Johnson objection (from the *Life of Pope*) is given in full and converted
  into method — the chapter is **more** sceptical apparatus, not less, than the
  exercises book's Ch. 16, which states the common-ground core and (post-
  alignment) a one-sentence basis note. On this chapter the main book is the
  stronger text; there is no basis-statement gap of the Ch. 14 kind.
- Davie's terms (form of action / form of thought; subjective vs dramatic
  syntax) are used as Davie defines them; Davie is not on the reference shelf
  (appendix).
- Presentational *there came* (Wright example) is correctly analysed —
  consistent with CGEL's presentational/existential distinction and with the
  exercises book's post-alignment Ch. 9.

**Hard count errors (new findings)** — this chapter makes more numerical
claims than the other three combined; most verify (see the table at the end
of this note), but three do not:

1. **Krook.** "After the semicolon, the reader must traverse nearly fifty
   words of left-branching suspense just to reach a main clause." Counted from
   the quoted sentence: **64 words** precede the main clause's subject
   (*one has reason to believe*); the sentence totals 114 words. "Nearly
   fifty" understates by some fourteen words. Error.
2. **Bailyn.** "a single subject drives five predicates across ninety words
   without pausing for a new sentence." The quotation is **two** sentences
   totalling **74 words** (14 + 60). The five predicates (*trots, picks up,
   gallops, leaps, plunges*) all belong to the second sentence (60 words);
   "ninety words" matches no count, and "without pausing for a new sentence"
   is true only of the second sentence. Error in the word count and in the
   framing; the predicate count is right for the long sentence alone.
3. **McCarthy.** The fifth noun phrase's "subsidiary list of nine items"
   contains **eight**: shopping, adventure, the railroad station, New York,
   plays, concerts, night clubs, Fifth Avenue bus rides. (The companion claim
   of five massive noun phrases before the resumptive *all this* verifies ✓.)
4. **Wrong chapter cross-reference.** §5: "The right-branching, or cumulative,
   sentence (Chapter 8)…" The cumulative sentence is treated in Ch. 10
   (22 occurrences of *cumulative* in lines 4386–4819; **0** in Ch. 8,
   lines 3806–3904). Cross-reference class, instance 4 of 4.
5. The Ishiguro quotation (*The Remains of the Day*) is given **without a page
   number**, against the chapter's (and book's) otherwise uniform practice.
   Minor apparatus inconsistency. The quotation itself is not verifiable from
   the reference shelf.

**The cross-reference class (Chs. 13–16, collected).** Four wrong internal
references, one per chapter: Ch. 13's close points to cohesion (Ch. 15) as
"the next chapter"; Ch. 14's conclusion points to syntactic symbolism (Ch. 16)
as "the next chapter"; Ch. 15 §1 sends sentence openers to Ch. 8 (for Ch. 9);
Ch. 16 §5 sends the cumulative sentence to Ch. 8 (for Ch. 10). Against these,
Ch. 15's own closing reference to Ch. 16 and Ch. 16's "(see Chapter 7)" for
parataxis are correct. The two forward references both skip exactly one
chapter, as if drafted against a plan without the intervening chapter.

**Ch. 16's ending, verified against the printed book** (original-final-pages.txt,
printed pp. 250–254). The markdown chapter is **complete**: it ends with a
Conclusion whose substance matches the printed book's ending (the premise that
grammar and style are reciprocal; prose learned by close attention to writers
who command it). It is not, however, the printed ending:

- The printed final movement (pp. 250–254) contains four examples the markdown
  **drops**: the Thomas Wolfe "wreckage of little things" passage; the Faulkner
  *The Town* "completing that ellipsis" fragment; and two of the five
  critics-who-enact samples (Paulson on Swift, Chorley on Clough). The printed
  critics group has five samples (Paulson, Chorley, Krook, Aiken, Holloway);
  the markdown's §8 keeps three and re-sites the group before the summary.
- The printed Agee streetcar analysis differs in wording and substance from
  the markdown's §7 (the markdown adds the "same root weakens" enumeration,
  which verifies against the quoted text).
- The markdown's Conclusion **rewrites** the printed conclusion's opening
  ("Prose is linear. It is read and is said to move…" → "Prose is linear.
  Because it is read in time, it is always felt to move…") and its close.
- The markdown adds an **Exercises** section (8 exercises) to Ch. 16. In the
  markdown, exercises appear only in Ch. 7 ("Exercises for Analysis and
  Revision") and Ch. 16; Chs. 13–15 have none. The 1971 book has no exercises
  anywhere. Apparatus inconsistency within the reworking, noted for the
  owner's Phase 2 decision.

**Counts verified correct in this chapter** (re-derived): Joyce's six noun
phrases after the second colon ✓; Forster's seven items ✓; Alsop's eight
syllables in *elephantine cumbersomeness* ✓; Thurber's thirteen stop
consonants ✓; Wolfe's three /z/ sounds ✓; the Lawrence main clause "over in
six words" ✓; Malamud's twenty-six words between subject and verb ✓;
Forster's twenty-five words before *snapped* and its seven-word subject ✓;
the Joyce flood phrases' syllable counts (seven, eight, twelve) ✓; O'Brien's
seventeen carried items ✓; Wolfe's "roughly twenty noun phrases" (19) ✓;
Joyce's shrinking units (four words → three → one) and four stressed
monosyllables ✓; Woolf's syllable contraction (four → three → two) ✓; Wolfe's
eight *even*s ✓; Payne's seven predicates ✓; the Agee closing line's
monosyllables ✓; Kincaid's daughter speaking twice ✓.

## 4. Revision implications

Three count corrections (Krook, Bailyn, McCarthy), one cross-reference, and
the owner's decisions on the dropped printed examples and the exercises
apparatus. Doctrinally the chapter needs nothing: its sceptical method is its
own protection, and it already says what the exercises book's basis sentence
says, at greater length.

---

# The Bibliography-Index (lines 7590–8725)

## What it is

The markdown's final section is a transcription of the 1971 **Bibliography-Index
of Authors and Editions Quoted**: 472 entries including same-author
continuation entries, alphabetically complete (Abrams → Zinsser). Sampled
entries were verified verbatim against the printed index
(`original-final-pages.txt`): Davie (*Articulate Energy*, quoted at 235,
243–244 — consistent with Ch. 16's printed span, pp. 233–254), Zinsser (the
closing entry), and the *Woolcott* spelling (below). The printed running heads
place the Bibliography-Index at printed pp. 255–~276.

## Findings

1. **The printed book has a second index that the markdown omits entirely.**
   The **Index of Terms** (printed pp. 277–288; running heads "Index of Terms
   278–280" in the extraction) follows the Bibliography-Index in the printed
   book: a subject index ("Abstraction, level of, 156"; "Be-pattern, 15-18,
   24-28"; "Cohesion, 10, 225-232"; "Analogue, grammar as, 233-254"; "Agent,
   190-204"…). The markdown contains no trace of it. This also corrects the
   Phase 1 intake note that the printed book's back matter is the
   Bibliography-Index alone.
2. **The index is unrevised against a revised text.** Its headnote promises
   that "Authors who are quoted in *Grammar as Style* are listed
   alphabetically, with the page numbers of *Grammar as Style* on which the
   quoted matter appears." Against the markdown that promise fails in both
   directions:
   - **Quoted but not indexed (new matter).** The reworked chapters quote
     authors the 1971 index cannot contain, and the markdown index adds none
     of them: **Pullum** (the grammatical authority for the whole of Ch. 13,
     with a full reference at the chapter's end), **Halliday & Hasan** (named
     in Ch. 15 as "the standard account"), **Ishiguro, Didion, Tim O'Brien,
     Kincaid, Gary Provost, Lee Child, Cormac McCarthy, Mike McCormack, Lucy
     Ellmann** — 11 names verified absent by grep.
   - **Indexed but no longer quoted (dropped matter).** In a systematic sample
     of every 10th entry (48 entries), **10 surnames (≈21%)** — Abrams,
     Barnard, Hoyle, Novak, Perrin, Roth, Tindall, Tyrell, Vroman, Wheeler —
     appear nowhere in the markdown's main text; each was adjudicated by a
     title search as well (e.g. *A Glossary of Critical Terms*, *The Black
     Cloud*, *Call It Sleep* all absent). Their entries index a book that no
     longer exists. (The sample checks presence in the text, not the accuracy
     of each entry's edition data.)
   - **The quoted-at pages are 1971 pagination.** They are internally
     consistent with the printed book's chapter spans (Ch. 13 ≈ pp. 185–204,
     Ch. 14 ≈ 206–224, Ch. 15 ≈ 225–232, Ch. 16 ≈ 233–254, per the printed
     Index of Terms), but the markdown is unpaginated and its reworked
     chapters differ in length and content from 1971, so the numbers cannot
     serve a reader of the revised book.
3. **Inherited omissions of the 1971 index.** Kafka, Austen, and Strunk are
   all quoted in the text (Kafka's *Trial* opening and Austen's *Pride and
   Prejudice* opening in Ch. 13; Austen again in Ch. 15; Strunk's Boston
   example discussed in Ch. 13) and are absent from **both** the printed and
   the markdown index (verified by grep of `original-final-pages.txt`). The
   markdown faithfully transcribes an index that was already incomplete for
   its own book.
4. **"Woolcott" is the printed index's own misspelling.** The index entry
   reads "Woolcott, Alexander, *Long, Long Ago*… (196)"; the printed index
   (extraction line 1695) reads identically. The text, in both 1971 and the
   markdown, spells the name **Woollcott**. Inherited error, faithfully
   transcribed.
5. **Format fidelity.** (a) The headnote says the quoted-at pages are
   *italicised*; in the markdown they are plain parentheses, typographically
   indistinguishable from the first-publication dates that are also given in
   parentheses — an ambiguity the print avoided. (b) **16 continuation
   entries are mangled** by the conversion: they begin with the artifact
   `>-*—, ` in place of the em-dash continuation rule, and 16 entries end with
   a stray `*` (e.g. lines 8087, 8110–8115, 8130–8131). (c) Range punctuation
   in the quoted-at lists mixes hyphens (Abrams "(96-97)"; 10 instances of the
   hyphen pattern) with en dashes (Ardrey "(114–115, …)"; 17 instances).

## What could not be verified

Entry-level edition data (publisher, year, first-publication dates) for all
472 entries were **not** collated against the printed index: the extraction's
two-column OCR interleaves lines and defeats wholesale comparison, and the
sample above (Davie, Zinsser, Woolcott, alphabet endpoints) is the verified
subset. A full collation requires page-by-page rendering of printed
pp. 255–276. The quoted-at page numbers likewise cannot be checked against
the 1971 text from the markdown, whose wording differs from print in the
reworked chapters; within the extracted final pages, the Ch. 16 citations
spot-checked (Davie) are consistent.

## Revision implications

The Bibliography-Index cannot be repaired by correction; it must be either
(i) retained explicitly as a facsimile of the 1971 apparatus (with an editor's
note saying so, and the quoted-at pages identified as 1971 pagination), or
(ii) rebuilt against the revised text — adding the 11+ missing names,
deleting or marking the entries for dropped quotations, and re-deriving the
page references at production time. The missing Index of Terms is a separate
owner decision: restore it (re-keyed), rebuild it, or omit it knowingly.
STYLE_GUIDE §4 currently records the Bibliography-Index as the main book's
final section "as printed in 1971" — that record should be amended to note
the second index.

---

# Hard counts across Chs. 13–16: summary

Re-derived from the quoted texts in the markdown (canonical text where the
book quotes an excerpt, as noted). Register-known Ch. 13 items excluded.

| Claim | Verdict |
|---|---|
| Ch. 13: Pounds paragraph, "four passives in succession" | ✓ (4) |
| Ch. 14: Esslin, syntax "states it five times over" | ✓ (5 units) |
| Ch. 14: Bainton, "four sentences repeat the frame" | ✓ (4) |
| Ch. 14: Royce, three definitions | ✓ (3) |
| Ch. 14: Nevins & Commager, triple *oldest*; closing triple *because* | ✓ / ✓ |
| Ch. 14: King, "more than a dozen units" | **✗ — 10 *when*-units** |
| Ch. 15: Bodsworth, "four sentences, four signposted relations" | ✓ |
| Ch. 15: Morrison, "four short sentences" | ✓ (4) |
| Ch. 15: Morrison, "seven ties" | soft — 6 named, 7th presupposed |
| Ch. 15: Wilder, "six sentences open with *Some*" | ✓ (6) |
| Ch. 15: Cox, full noun restored in "the fourth sentence" | ✓ |
| Ch. 15: Gettysburg *nation* ×5; *here* ×8; *consecrate(d)* ×2 | ✓ / ✓ / ✓ |
| Ch. 15: Gettysburg *dedicated* ×6 | **label ✗ — form ×4, lemma ×6** |
| Ch. 16: Joyce six NPs; Forster seven items | ✓ / ✓ |
| Ch. 16: Alsop eight syllables; Thurber thirteen stops; Wolfe three /z/ | ✓ / ✓ / ✓ |
| Ch. 16: Lawrence main clause six words | ✓ |
| Ch. 16: Malamud twenty-six words; Forster 25 words, seven-word subject | ✓ / ✓ |
| Ch. 16: Joyce flood syllables 7, 8, 12 | ✓ |
| Ch. 16: O'Brien seventeen items; Wolfe "roughly twenty" NPs (19) | ✓ / ✓ |
| Ch. 16: Joyce units 4→3→1 words; Woolf syllables 4→3→2; Wolfe *even* ×8 | ✓ / ✓ / ✓ |
| Ch. 16: Payne seven predicates; Agee monosyllable line | ✓ / ✓ |
| Ch. 16: McCarthy five noun phrases | ✓ (5) |
| Ch. 16: McCarthy subsidiary list "nine items" | **✗ — 8** |
| Ch. 16: Krook "nearly fifty words" of suspense | **✗ — 64 (sentence: 114)** |
| Ch. 16: Bailyn "five predicates across ninety words" | **✗ in part — 5 predicates ✓ (long sentence); 74 words total, 60 in the long sentence; the quotation is two sentences** |

Of 25+ re-derived counts: **4 errors, 1 label error, 1 soft claim** — the
errors cluster in Ch. 16's later sections, the part of the reworking furthest
from its quoted texts.

---

# Appendix: items not locatable in the reference texts

Stated plainly, per the house method:

- **Pullum, "Fear and Loathing of the English Passive"** — the article itself
  is not among the six reference texts. Ch. 13's section pinpoints to it
  (§§2.1–3) cannot be verified from the shelf; its doctrine as rendered was
  tested against CGEL/SI instead and conforms.
- **Halliday & Hasan, *Cohesion in English*** — not on the shelf; known here
  through Quirk §19 (27 mentions) and the taxonomy's standard form, against
  which Ch. 15's table verifies (one stray item excepted).
- **Daneš** — in none of the six texts (*thematic progression* and *constant
  theme*: 0 occurrences in each). The exercises book's use of the terms comes
  from outside the shelf.
- **Davie, *Articulate Energy*** — not on the shelf; his terms as used in
  Ch. 16 are internally consistent and match the Bibliography-Index's own
  entry for the book.
- **Wimsatt's *Verbal Icon* definition** (quoted at Ch. 16 §1 with "p. x") —
  not on the shelf; unverifiable here.
- **Jakobson and Haiman** — not on the shelf; the three principles as stated
  in Ch. 16 are the standard Haiman triad, verified as a statement of the
  literature, not from the texts themselves.
- **The King letter's full text** — not on the shelf; the Ch. 14 count was
  re-derived from the canonical text with the basis stated.
- **The Ishiguro quotation** — no page given in the markdown and the novel is
  not on the shelf; unverifiable here.
- **CGEL's discussion of right-node raising under that name** — the hyphenated
  term does not occur in the CGEL text layer (Quirk attests it once); the
  construction itself is standard and the main book's analysis is correct.
