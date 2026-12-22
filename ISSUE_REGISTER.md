# Issue Register — Grammar as Style (main book), revised edition

Project opened 2026-12-09. Process per `PROJECT_GUIDE.md` (exercises project, Dropbox Revision folder): diagnosis before edits; every claim verified against the baseline, the rendered output, or the published source; the owner's original material is source, not defect.

Register cites **baseline** line numbers (`baseline/GAS-2.1.md`, SHA-256 276b8c44…); working-copy locations are found by content search.

## Classes

- **P** — Production (artifacts, formatting, build)
- **E** — Edition identity, provenance, apparatus
- **A** — Framework errors
- **B** — Misclassifications and wrong glosses
- **C** — Rules that should be tendencies
- **D** — Commentary/apparatus accuracy (beyond B)

## Intake observations (Phase 0, 2026-12-09 — to be verified in Phase 1, not yet issues)

- Line 2: a stray `#inprogress` heading directly under the title heading — production artifact.
- Line ~26: `+++` separator lines in the front matter — production artifact or deliberate divider; check against the printed book.
- Line 4386: Chapter 10's heading reads `# 3. Chapter 10: Free Modifiers: Branching` — a stray "3." prefix the other fifteen chapter headings lack.
- The file's final section is a combined "Bibliography-Index of Authors and Editions Quoted" — apparatus decisions (keep combined? separate index?) belong to Phase 2, with the owner's ruling.


## Phase 1, batch 1 — provenance character (2026-12-09)

Method: the original's text is the PaddleOCR extraction of the printed book (`original-ocr.json` from the parent Dropbox folder; 262 pages, ~93,100 words, saved locally as `original-book.txt` with page markers). Sampled comparisons at the Preface, Ch. 1, and Ch. 2, plus whole-file measures.

