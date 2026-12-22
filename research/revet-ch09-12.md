# Re-Vetting Pass — *Grammar as Style* (main book), Chapters 9–12

*Subject: the current working copy `working/GAS-2.1-working.md` (840,008 bytes, SHA-256 124369a6…, hash re-verified at the start of this pass), Chapters 9–12 only, as the text now stands after Phase 3. Read as four readers in one: PhD grammarian, scholarly editor, publisher, stylist. Reports only — nothing in the book or any control file has been edited.*

*Authorities, in order of weight: STYLE_GUIDE.md (house logic); CGEL (court of appeal) and SI/Quirk/AEG/RG in `~/workspace/book-project/reference/`; the literature review (Birner & Ward on inversion; B-flagged items treated as leads, not verdicts); MAIN_BOOK_VETTING.md and ISSUE_REGISTER.md (fixed items checked for landing, not re-reported as new); `research/ch12-completion-draft.md`; the 1971 printed text in `original-book.txt` for every quotation check. Every numerical claim in the four chapters was re-derived.*

*Classes: (a) hard error — counts, percentages, mislabels, cross-references; (b) doctrine conflict; (c) internal inconsistency; (d) style/consistency; (e) publisher-level.*

---

## Findings

### 1. (e)/(c) CRITICAL — Chapter 12 still contains the completion draft's scaffolding, including the drafter's closing note, as book text

The nine restored blocks went in with their draft furniture attached. Standing in the chapter as finished text:

- Line 5578: " — Stevenson's two hazards (Interrogative, opening)" — and the same block-label pattern at 5608 (" — The interior question in fiction: the exhibit series"), 5641, 5685, 5698, 5718, 5780, 5927 (" — The closing cohesion passage (Blackmur)"), 5981 (" — The exclamation collection"). These lines sit in the text like stray attribution lines; a reader cannot parse them as anything.
- Line 5643, verbatim: "**Anchor:** follows Block 2 (same markdown anchor: “The questions create movement because each advances the thought; question marks alone would not do so.”)" — pure drafting apparatus, referencing "Block 2" and a "markdown anchor."
- Lines 6007–6017: the chapter **ends** with "## Closing note — what was restored, adapted, and left unrestored" — the drafter's memorandum, printed as the chapter's final section. It speaks of "Paul's ruling and the vetting," "OCR flags carried in the blocks (verify against the printed page before setting)," items "judged unrestorable, and not drafted," and "the fix list." No reader of the book can be allowed to meet this. (The genuinely book-worthy concluding paragraph — "Interrogatives, imperatives, and exclamatives are most revealing when considered at three levels…" — stands at line 6019, *after* the memorandum, so the chapter's real ending is buried behind it.)

The Part 2 application stripped bracketed notes ([Drafter's note…] lines) but not these unbracketed furniture lines, and the global diff audit classified the region as intended. **Proposed fix:** delete lines 5578, 5608, 5641, 5643, 5685, 5698, 5718, 5780, 5927, 5981 and the whole closing-note block (6007–6017), leaving line 6019's paragraph as the chapter's ending. This is the single most serious item in this pass: as the text stands, Chapter 12 cannot be built.

### 2. (a) Chapter 9's closing section sends the reader to the wrong chapter for the passive — a cross-reference the reworking itself introduced

Line 4545: "Finally, there is a kind of fronting that belongs as much to **the next chapter** as to this one." Line 4553: "…an avoidance that, **as the next chapter will argue**, need not be nearly so scrupulous as the textbooks suggest." The next chapter is Chapter 10, *Free Modifiers: Branching*; the passive is Chapter 13, and the argument referred to is Chapter 13's. Provenance checked against print: the 1971 text reads "a kind of inversion that has to do with **the chapter on the passive** and will help us into it" (original-book.txt, Rexroth passage) — print names no "next chapter." The false reference is the reworking's own wording, and it escaped the earlier audit that caught four wrong cross-references in Chs. 13–16. **Proposed fix:** "the chapter on the passive" / "as the chapter on the passive will argue," restoring print's formulation.

### 3. (a) Chapter 10's last sentence promises a treatment the next chapter does not contain

Line 4992: "One free modifier, the nominative absolute, has appeared throughout this chapter without receiving the separate attention its flexibility deserves. **It is the subject of the next.**" The next chapter is Chapter 11, *The Appositive*. The absolute receives no separate treatment there — it is mentioned once in passing (line 5047, as something the broadest definition of apposition "takes in"). The sentence is inherited from the baseline (baseline line 4819), but it is false in the book as it now stands. **Proposed fix:** delete the final sentence, or replace with an accurate pointer (the absolute's fullest treatment is in this chapter itself and in Chapter 11's opening survey).

### 4. (b)/(c) The new existential/presentational *there* paragraph (Ch. 9) states the split half-correctly, misstates its mechanism against CGEL, and is contradicted later in the same chapter

Line 4270: "The sentences above are **existential**: *there* is a dummy, the verb is *be*, and the clause asserts that something exists. The Tolkien sentence below is **presentational**: *there* keeps a trace of its locative force, the verb is one of existing or appearing in a place, and the clause does not merely assert a hobbit but sets him on the scene. Modern grammar (CGEL §6.3) keeps the two apart; this book follows it."

What CGEL actually says (Ch. 4, §6–6.3): existentials "have *be* as the verb," presentationals "have some verb other than *be*" — **and both take dummy *there***. §6.1 is explicit that in these constructions *there* "has been bleached of its locative meaning and reanalysed as a pronoun"; the "clear split" CGEL draws is between dummy *there* and *locative* there, not between two kinds of *there* in the *there*-constructions. So:

- The verb test the paragraph applies to its two exhibits is CGEL's and the exhibits are correctly sorted (*are/is/was* → existential; *lived* → presentational — CGEL §6.3's verb list includes *live*). That part stands (see Verified-Correct list).
- But "there keeps a trace of its locative force" attributes to CGEL the opposite of its analysis. In Tolkien's sentence the locative element is the fronted PP *In a hole in the ground*, not *there*.
- The chapter then misapplies its own distinction. Line 4286, on the Mills passage: "…and **an existential *there* closes the series** — *there exists a free and knowledgeable public*." By the paragraph's own verb test, and by CGEL §6.3's own example [35ii] ("Between the two candidates *there exists* a great deal of antipathy," listed as presentational), *there exists* is **presentational**, not existential. Line 4268 blurs the line the other way: "The verb after *there* is usually a form of *be*, but verbs of existing, appearing and arriving also serve" — under the split, those non-*be* cases are not the existential construction with other verbs; they are the other construction.

**Proposed fix:** rewrite the paragraph's second half — presentational *there* is the same dummy *there* with a verb other than *be* (typically of appearing, existing, or remaining, often with a locative extension that does the scene-setting); re-label the Mills *there exists* as presentational or drop the label.

### 5. (b)/(c) Chapter 12 contradicts itself on leading and rhetorical questions — the restored print prose and the new editorial prose state opposite doctrines

New prose, lines 5714–5716: "A **rhetorical question** is used primarily for an effect other than obtaining information… an audience can still answer a rhetorical question." "A **leading question** steers the expected response… it does not make another answer impossible."

Restored print prose, a page later: line 5722, the rhetorical question is "formed strictly for effect and **to which any answer at all would be superfluous**"; line 5748, leading questions are "assuming the desired answer and **leaving room for little else**"; line 5770, the earlier leading questions "can be said **incapable of receiving a negative answer**," and "it is the very indifference of the rhetorical question to any answer at all that is its most important characteristic."

Both cannot stand. The new prose is the defensible doctrine (it is also the exercises book's settlement and CGEL-compatible); the print sentences are 1971 overstatement carried in by the restoration. **Proposed fix:** qualify the three print sentences in place (e.g. "to which an answer would *usually* be superfluous"; "can *usually* be said to…"), or add a bridging sentence acknowledging the softer modern statement given earlier in the chapter. Owner-level call, since it touches restored Tufte prose — but the contradiction is in the finished text now, not in a draft.

### 6. (b) Chapter 11 calls a clause "equative" in the loose sense Chapter 2 was rewritten to eliminate

Line 5169: "The same postponement occurs when the base clause is an **equative clause** (one that says *X is Y*) with little meaning on either side" — of Wells's *The theme is that of all Robin Hood ballads*, whose appositive then supplies the value. Under STYLE_GUIDE §1.2 and the Phase 3 rewrite of Ch. 2, a clause that gives the value of a variable is **specificational**, and a classifying clause "is never to be called equative, however definitional its intent." *The theme is that of…* + value-supplying appositive is the textbook specificational shape. **Proposed fix:** "a specificational clause (one that says *X is Y*, with the appositive supplying the value)."

### 7. (b) Chapter 10 uses "verbal appositive" against STYLE_GUIDE §1.6

Lines 4811 and 4816 (Faulkner section): "a parenthetical **verbal appositive**—*mused* restated and expanded"; "the **verbal appositive** is itself elaborated at length." STYLE_GUIDE §1.6: appositives rename a noun phrase; the one sanctioned non-NP category is "appositional adjectives"; "other non-NP material is not to be called appositive." The term is print's, and Ch. 11's Seright group 1 does license verb-for-verb apposition (*seen, watched*) — so the deeper issue is that Ch. 10 uses the term with no reference to Ch. 11's stated framework, in a book whose guide sanctions only the NP core plus adjectivals. **Proposed fix:** either cross-refer ("a verbal appositive in Chapter 11's sense") or recast as "a parenthetical verb restatement." Low cost either way; as it stands the two chapters' terminologies are unreconciled on the page.

### 8. (c) Chapter 11's practice exceeds the boundary its own house-position note states

The note at line 5087 defines the chapter's working boundary as exactly two groups: structures passing Seright's substitution test, and detached adjectivals that fail it. But §"Clauses: a boundary case" (lines 5408–5425) admits whole clauses as apposition-adjacent while conceding "the substitution test fails for the first two" exhibits — full clauses are neither group (they are not adjectivals). The section hedges ("We need not settle the dispute"), but the note's "working boundary is the two-group structure" is then not accurate as a description of the chapter. Lesser instances of the same stretch, both self-flagged in the text: Stewart's *often round ones* (line 5207: the test passes "only loosely" — "Ate from often round ones" is awkward) is nevertheless counted in §3's narrowing exhibits; the Austen extraposed *that*-clause (lines 5178–5181) is exhibited under "Renaming and defining" while the text itself grants it is "an extraposed subject rather than an appositive." **Proposed fix:** soften the note ("…is the two-group structure, with clausal explanation treated as a boundary case at the chapter's end") rather than narrowing the chapter.

### 9. (e)/(d) Chapter 12's Blackmur passage is quoted twice, nearly in full, forty lines apart

Block 8 (lines 5933–5937) quotes the whole Blackmur framework passage, ending with the two exclamatory sentences. The Exclamatory section then quotes those same two sentences again (lines 5973–5975), with the same attribution, and analyzes them a second time ("The exclamations both express an evaluation and point toward the next question") after Block 8's introduction already glossed them ("two exclamatory sentences doing double duty as transitions to the new paragraph and as topic sentences for it," line 5931). The redundancy was deliberate at application (Block 8 restored whole; the earlier excerpt left standing), but in finished text it reads as an editing accident. **Proposed fix:** in the Exclamatory section, replace the re-quotation with a back-reference ("the two sentences quoted at the end of the Imperative section") and keep only the analysis.

### 10. (d) British spellings throughout the chapters' own prose, against STYLE_GUIDE §3 (American spelling; quotations exempt)

Verified own-prose instances (quotations excluded): Ch. 9 — *honouring* (4207), *labours* (4303), *emphasise* (4480), *centre* (4553); Ch. 10 — *capitalise* (4568), *recognised* (4570), *generalisation* (4661), *organised* (4760), *italicised* (4801, 4811, 4819, 4844); Ch. 11 — *italicised* (5015), *characterisation* (5020), *emphasise* (5041), *organised* (5069), *generalisation* (5181), *centre* (5246), *summarising* (5313, 5324), *analyse* (5324), *recognise* (5423), *generalising* (5547). Seventeen-plus instances across three chapters — a class, not a slip, and the same class the exercises book's sweep cleaned. (Ch. 12's *clamour* at 5905 is inside the Steiner quotation and is exempt.) **Proposed fix:** one mechanical sweep of Chs. 9–12 own prose on the exercises model, quotations fenced off first.

### 11. (d) Attribution format still splits by chapter — the P-02 conversion normalized italics but not terminal punctuation or dash spacing

Census of standalone attribution lines in the four chapters: Ch. 9 — 80 attributions, none with a space after the dash, none ending with a period after the page cite ("…pp. 119–120"). Ch. 11 — all 61 with a space after the dash ("— J. F. Powers") and all 61 ending with a period after the page cite. Ch. 10 — 47 of 58 end with a period after the page cite; Ch. 12 — 52 of 56. STYLE_GUIDE §3 fixes the format (author plain, work italic, page plain) but the chapters visibly follow at least three local conventions. A reader comparing chapters sees the seams. **Proposed fix:** one normalization pass on terminal periods and dash spacing across the book (the Ch. 9 pattern is the cleanest candidate for house standard).

### 12. (d)/(e) Chapter 12's headings and title still carry unregularized forms

The three section headings carry markup inside the heading: "## ***The Interrogative***" (5596), "## ***The Imperative***" (5774), "## ***The Exclamatory Sentence***" (5939) — the same intake artifact class as Ch. 10's "# 3." heading (4559, already slated for the authorized artifact fix). And the chapter title's "Exclamatory" sits against the chapter's own doctrine (line 5941) distinguishing the **exclamative** clause from the exclamation mark; the vetting's recommendation to regularize *exclamative* in title and heading was recorded as an observation and never ruled on. Both items are one-line fixes but need the owner's word on the heading word. (Ch. 12 also opens its restored blocks under a title that mixes categories — *Interrogative, Imperative, Exclamatory* — inherited from print; noted, not pressed.)

### 13. (d)/(e) Print's own misreadings carried silently into the revised text — verified against print, so not transcription errors, but a publisher must decide

Checked against the printed page/OCR and confirmed as the 1971 book's own readings: Blackmur's "Roualt" for Rouault and "LaChaisse" for LaChaise (line 5933; print identical); Russell's "Let us not **weight** in grudging scales" (line 5862; print identical — almost certainly print's typo for *weigh*); Wright's quotation ending "You will find that. . . ." (line 5827; the truncation is print's own). The restoration policy (print is the court of appeal; quotations never emended on a say-so) was followed correctly. But a *revised* edition that silently reprints a misspelled painter's name and a garbled verb, with no [sic] and no note, will be read as the revision's own errors. **Proposed fix:** owner's call — correct the two proper names silently (they are facts, not readings), and either correct *weight*→*weigh* with a register note or let it stand as print's. Flagged here so the decision is made, not inherited by default.