- **E-01 (provenance).** The markdown is a **reworking, not a transcription** — the same character as the exercises file. Evidence: the Preface opening is verbatim against the printed book; Ch. 1 opens with new section apparatus ("A Thesis, Not a Topic") and new commentary prose; Ch. 2 opens with an added Burgess epigraph and new commentary. Original exhibits are retained (e.g., Ch. 1's list of style adjectives appears in both). Whole-file length: markdown ~121,400 words vs. printed book ~93,100 (≈1.30×; the OCR count is approximate).
- **E-02 (open).** The scan is named "original no appendix": whether the printed book contains an appendix that both the scan and the markdown lack is to be settled from the printed Contents and the PDF.


## Phase 1, batch 2 — alignment and first logic findings (2026-12-09)

Alignment method: markdown word counts are exact (by chapter line ranges). Printed-book counts use the book's own Contents page numbers with the scan offset (+8 pages of front matter; verified at five chapter anchors). Retained share = % of markdown paragraphs (≥30 words) whose opening 10-word shingle matches the printed text near-verbatim (OCR noise makes this a floor, not an exact figure).

| Section | MD words | Printed words | Ratio | MD paras retained |
|---|---|---|---|---|
| Preface | 1,478 | 1,477 (scan pp. 3–6) | 1.00 | 100% (15/15) |
| Ch. 1 | 4,721 | 5,104 | 0.92 | 7% |
| Ch. 2 | 9,041 | 9,904 | 0.91 | 33% |
| Ch. 3 | 9,253 | 5,147 | 1.80 | 29% |
| Ch. 4 | 5,025 | 4,324 | 1.16 | 36% |
| Ch. 5 | 6,831 | 5,391 | 1.27 | 42% |
| Ch. 6 | 7,782 | 4,637 | 1.68 | 32% |
| Ch. 7 | 7,855 | 5,981 | 1.31 | 28% |
| Ch. 8 | 1,605 | 3,212 | 0.50 | 10% |
| Ch. 9 | 7,011 | 5,293 | 1.32 | 42% |
| Ch. 10 | 7,405 | 6,793 | 1.09 | 46% |
| Ch. 11 | 7,709 | 5,036 | 1.53 | 44% |
| Ch. 12 | 2,371 | 4,921 | 0.48 | 19% |
| Ch. 13 | 8,046 | 6,500 | 1.24 | 29% |
| Ch. 14 | 8,895 | 7,022 | 1.27 | 43% |
| Ch. 15 | 7,067 | 3,137 | 2.25 | 27% |
| Ch. 16 | 9,901 | 8,564 (scan ends inside the chapter) | 1.16 | 26% |
| Bibliography-Index | 9,733 | not in scan | — | — |

Overall: ~34% of the markdown's paragraphs are near-verbatim 1971 text; the rest is new or rewritten prose. Preface essentially verbatim; Ch. 1 the most thoroughly rewritten (7% retained at near-equal length).

- **E-02 RESOLVED.** The scan ends inside Ch. 16's final movement and contains **no Bibliography-Index at all**; the printed Contents (scan p. 7) lists Preface, Chs. 1–16, and the Bibliography-Index — no appendix exists. The scan's "no appendix" name is a relic. Verifying the Bibliography-Index and Ch. 16's ending requires the 266 MB PDF.
- **E-03 (completeness).** Chs. 8 and 12 are skeletal in the markdown: half the printed length or less, few sections (Ch. 8: four headings; Ch. 12: three), low retention. With the file's own `#inprogress` tag, these read as unfinished reworkings. Phase 2 decision: complete them, or accept the compression.
- **A-01 (framework divergence, the central cross-book item).** The main book teaches **four kernel types** (Type 1 Be, Type 2 Linking, Type 3 Intransitive, Type 4 Transitive with three sub-patterns). The revised exercises book teaches **six basic patterns**, with ditransitive and complex transitive as coordinate patterns. Substance largely compatible; presentation and terminology diverge. Harmonization is the owner's Phase 2 decision.
- **A-02 (terminology divergence).** The main book uses *equative* in the 1971 general sense ("the equative clause (predicate nominative), which joins two different expressions for the same referent"; "an equative clause (one that says *X is Y*)"). It has **no** classifying/specificational apparatus and no reversal test (0 uses of either term). The exercises book's Ch. 2 draws exactly those distinctions. Same decision class as A-01.
- **A-03 (doctrine divergence).** Ch. 11 adopts Seright's broad definition of the appositive ("ANY structure in ANY function which, in addition to modifying or renaming an antecedent, will also SUBSTITUTE for that antecedent"), presented as "perhaps the most useful," with the breadth debated openly in the chapter. The exercises book's doctrine is narrower (NP renaming, plus the sanctioned appositional-adjective extension). A deliberate stance, logged for the owner's ruling, not scored as an error.
- **Terminology census.** The main book's term set is the 1971 set: *fused relative* 0, *expletive* 0, *cataphora* 0, *content clause* 4, *subordinate* 23, *appositive* 173, *passive* 205, *complement* 72. Several glossary-standard terms of the exercises book simply do not exist here yet.
- **P (additions).** 14 headings book-wide carry `***` bold-italic markup inside the heading (all three of Ch. 12's section headings among them).


## Phase 1, batch 3 — cold pass, verified claim by claim (2026-12-09)

An independent cold reader prosecuted Chs. 2, 8, 9, 13 against the STYLE_GUIDE. Every claim below was re-verified against the baseline before entry (counts re-counted; passages re-read). CONFIRMED unless noted.

### B/D — errors in the markdown's own analysis (fixable in Phase 3)
- **B-01 (counts, Ch. 2).** Hughes's four clauses ("Autos honked. Trees rustled. People passed. Arnie went out.") total **9 words**, not "eleven words" (line 621; a second "eleven words" claim at line 1472 awaits its own check).
- **B-02 (counts, Ch. 2).** Murry's infinitive exclamation counts **43 words**, not "twenty-eight-word" (line 924).
- **B-03 (counts, Ch. 2).** Hemingway's indictment sentence counts **41 words**, not "thirty-four-word" (line 950). (*It must be won* = 3 words ✓.)
- **B-04 (counts, Ch. 2).** Hayter's sentence counts **49 words**, not "forty-six-word" (line 1093); the rewrite (line 1097) counts 25 words, so it "cuts twenty words" (line 1099) understates a saving of 24. The "thirty-seven-word noun phrase" sub-claim is CORRECT (verified).
- **B-05 (counts, Ch. 2).** Rebecca West's sentence totals 43–46 words in full; the claim of "sixty words of setting" around *she sat* (line 1083) is impossible as printed.
- **B-06 (counts, Ch. 13).** Jackson's verb list — shout, intone, exclaim, remark, shriek, reason, holler — is **seven** verbs, not "eight energetic verbs" (line 5795).
- **D-01 (misdescription, Ch. 13).** Line 5781: "the subject *so much* begins the sentence" — Churchill's sentence begins with the fronted adverbial *Never in the field of human conflict*; Ch. 9's own treatment says so correctly.
- **D-02 (mislabel, Ch. 9).** Line 4111: of the Mills passage's "three subject–auxiliary inversions," two are copula inversions (*are human affairs…*, *is this order possible*) = subject–verb (full) inversion; only *can it…* is subject–auxiliary. Contradicts the chapter's own table and STYLE_GUIDE §1.4.
- **D-03 (cross-reference, Ch. 2).** Line 1101 roadmap: "Chapter 5 addresses **prepositions**" — prepositions is Chapter 6; Ch. 5 is Adjectives and Adverbs.
- **D-04 (internal inconsistency, Ch. 2).** *I am no thaumaturgist* is exhibited as an equative kernel (line 438) and called "a negative transform" at line 446 (and in Table 2) — both cannot stand.
- **D-05 (analysis gaps, Ch. 2, moderate).** Merton analysis (line 814) calls the passage "deadpan Type 1 equations" with "a single absurd transitive clause," never mentioning the passive *had been brought up* the passage opens with. Waugh note (line 836) says "two descriptive clauses with elliptical *be*" where the first clause's *be* is explicit (*are*). Lewis note (line 852) counts "four" *be*-statements where the passage has five predications (four only if the elliptical *[was] not like Jane* is folded into the first).
- **D-06 (table mismatch, Ch. 13, moderate).** The §1 summary table (lines 5558–5560) reduces the example's subject to "*the department*" and the *by*-phrase to "*by the department*," dropping *everyone in* from both.
- **D-07 (coherence, Ch. 9, moderate).** Christensen's "24.47 per cent" cannot arise from the sample as described (200 sentences → multiples of 0.5%). Lawrence's counts, said to "show the usual proportions" (line 3923), put sentence-opening coordinators at 80/439 = 18.2% against the chapter's own general figure of nearly 7%.

### The equative complex (extends A-02)
- Ch. 2's equative section (lines 424–446) exhibits as equative: *The child had been father to the man* (specificational by the house test — the exercises glossary's own paradigm of specificational), *This is a novel* (classifying), and the thaumaturgist denial (D-04). Line 924's *It is a miracle* and line 838's "Type 1 equation" for *it was a hobbit-hole* repeat the mislabel. Genuine equations in the same chapter (*That is Ted*; the metaphor cases) are labeled correctly — the distinction is applied intermittently. This is A-02 at passage level: if the owner harmonizes the taxonomy (Phase 2), these are the passages that change.

### P — production (additions)
- **P-01.** Ch. 8 ends mid-quotation: its last line (3904) is the truncated Márquez sentence "> Many years later, *as he faced the firing squad*," with the Mid-Branching section left without a completed example or close. (The sentence is quoted in full in Ch. 9.) Compounds E-03.
- **P-02 (X-1).** Attribution format splits the book: Chs. 2, 8, 13 italicize entire attributions (author, work, page — e.g. lines 428–444), against STYLE_GUIDE §3; Ch. 9 conforms (author plain, work italic). A book-wide attribution audit is required in Phase 3.

### Verified correct — cold pass (do not "fix")
- Ch. 2: the Agee passage's nine clause-type annotations, each re-derived, all correct; *Call me Ishmael* as complex-transitive; the Type 2/Type 3 *growing* pair; the Nabokov monosyllables; *He loved Big Brother* (four-word transitive), *124 was spiteful* (three words), *He bled* (two-word intransitive); the metonymy/synecdoche distinction. [One item formerly on this line — *"Her answer was ice" at four syllables* — was STRUCK 2026-12-09: the vetting recount is correct, the sentence has FIVE syllables; the text now reads "in five syllables." Do not restore the four-syllable claim.]
- Ch. 8: the three-family clause table (incl. *if* in both families, as §1.3 requires); the Gatsby four-clause analysis (adverbial / content / relative all correctly distinguished); the zero-relative analysis; the MacLeish counts.
- Ch. 9: the four-row inversion taxonomy table matches §1.4 exactly, including existential *there* as "not strictly an inversion"; Waugh, Burgess, Angoff, McCarthy/Moore, Joyce, Updike, Capote, Furlong, Rexroth/Watkins analyses all re-derived and correct; the Márquez opener and Gordimer dangling analyses correct; internal count consistency (1-in-300; 25 × 40 = 1,000).
- Ch. 13: the Jespersen correction (tense-matching; *become* refused as a passive auxiliary); the concealed, prepositional, and bare passives, all correctly analyzed; the causative *got himself transferred* correctly excluded; §5's misidentification table, every row re-derived, all correct; the Pounds paragraph's "four passives"; the Declaration pair; *It was alleged by the committee that…* Ch. 13's taxonomy applies the house distinctions with precision wherever invoked.
- Low-confidence flags noted, not scored: *into her arms* as terminal adverbial vs. complex-transitive complement (Ch. 2, line 748 — grammars differ); *are concerned with* exhibited unflagged among passives (Ch. 13, line 5802).

## P — Production

## E — Edition identity, provenance, apparatus

## A — Framework errors

## B — Misclassifications and wrong glosses

## C — Rules that should be tendencies

## D — Commentary accuracy

## Verified correct — do not "fix"

## Vetting round opened 2026-12-09 (Paul's direction)

- The 266 MB printed-book PDF is now local: `original-book.pdf`, 288 pp.,
  266,147,885 bytes, SHA-256 2d2c1a68…. Final pages extracted to
  `original-final-pages.txt` (PDF pp. 258–288: end of Ch. 16 + the complete
  Bibliography-Index, which begins at PDF p. ~265). E-02's verification gap
  is closed — the Index and Ch. 16's ending can now be checked against print.
- Outstanding cold-pass flag resolved: Ch. 3's "eleven words back" (Howe
  appositive sentence) is CORRECT — *He* is word 1, the appositive begins at
  word 12. Not an error; do not "fix."