### 14. (c) Minor internal tensions, grouped

- Ch. 9's table (line 4201) exhibits *Nor was there any normal forage* under **subject–auxiliary inversion**, while the Mills analysis (line 4284) — correctly, per the Phase 3 fix — calls the copula cases subject–**verb** inversions. CGEL licenses both labels (negative fronting triggers subject–auxiliary inversion even with *be*; fronted-PP cases are subject–dependent/full inversion), but the chapter never says why *was* changes class between the two discussions, and line 4307's blanket rule ("a negative… element placed first obliges **the auxiliary** to precede the subject") glosses over the *be* cases entirely. A one-sentence clarification would close it.
- Ch. 9, line 4092: "the seven coordinators — *and, but, for, so, or, nor, yet*" — flatly, with no caveat, in the book whose own Chapter 7 (ahead of the exercises book here) adopts CGEL's core/marginal split, under which *for, so, yet* are marginal and *for* arguably a preposition. One clause of caveat would align the chapters.
- Ch. 9, line 4251 vs. 4530–4533: quotative inversion "never *said she* except in archaic or facetious prose" — then *Complained he* (pronoun subject, *Time* 1966) is exhibited and glossed as newsmagazine affectation. The two statements can be reconciled (affectation ≈ facetious), but as printed they pull against each other.
- Ch. 10, line 4620 vs. 4612: the dangling discussion correctly restates the reader-recovery test ("an act of recovery, not a mechanical convention"), then the "practical rule" reinstates the mechanical version — a participial branch "should either stand next to the noun it modifies or be unmistakably attached to the subject." Proximity is not the house test. The summary at line 4738 gets it right ("its rule is the recovery rule"); line 4620 should be conformed to it.
- Ch. 11, line 5246: the cumulative sentence "takes centre stage in **later chapters**" — its chapter is Chapter 10, *earlier* than this one. Direction-of-reference slip of the same family as Findings 2–3.
- Ch. 12 structure: the Glazer series is split — three questions quoted and analyzed under "Questions as titles" (lines 5690–5696, where they do not belong topically), the remaining five after the Handlin warning (line 5710). It follows the print/draft order and the series is complete, but as finished text the split reads disjointedly.

### 15. (b) Chapter 9's inversion doctrine otherwise aligns with Birner & Ward — one emphasis worth the owner's notice (not an error)

The chapter's explanatory frame — fronted element given, postposed subject new, pronoun subjects barred from full inversion (lines 4207–4209, 4373, 4414) — is Birner & Ward's discourse-familiarity constraint in textbook dress, and the literature review confirms it as the field's stable result. The chapter nowhere states the constraint in its general form (preposed material must be at least as discourse-familiar as postposed material), relying on end-focus/end-weight alone. A candidate for a future round in both books, per the review; recorded here as an opportunity, not a defect.

---

## Phase 3 fixes in these chapters — landing check

- **Ch. 9 *there* split**: inserted (line 4270) — substance partly defective; see Finding 4.
- **Ch. 9 Mills mislabel (D-02)**: fixed correctly — "two of them subject–verb inversions of the copula, one a subject–auxiliary inversion" (line 4284), verified against the passage.
- **Ch. 9, E9 (24.47%)**: **the figure no longer appears.** The current text (line 4088) reads "found something before the subject in less than a quarter of them," the parenthetical "(24.47 per cent)" deleted. This resolves the vetting's D-07 definitively: 24.47% is arithmetically impossible for the stated n = 200 (multiples of 0.5% only), it was print's own figure (original-book.txt: "less than one-fourth of their sentences (24.47 percent)"), and the surviving qualitative claim is consistent with the chapter's own component figures — adverbial ≈23/100 + verbal 1/85 (≈1.18) + inverted 1/300 (≈0.33) ≈ 24.5%, i.e. less than a quarter. The claim as it now stands **can stand**.
- **Ch. 10 dangling restatement and Babbitt qualification**: both landed and now match the exhibits (lines 4612, 4738) — subject to the line-4620 residue in Finding 14.
- **Ch. 10 *it*-inversion mislabel**: fixed — Bush's sentence is now correctly called an *it*-extraposition (line 4801).
- **Ch. 10/Ch. 15 King count**: now "ten *when* clauses" (line 4708) — correct.
- **Ch. 11 Seright house-position note**: inserted (line 5087) and accurately states CGEL's stricter core (substitution preserving the sentence's whole truth); the chapter's practice mostly honors the stated two-group boundary — exceptions at Finding 8.
- **Ch. 12 completion**: all nine blocks present; attributions in house format in substance (but see Finding 11 on terminal punctuation); the Geismar exclamation collection correctly re-attributed (line 6003); the Lockridge footnote stands at line 5885 ("¹ And so on through twenty-seven more imperatives on the same page.—Editor" — print-sourced, recovered from the page image at application; the eight imperatives actually quoted count out correctly: *Break up, melt, Let there be no more legends, Let life live and death die, let there be no names; Let there be no sorrow, Let there be only the river, let there be the river*).
- **Ch. 12 negative-question-bias paragraph**: landed (line 5724) and **doctrinally accurate** — see Verified-Correct list. Its problem is only the contradiction with the restored prose around it (Finding 5).