- Four parallel literature passes launched against CGEL / SI / Quirk / AEG /
  RG / Williams, cross-checked against the aligned exercises book:
  Chs. 1–4, 5–8, 9–12, 13–16 + Bibliography-Index. Findings land in
  `research/main-ch*.md`; no edits authorized in this phase.

## Literature vetting COMPLETE 2026-12-09 — see MAIN_BOOK_VETTING.md

Four passes (research/main-ch01-04.md, main-ch05-08.md, main-ch09-12.md,
main-ch13-16.md) tested every chapter against CGEL/SI/Quirk/AEG/RG/Williams
and the aligned exercises book. Headlines: kernel Types defensible (A-01
stays an owner's decision); equative umbrella confirmed wrong vs CGEL
§5.5/Quirk §10.20 (A-02); Seright three-way comparison delivered (A-03);
Ch. 13 the most authority-conformant chapter in either book; middles absent
(33 census hits, 0 grammatical); Ch. 7/Ch. 6 ahead of the exercises book;
Ch. 8 re-founded (not merely short); Ch. 12 skeletal with the printed
imperative taxonomy and leading-question series dropped; Bibliography-Index
a faithful but unrevised 1971 transcription (11 quoted authors missing,
~21% of a 48-entry sample stale, 16 mangled continuations); the printed
Index of Terms (pp. 277–288) is ABSENT from the markdown — intake note
corrected. New hard errors: ice syllables 4→5 (line 492; the Phase 1 cold
pass's "verified correct" was itself wrong — corrected), Graves line 867
(two sub-claims), Baldwin nine *and*s (line 3770), 24.47% impossible,
Lawrence 18.2% framing, King *when*-clauses ten (Chs. 10 and 15), Gatsby
close 4/10 words, Krook 64, Bailyn 74, McCarthy 8 items, Gettysburg lemma
label; NEW CLASS: 4 wrong chapter cross-references (Chs. 13/14/15/16);
Mills mislabel provenanced as a reworking error. Eight Phase 2 decisions
put to Paul in MAIN_BOOK_VETTING.md. No edits made.

## Phase 2 rulings — ADOPTED IN FULL 2026-12-09

Paul adopted the ruling sheet's recommendations in full (all eight
decisions plus the fold-in items): (1) kernels — keep the four Types with a
bridge note to the six patterns; (2) equative — rewrite on the aligned
model; (3) Seright — stated house position; (4) Ch. 8 — commission the
scoped merger; (5) Ch. 12 — complete from print; (6) back matter — restore
the Index of Terms, revise the Bibliography-Index (add 11, repair 16,
prune stale), keep combined; (7) error ledger — authorized as one batch,
including striking the "Her answer was ice — four syllables" certification
in the Phase 1 do-not-fix list above (superseded: five syllables);
(8) middles — add a short Ch. 13 treatment plus a ditransitive-passives
note. Phase 3 drafting is underway: Ch. 8 merger and Ch. 12 completion
drafts, back-matter draft, and the scripted fix list; one applied batch,
one rebuild, per the sheet.

## Phase 3, Part 1 — APPLIED 2026-12-09

The scripted batch of PHASE3_FIX_LIST.md (44 count-asserted replacements,
working/apply_phase3_part1.py) is applied to the working copy: the
equative rewrite (new § heading "Tautology and the *Be* Relations"; the
passage sorted by the reversal test, exhibits verbatim), the kernels
bridge note, the Seright house-position note, the Ch. 13 middles
subsection and ditransitive paragraph, all 22 error-ledger items, all 4
cross-references, and fold-ins G1–G9. Diff audit: 92 changed lines, every
one an intended region, nothing else touched. Working copy now 783,495
bytes, SHA-256 1f825664…; pre-Phase-3 copy archived. Two vetting
paraphrases (Graves, Baldwin) proved loose against the text at
application; the count-asserted script caught both before writing, and
the fix list's E3 was corrected to the actual sentence. The Ch. 15 §1
cross-reference (X4) was confirmed at line 6783 only after a full-line
read — an earlier truncated grep nearly discarded a true item.
Remaining: Part 2 (Ch. 8 replacement, Ch. 12 insertions, back matter)
and Part 3 (attribution audit; census contradicts the P-02 note — see
the fix list's adjudication 8).

## Literature review (beyond the shelf) — received 2026-12-09

Paul commissioned an extensive literature review past the five reference
grammars; the report (52-item bibliography, A/B/C verification flags) is
at ~/workspace/research_notes/grammar-as-style-main-book-literature-re-20261209-1408/report.md
and on the page "Grammar as Style — Literature Review." Findings with
Phase 3+ consequences, none applied without source verification:
(1) Biber & Gray's register/compression findings cut against the
Christensen maturity model behind Chs. 2/3/10 — a reframing candidate,
not an error; (2) cohesion (Ch. 15) — the cohesion/coherence distinction
and the Coh-Metrix null result qualify the chapter's apparatus as
description, not quality doctrine; (3) iconicity (Ch. 16) — Haiman's
typological claim and Tufte's stylistic "syntactic symbolism" are
different claims and should not be presented as one (the basis sentence
added in Part 1 is consistent with this); (4) copulars — the wider
literature treats reversibility as a heuristic, not a diagnostic
(Higgins taxonomy stable, analysis contested); the Phase 3 rewrite
follows CGEL and stands, but a softening note is a candidate for a
future round in BOTH books, since the exercises settlement uses the same
test; (5) reception — Moe 2018 (Style) is the key recuperation; the
book's lineage is pedagogical (Christensen → sentence combining →
rhetorical grammar → Myhill), not a continuous scholarly tradition.

## Phase 3, Parts 2–3 — APPLIED 2026-12-09 (Paul: "Apply Part 2 and the attribution audit")

**Part 2a — Ch. 8 replacement.** The merger draft's chapter (264 lines) replaced
the surviving 99-line chapter; everything outside the chapter verified
byte-identical. The print italics in the Cousins and Frye passages (adjudication
5) were restored. The Márquez sentence stands completed from the book's own
later chapters, with its *as*-clause italic as the draft gives it.

**Part 2b — Ch. 12 completion.** All nine blocks inserted at their anchors
(304 lines), editorial brackets stripped. The three OCR flags were resolved
against the printed pages before setting (pp. 183–185, read from page images):
the Wright quotation truncates IN PRINT with ellipses — set as "You will find
that. . . ."; Russell's "weight" is the printed chapter's own reading — kept
(the published Russell text was not consulted; print is this book's court of
appeal); Blackmur's "Roualt" and "LaChaise" are likewise print's own spellings —
kept. Lockridge's footnote was recovered from print and set: "And so on
through twenty-seven more imperatives on the same page.—Editor". Editorial
choices: Block 5's Glazer continuation stands at Block 5 (the series is split,
3 + 5, as the markdown had it); Block 7 inserted whole, its cross-reference
brackets removed; Block 8 inserted whole at its printed position and the
Exclamatory section's two-sentence excerpt left standing with its analysis —
a known, deliberate redundancy. Block 1 added without trimming the markdown's
paraphrase of the first hazard.