---

## Verified-correct list — claims tested this pass that stand

**Chapter 9**
1. The thousand-sentence sample: 25 sentences × 40 authors = 1,000; 756 subject-or-near-subject openers — matches print exactly (original-book.txt).
2. Christensen components are mutually consistent: ≈23/100 adverbial + 1/85 verbal + 1/300 inverted ≈ 24.5% with something before the subject — "less than a quarter" ✓; the "one sentence in 300" for inversion is used consistently (lines 4088, 4188).
3. **Lawrence counts — fully verified against print and internally consistent.** Of 439 sentences: 50 open with *the*, 34 with *and*, 29 with *but*, 7 with *so*, 7 with *for*, 3 with *yet* (print, original-book.txt, identical figures). Coordinator openers 34+29+7+7+3 = 80; 80/439 = 18.2% — "over 18 per cent" ✓, and the text now flags Lawrence as an exception ("far oftener than the norm") against the Christensen-derived "nearly 7 per cent," so the framing the vetting questioned has been repaired and the numbers stand. Conjunctive adverbs: *hence* ×2 + *at the same time* ×2 + *in short*, *for this reason*, *that is to say* ×1 each = 7 ✓, matching print.
4. Mills passage analysis (after the Phase 3 fix): *are human affairs…* and *is this order possible* = subject–verb (copula) inversion; *can it exert* = subject–auxiliary inversion ✓.
5. The *there* exhibits are sorted correctly by CGEL's verb test: Galbraith/Dreiser/Brontë (*be*) existential; Tolkien's *there lived a hobbit* presentational (CGEL §6.3 lists *live* among presentational verbs).
6. The pronoun constraint on full inversion (*Here comes the sun* / *Here it comes* / *\*Here comes it*), and its quotative corollary (*said Mrs. Ramsay* / *she said*), correctly stated and consistently applied to the McCarthy/Moore pair (lines 4408–4414).
7. Chute's *Nor was there / there was* pair (lines 4309–4312): the analysis of the two orders is correct.