**Part 2c — Back matter.** 17 repairs (the 16 mangled continuations plus the
stray ">" on the *Time* lead); the *On the Contrary* publisher restored to
print's "Farrar, Straus & Cudahy". The five inherited misspellings repaired to
the text's own spellings (Belloc, Krieger, Tolkien, Woollcott, Wiley).
PRUNES RE-ADJUDICATED against the post-restoration text: the draft list was
compiled against the pre-restoration book, and the Ch. 8/Ch. 12 restorations
brought 29 of the 135 candidates back into the text (the Alsop, Gilbert Chase,
Hofstadter, Spooner, Lasky, Morton, Pattee, Lemon and Ridley exhibits in Ch. 8;
the Clark, Cousins, Frye, Harshbarger, McElroy, Miller, Rahv, Schechner,
Shapiro, Tillich, Tindall, Tuve and Tyler exhibits in Ch. 12; Geismar's
*Writers in Crisis*, Green's "Image-Maker," Houghton's *Victorian Frame of
Mind*, the Mortimer and Nabokov continuations, Updike's *The Same Door*, and
Abrams's Glossary — the last cited in the text under its later title, *A
Glossary of Literary Terms*). 106 entries pruned. One orphan caught in
verification: pruning Lewisohn's *Anniversary* lead left *Expression in
America* as a continuation inside the Lewis block; a Lewisohn lead was
restored for it. 14 author additions inserted at their alphabetical slots (17
entry lines: the 11 missing authors plus Kafka, Austen and Strunk), in
minimal form carrying only data the text establishes, except Halliday &
Hasan, completed with the standard edition (London: Longman, 1976).
McCormack and Ellmann stand as discussion-only entries under a headnote that
speaks of authors "who are quoted" — the tension is recorded, not resolved.
The Index of Terms was appended after the Bibliography-Index (276 entry
lines, printed pp. 277–280): the draft's ⚠ flags resolved as printed, with
"Imitation. 252–254" normalized to the index's own comma and the
companion-book *See also* note kept. Bibliography-Index now 571 entry lines.