**Chapter 10**
8. The restated dangling rule (line 4612) matches STYLE_GUIDE's reader-recovery test, and the Gordimer exhibit in Ch. 9's terms and the Groucho joke are correctly used to show recovery and its failure.
9. The Babbitt qualification (line 4738): left branches are sentence modifiers *in most of these*; the participial branch is the standing exception, and in the Babbitt sentence (line 4720) the participle's understood subject is the grammatical subject (*their bedroom* was relieved of Babbitt's bumbling) — the summary now matches the exhibit.
10. King's "Letter from Birmingham Jail": **ten** *when*-clauses ✓ (recount; the "more than a dozen" of the pre-fix text is gone).
11. Gatsby close (line 4855): "So we beat on" is a **four-word** base ✓; the two clusters that follow total **ten words** (*boats against the current* 4 + *borne back ceaselessly into the past* 6) ✓ — both earlier miscounts repaired.
12. Steinbeck levels layout (lines 4914–4923): three level-2 additions (*ants…, grasshoppers…, sow bugs…*), one level-3 (*plodding restlessly…*) ✓ as described.
13. Bush's sentence is an *it*-extraposition, not an inversion (line 4801) ✓; the Updike sentence is correctly described as left-branching with front-shifted adverbials.
14. Forward references that are correct: "what a later chapter will call *syntactic symbolism*" (line 4992 → Ch. 16) ✓.