**Part 3 — Attribution audit (P-02 closed).** Fresh census: 403 standalone
fully-italic attribution lines book-wide (the register's original chapter
distribution was wrong and is superseded). Converter with an exception list;
the full 401-line conversion table was reviewed line by line before
application; 401 lines converted (395 unique) and 8 hand-fixes applied
(King's doubled period; the King James Version and the Declaration's year set
roman; the Harris edition note taken out of the italics; *Design*'s date set
roman; the two "Foreword to" citations recast; the Elks organization set
roman). Two title-only lines (a Graduate School announcement; the "day of
dappled seaborne clouds" caption) remain italic by design — there is no
author to set roman. Final census: no author attribution stands fully italic.

**Verification.** Global diff audit against the pre-Part-2 copy: every changed
hunk falls inside Ch. 8, Ch. 12, the back matter, or an attribution line —
zero unexplained hunks. Working copy: 840,008 bytes, SHA-256 124369a6…
Remaining for Phase 3: the rebuild and the six-step verification ending in
the cross-book comparison (incl. the Commager punctuation divergence).

## Application of the REVET ruling sheet and DEEP supplement — APPLIED 2026-12-09 (Paul: "Adopt both sheets' recommendations in full")

Applied in four stages under Phase-3 discipline (count-asserted scripts; every abort before writing). Pre-application archive: `archive/GAS-2.1-working.pre-revet-deep-2026-12-09.md` (SHA-256 124369a6…, identical to the Phase 3 final). Final working copy: 895,722 bytes, SHA-256 c5f1548b380e43577c13630d22e6e485de84ce33a3f1ef01897e7e18c1f64c3d.

- **Stage 1 (REVET Groups A+B): 325 edits.** Ch.12 scaffolding deleted (A1); Austen refiled after Auden (A12); King entry inserted (A13); 219 attribution lines normalized (A17/A18); British-spelling sweeps A15/A16 (47 line-targeted replacements); equative propagation B1–B8.
- **Stage 2 (REVET Group C): 33 count-asserted replacements + 7 house-style cleanup fixes on the inserted prose.** Editor's Note inserted before the Preface (C7, four heads); Index of Terms headnote (C8); Bibliography-Index headnote amended (C9); Cousins/Frye italics completed from rendered printed pp. 123–124 — print italicizes substantially more than the copy carried, in both passages (C12); Russell "weigh" (C20); "Exclamative" regularized in headings only (C19).
- **Stage 3 (Supplement Groups A+B + incorporated items): 82 distinct edits.** Stranding taxonomy rebuilt on CGEL Ch. 7 §4.1's eight constructions (B1, superseding REVET C2); Ch.12 Type 2 exhibits (Empson, Rosenthal, Cox) transcribed from 300 dpi renders of printed pp. 182–183 and inserted (B9 Part 1); the p. 179 rhetorical-question passage restored verbatim (B8, verified character-for-character); Thurber continuations re-headed (A16); Morrison "seven ties" stands — REVET C11 reversed; only the derivation was completed, naming *spite* (reiteration) as the seventh tie (B12 companion).
- **Stage 4 (Supplement Group C): 16 diagram emulations inserted** (A-E3, A-E4, A-E5, A-E6, A-E9, A-E12 conformed into Ch.12's existing table, A-E18, A-E19, A-E23, B-E19, C-E09, C-E10, C-E13, C-E14, B-E3 re-set, D-E5 re-set, D-E1), the Duffley addition in Ch.4 (C3), and decisions C4, C5, C6, C9, C10 applied. C7 and C8 were discharged in Stage 2.

### Continuation audit (supplement C2) — census after repair
Re-run of `research/audit_continuations.py` on the final copy: **572 entry lines — 412 leads, 160 continuations, 0 orphans with no lead.** Seven orphan blocks were found by the audit; all repaired by re-heading the block's first continuation as a full lead (the pruned stale leads were NOT restored): Goldman (Stage 4), Hemingway (Stage 4), Hersey (Stage 4), Huxley (Stage 4), Wilder (Stage 4), Thurber (Stage 3 A16), Wimsatt (Stage 2 C9). Frame note: the audit's 572 total is one line more than the supplement's 571 frame — unexplained by any defect; likeliest a Phase 3 addition counted differently.

### Reconciliations and adaptations (recorded, not silent)
- **Wimsatt form**: Stage 2 converted the first orphan continuation into the full-form lead "Wimsatt, William K., Jr., *The Prose Style of Samuel Johnson*…"; the audit spec's proposed form was the printed index's "Wimsatt, W. K., Jr.,". The Stage 2 form stands (it matches the book's other full-form leads); *The Verbal Icon* remains a continuation beneath it.
- **C16 (Ch.8 attribution pages)**: no page number is establishable for the Gatsby, Orwell, Thoreau, Márquez, or McCarthy exhibits from the specified sources (absent from original-book.txt; the Bibliography-Index's quoted-at pages are 1971 book pages). No text change. The cross-chapter unevenness (p. 3 cites elsewhere in the book) is flagged for Paul's convention ruling.
- **C15(ii)** was superseded in form by supplement B6; B6's restated boundary note carries the boundary-case substance.
- **Stage 3 adaptations**: A2's scope note set as grammatical sentences; A15's Christensen base adapted to the current sentence from print; B4's "the more striking inversions" recast neutrally ("departures") because the sentence also covers a genuine inversion; B6 companion 2 dropped the "We need not settle the dispute" sentence; B11's LGSWE paragraph anchored at the §6 register claims (the supplement's site) rather than §1; B14 limb 2's closing conformed to "into three words"; B16 limb 3's optionality wording composed on the spec's instruction; B17's Spark and Lawrence analyses inserted as following paragraphs; I-C10.59(a) set as a following paragraph; I-C11.42 as an insertion after the Consumer Reports attribution; I-C11.49 anchored after the Bennett attribution; the Jespersen note's *become* half not duplicated (the paragraph already carried that correction); B9 Part 1 did not separately restore print's Empson framing sentence (the book's restored framing paragraph already carries it in adapted form).
- **Stage 4 placements**: B-E3 set in Ch. 3 per the re-set spec, with a one-line cross-reference from Ch. 5; C-E09 set as a display in §3 and Stage 3's B11 prose paragraph in §6 left standing (the display adds the Fiction row and per-million framing; no figure is stated twice in the same section); D-E5's wounded-snake scansion is marked in the text as constructed for this book on Attridge's rules; A-E9's last column head reads "Present" per the second pass; C-E09's source line carries printed p. 476 (PDF p. 499); C-E13's Conversation share cell is struck, per the second pass.
- **A31 count discrepancy**: 17 Phase 3 addition lines were found and normalized in Stage 1, against the REVET sheet's "16 entry lines" (the sheet's figure came from the second pass's recount; the 17th is one of the Austen/Didion continuation lines).
- **A6 silent repairs (no text change; the copy is right, print wrong)**: Frame, *Scented Gardens* (print: *Flowers*, internally inconsistent); Orwell's "Middle White" (print p. 89: "Widdle", page image checked); Capote's "A Christmas Memory" (print p. 92: "A Christmas Morning").
- **C22/Q1 record-only items, examined and closed**: reversibility-as-heuristic (literature review; the Phase 3 rewrite follows CGEL and stands); the stylist's Ch.8 notes; "older than Chaucer" (no pinpoint on the shelf); Birner & Ward (its conditions were in fact applied in Stage 3 B16 limb 2); the Ch.1 roadmap table.
- **Withdrawn items were NOT applied**, per the supplement: the 5 WRONG and 18 OVERSTATED deep-pass items (incl. Steiner chiasmus and the Blackmur exclamative — the book stands on both).

## Incorporation round — APPLIED 2026-12-09 (Paul delegated the decisions: "It's all up to you to decide, but you need to make the best decisions")

Sentence-by-sentence audit of the whole book (107 X findings), two harvests of the full reference shelf (grammars + stylistics), and the eight-book new batch, all cold-checked by a second pass (`research/round2-second-pass.md`, which governs wherever it corrects a first pass). Applied in seven stages under the same count-asserted discipline (every edit's old string asserted at its expected count against the then-current text; every script aborting before writing on a failed assertion; the file never half-written). Pre-incorporation archive: `archive/GAS-2.1-working.pre-incorporation-2026-12-09.md` (895,686 bytes, SHA-256 ff825908…). Final working copy: 961,276 bytes, SHA-256 aac6256de0ecd20b56787df5e032d0842b0bfb0c2211faa068b4eb0c332bfc30.

- **Stage 1 (sentence-audit X fixes): 124 edits.** All X items rated CONFIRMED (96) or CONFIRMED-WITH-CORRECTION (7) by the second pass, in the second pass's corrected form. Includes the repairs to the previous application's own inserted prose: the Ch.13 "three facts" sentence rewritten to LGSWE Table 11.9's actual figures (short dynamic merely *ties* short stative in conversation; long passive ≈1 in 5 in news, ≈1 in 9 in academic prose, "roughly one in seven" retained only as the explicitly labelled pooled figure); the D-E5 Camilla row's beats re-placed under Attridge's rules (on *-o'er / -bend- / corn / skims / -long / main*); the Ch.12 seams (Block 6 wording reconciled with the new definitions at both sites; Type 3's "scientific certainty" qualified; Stevenson hazards and the doubled *Let there be light* de-duplicated by cross-reference; the unclosed-dash splice closed; the bias paragraph's em dashes set unspaced); the Ch.8 LGSWE caption set to the second pass's version (Fig. 8.11's axis is noun phrases per million words *in thousands* — the audit's own prescribed fix misstated the scale and was not used); the Bibliography-Index headnote sentences corrected (added entries carry no 1971 page references; four carry no date). X1-10 (rated OVERSTATED) applied only as a light softening of the Ch.1 roadmap sentence. The 3 DISCHARGED items verified and skipped — see the X13-3 note under Self-audit below.
- **Stage 2 (new-batch items): 7 edits.** Relative *that* verified conformed at all five Ch.8 sites by Stage 1's X8-1 (subordinator + gap account, CGEL Ch. 12 §3.5.6 / Ch. 2 §12) — no further edit needed. **C16 CLOSED for McCarthy**: the Ch.8 exhibit attribution now reads "p. 3" (Knopf 2006), as the book's own citation of *The Road* already committed. D-E1 display head softened from "exactly two ways" to Lugea & Walker's open formulation (deviation and repetition; parallelism a special type of repetition), with the conventionality limb added to its caveat and the reader-effect wording qualified; Wray's forward-projection completed at Ch.9's infinitive-opener passage; the contact-relative subject restriction hedged per Radford §7.3; prepositional passives given TAEG's register note. Skips (9, recorded in the stage spec): Radford B2/B3 (second pass: NO BEARING), the B4 stacking limb, A4, A6b, C2, C3, D2, E2 — formulation/terminology only, or expansions needing a ruling, none touching an analysis.
- **Stage 3 (harvest MUSTs): 9 edits.** GM-1 perception-verb contrast with the second pass's wording fix (the gerund-participial also passivizes: *Kim was seen leaving*); GM-2 *only* (pinpoint corrected to CGEL Ch. 6, printed pp. 587–590); GM-3 *that*-omission, prose only — no figure percentages (none are printed in LGSWE); GM-4 relative familiarity condition (CGEL Ch. 16 §5.2 [3i]); GM-5 LGSWE inversion frequencies in the second pass's page-image-verified figures, replacing the book's "gives no comparative frequency"; GM-6 CGEL's category exception at Ch.14's likeness-of-function rule; SM-1 a full "Climax" subsection in Ch.14 (Kolln's definition, Williams's five closers, the Churchill display) replacing the parenthetical apology; SM-3 Leech & Short's three sequencing kinds at Ch.16 §3; SM-2 in its downgraded form (the Halliday & Hasan §7.4.3 passage in full, plus one sentence attributing the Coh-Metrix result to McNamara, Crossley & McCarthy (2010) by name as a reported result — 26 indices, none predictive; no unattributed numbers).
- **Stage 4 (harvest SHOULDs): 55 edits** — grammars 28 (G1-S1…S6, G2-S1…S4, G3-9.3…9.6, G3-10.1, G3-11.1/11.2, G3-12.1/12.2, G4-S1…S3, S5…S10), stylistics 27 (A-1…A-6, DS-1, DS-2, B-S1…B-S5, C-S1…C-S9, D16-2…D16-6). Flagged doctrine tensions handled as qualifications, not reversals, as the harvests direct. G4-S8 set as the prose finding only — no pictogram-derived Table 10.18 readings printed as LGSWE numbers. Skips: G2-S5 (the merged duplicate of G1-S6, counted once by the harvest consolidation; the single G1-S6 edit carries the Ch.8 cross-reference) and G4-S4 (Kolln climax — already covered by SM-1; only Kolln's Trachtman/van Gogh exhibit was not carried into the Climax subsection).
- **Stage 5 (sentence audits' TOP-E items): 51 edits + 1 relocation.** All named core items applied: the catenative named in Ch.4; cataphora and end-focus/end-weight in Ch.11; hypophora and free indirect discourse in Ch.12; Halliday & Hasan extended reference in Ch.15; the Trivium typology and the Leech & Short Fig. 4.5 bracket display (text emulation) in Ch.14; Williams's priority rule at the end of the Daneš paragraph. **X15-7 applied as a relocation**: the Daneš paragraph + code block moved from between the Gettysburg lead-in and its exhibit to the end of Ch.15 §3, whose relay/constant-theme substance it names (the priority-rule sentence travels with it). Skips (16): SA4-E2 (covered by Stage 4's G1-S6), SA8-E3 (already applied as GM-3), SA8-E7-crossbook (an exercises-book divergence, expressly not a main-book defect), six display/diagram items with no settable text specified in the audits (SA2-E1/E2/E3, SA8-E1/E2, SA9-E3), and the part-file E items below each audit's TOP rank (SA5-E2, SA5-E4/E5, SA8-E4/E5/E6, SA9-E6…E9, SA13-E1/E2/E5/E7/E8, SA14 remaining E, SA16-E2/E3/E5) — considered and declined at the audits' own ranks.
- **Stage 6 (Index of Terms): 1 edit.** The wrong-way cross-reference corrected — "Cumulative sentence; *see* Left-branching" now reads "*see* Right-branching" — a factual correction to the 1971 record, recorded here as such. The CMOS form points (semicolon, lowercase *see*) stay as printed. A-F2 (3-em dashes): no action, per the finding's own terms.
- **Stage 7 (Preface X-P1): NO change.** Tufte's retained 1971 text stands; the audit's annotation alternative was not taken up. Recorded as decided.

### Decided no-changes (Stage 2 record)
The book keeps the term "voice" against TAEG's advice (the substance is identical); the book's Orwell judgment stands against Pullum's differing evaluation; Ch.6's "dead metaphor" label stands (the book's own scale already uses "conventional" alongside it).

### Self-audit of the inserted prose (the class that produced the earlier leaks)
Every new or rewritten sentence from all stages was re-checked after application. Findings, all repaired in the same pass (13 further count-asserted edits): (i) two process-language leaks — GM-2's parenthetical narrated its own pinpoint correction ("the pinpoint corrected from the harvest's…"), now simply "(CGEL Ch. 6, printed pp. 587–590)"; SA4-E4's closing sentence talked about the audit and the OCR text layer, now deleted, the qualitative register claim standing alone. A book-wide scan for process terms is otherwise clean (the three "second pass" hits are ordinary prose: "second passive", "second passage"). (ii) **X13-3 — the discharge was defective.** The item had been marked DISCHARGED on the premise that the earlier leak fixes at the same line had repaired it; verification against the audit text shows only the X13-4 STYLE_GUIDE-citation limb was fixed, and the charged analysis — "*say* and *expect* take the whole proposition, not the person" — stood verbatim, contradicted for *expect* by CGEL Ch. 14 §3 (the NP is *expect*'s object; the passive is ordinary). Repaired per the audit's prescribed correct statement: the pair is now split (*say*-type: no active object; *expect*-type: active object + catenative complement). The other two DISCHARGED items (Ch.11 X2; Ch.13 X13-4) verified genuinely fixed. (iii) British-spelling sweep over all inserted/rewritten text: 10 fixes (licence→license ×4 in this round's own prose, generalisation, internalised, analysed ×2, typologises, cancellable/cancelled). Adjudicated and left: "neighbour" in the X15-5 rewrite, whose paragraph's retained text uses "neighbour" throughout (book-wide normalization is a separate sweep, not this round's); "recognise" and one "licence" in pre-existing anchor text not written this round; "harbour" inside a quoted CGEL example; "The Theatre of the Absurd" (title). (iv) Typography: 9 straight apostrophes in newly written prose set curly; no spaced em dashes in any inserted text; the straight double quotes found in new strings are all carried-through retained text. (v) SA14-E2's Fig. 4.5 emulation checked against *Style in Fiction* (printed pp. 111–112): the figure's own note confirms the large-X chiasmus device; the book's display is framed in its text as an emulation set for the Hassan sentence, and stands.

### Verification
Global diff audit against the pre-incorporation archive: 214 hunk groups, every one classified to a stage item (the 12 groups the automated shingle check could not match were hand-verified to their items: SA1-E3, SA7-E1, X14-1, SM-1, and the short-token spelling/typography edits) — **zero unexplained hunks**. Total applied this round: 247 stage edits + 1 relocation + 13 self-audit repairs = 261 count-asserted operations.

### Considered and declined
Harvest COULD items (both harvests), at the harvests' own ranks: grammars ≈19 (G1 pass 6 — SI's canonical-clause definition, CGEL fused-head NPs, the LGSWE appositive-postmodifier and aspect proportions, SI's noun-lexeme proportion, Duffley's *start/begin*; G2 pass 3; G3-9.7, G3-9.8, G3-9.9, G3-11.3, G3-11.4, G3-12.3, G3-12.4; G4 pass 4) and stylistics 20 (A-7, A-8, A-9; DS-3; B-C1, B-C3…B-C8; C-C1, C-C3, C-C4; D16-7…D16-10) — two COULD items were in fact incorporated by the TOP-E route (B-C2 via SA13-E6; the Ch.15 C2 via SA15-E3). Stylistics findings B-F1, C-F1, C-F2 noted without action (A-F1 applied as Stage 6; A-F2 no action). Non-top audit E items as listed under Stage 5 skips. Nothing in this section was applied.