**Chapter 11**
15. The substitution-test table (lines 5071–5078): all four results correct — Clarissa/*the beauty of the family* passes; Baldwin's *four blocks up Lenox Avenue* passes (adverbial for adverbial); Faulkner's *seen, watched* passes (verb for verb); the Father Urban adjectivals fail, correctly placing them in group 2.
16. The house-position note's account of the strict (CGEL) core — NP pairs whose substitution preserves the sentence's whole truth — is a fair statement of CGEL's entailment condition, and the note correctly presents the chapter's width as "deliberately chosen, not of error."
17. The *New Yorker* medial appositive is **twenty-eight words** (line 5258) — recounted word by word ✓.
18. The Street garden passage census (lines 5514–5529): five appositives; three noun-headed, one adjectival, one parenthetical gloss; two close (*gorse Ulex gallii*, *the volcano Popocatepetl*) ✓ — text and table agree.
19. Todd's voltmeter figures: divide by 1.414 ⇔ multiply by 0.707 ✓ (1/1.414 = 0.7072).
20. Capote analysis (lines 5489–5496): both *them* exhibits are as quoted, and the second appositive does rename the first's referent (*four shotgun blasts* → *those somber explosions*) ✓. ("Some thirty sentences" of scene-setting is print's characterization, not independently recountable from the excerpt.)

**Chapter 12**
21. **The new negative-question-bias paragraph (line 5724) is accurate against CGEL Ch. 10, §4.7.3.** CGEL: "Questions with negative interrogative form are always strongly biased… the epistemic bias can be towards either the negative or the positive answer." The paragraph's two readings of *Didn't I tell you Kim would be coming?* reproduce CGEL's own example [42] and both its contexts (prediction vindicated = positive bias; telling omitted = negative bias) faithfully, and the reproach case *Didn't you turn the oven off?* is CGEL's [44ii] with CGEL's own gloss ("You apparently didn't turn the oven off, but you ought to have done") — the negative-epistemic/positive-deontic pairing is stated correctly.
22. Ardrey's series is **eight questions** (line 5663), verified against print (original-book.txt, identical) ✓ — the completion draft's "Ardrey's eight questions" is right.
23. The Glazer series is complete at **eight**: three quoted at line 5692, five more at line 5710, no question text duplicated between the two quotations ✓.
24. Blackmur framework: **five** parallel imperatives — *Consider* ×2, *Think* ×2, *think* ×1 (line 5933) ✓, as the introduction claims.
25. The Geismar collection contains **eight** exclamations (lines 5987–6001) ✓, under the corrected Geismar attribution.
26. The imperative taxonomy has the **five** types it announces (line 5784) ✓; Stevenson's "two hazards" are two ✓.
27. Restored quotations checked against print are faithful, including the uncomfortable ones: Wright's truncated "You will find that. . . .", Russell's "weight," Blackmur's "Roualt"/"LaChaisse" are all **print's own readings**, not restoration errors (see Finding 13 for the separate publisher question).
28. The form/function apparatus is sound: the clause-form table (lines 5585–5590), "form does not determine function" (line 5592), and the exclamative doctrine — *How beautiful she is!* does **not** invert, against the interrogative *How beautiful is she?* (line 5943) — all accord with CGEL and STYLE_GUIDE §1.4. The printed chapter's "exclamation inversion" error has not crept back in.
29. The Thunberg exhibit (lines 5955–5961): interrogative in form, rhetorical in use, exclamatory in force — the three-level analysis is correct and consistent with the chapter's own framework.

---

*End of report. Findings by class: (a) hard errors 3 (Findings 2, 3, and the direction slip in 14); (b) doctrine conflicts 4 (Findings 4, 5, 6, 7); (c) internal inconsistencies 4 (Findings 1 in part, 5, 8, 14); (d) style/consistency 3 (Findings 10, 11, 12 in part); (e) publisher-level 3 (Findings 1, 9, 13). Twenty-nine claims verified correct.*
