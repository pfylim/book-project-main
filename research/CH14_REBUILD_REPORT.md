# Chapter 14 Rhythm Rebuild — Report

**Date:** 2026-12-22. **Authority:** Paul's rulings Q1–Q8 on the Chapter 14
rhythm audit (`research/CH14_RHYTHM_AUDIT.md`), all ruled **as
recommended**, 2026-12-22. Working notes with the full verification log:
`research/CH14_REBUILD_NOTES.md`. Pre-rebuild control file archived at
`archive/GAS-2.1-working.pre-ch14-rhythm-rebuild-2026-12-22.md`.

**Result.** Chapter 14's rhythm third is rebuilt. The chapter stands at
**12,500 words** (was 10,219; Q8 range 11,500–12,500). Containment is
verified byte-for-byte: everything before Chapter 14 and everything
from Chapter 15 on is identical to the pre-rebuild control file — the
grammar half of the chapter and the rest of the book are untouched
(Q1). The book rebuilds to **564 pages** (was 558). **Not uploaded
anywhere** — this report is the delivery point; the files are ready for
the main book's normal delivery route.

---

## 1. What changed, section by section

**Term table (front of chapter).** Two audit-flagged errors corrected:
the isocolon row's illustration is now Bacon's matched clauses
(*Reading maketh a full man; conference a ready man*) — Caesar's
sentence, the tradition's tricolon specimen, no longer does double
duty — and anadiplosis's notation is corrected to (AB | BC).

**Balance.** The Leech & Short blockquote is repaired to true
quotation. The old text ran paraphrase and quotation together inside
one blockquote and spliced the attribution line into the following
sentence. The chapter now quotes only the two sentences verified in
the held text — "But whatever form a parallelism takes, its effect is
to foreground the relation between parallel words and phrases which
fill the variable positions" and "are in general relationships of
similarity or of contrast" (*Style in Fiction*, §4.6, p. 130) — in
quotation marks inline, with the surrounding matter in the chapter's
own voice. Splice 1 of 3.

**Balance as an instrument of argument.** Fahnestock demoted to
reported speech (Q7: her *Rhetorical Style* is not held; see §3). The
mid-sentence colon splice is gone; the distinction is now reported in
summary, with a parenthetical stating plainly that the book is not
among the edition's held texts and that nothing in the chapter quotes
it directly. Splice 3 of 3. **Shylock imported** from GAS Combined
Ch. 14 after the Mills analysis, closing the discourse-parallelism gap
in the main book as Combined closed it: the full speech as exhibited
in Kolln & Gray, *Rhetorical Grammar*, p. 189 (record
kolln-gray-rhetorical-grammar-0047, layer-verified), with the
Combined analysis. Q4's division of labour is respected: the
*mechanism* now lives here; enactment stays in Combined Ch. 16 (and
the main book's own Ch. 16 §3, cross-referred once).

**NEW — "What Rhythm Is: Beats, Offbeats, and the Nisus towards
Metre"** (replaces the old 279-word "Rhythm" section; 935 words).
Exhibits first: Isaiah 60:1–3 opens the section, and the doctrine is
stated over it — Saintsbury's *nisus towards metre*, quoted; Attridge's
beats and offbeats, stress-timing, and pace in the offbeats, with the
metre/rhythm distinction and the cumulative sequence; the Williams
length rule reclassified as a rule about length, and the two senses of
*stress* separated on first use (audit §4.7); Harding's refutation of
isochrony in one paragraph, with the Classe sentence quoted and the
*push harder* series; the classical foot vocabulary from Shapiro &
Beum, introduced as the tradition's labels with Attridge's caution;
Attridge's warning (distinctive aural character or no claim) as the
section's close. The old section's Williams blockquote — and its
attribution splice — does not survive. Splice 2 of 3.

**"Rhythm in Practice: The Two Poles"** (replaces "Varied Textures";
1,983 words). Rebuilt around the catalogue's first rank, arranged from
the display pole to the unobtrusive pole: Hooker (saintsbury-0066),
Browne's *Hydriotaphia* finale with **Saintsbury's scansion printed
and labelled as his** (Q5 — in his own prose words, pp. 190–191; see
the plain statement in §5), De Quincey's Dream-Fugue (saintsbury-0180),
Lyly as the negative pole (saintsbury-0064, Saintsbury's "see-saw"
verdict quoted), Malory (saintsbury-0048), Dickens's Paul
(leech-short-0026, the deviation-resolving analysis), the retained
Tufte witnesses re-heard in the mechanism's terms (Lawrence as a
blockquote; Salinger, Bailyn, Forster folded inline; Joyce and
Lockridge as mentions), then the unobtrusive pole: **Latimer**
(lanham-analyzing-prose-0037) and **Conrad** (leech-short-0098),
ruled into the chapter under Q3. Analyses throughout use the new
section's mechanism (beats, offbeats, cumulative sequences) instead of
the old impressionistic beat-talk.

**Conclusion.** One sentence added, carrying the mechanism forward:
rhythm is parallelism perceived in time; Chapter 16 takes the next
step, where such movement is perceived as meaning.

**Glossary (normative, exercises book).** Seven entries added to the
*Glossary of Grammatical Terms* (94 → 101 entries), fixing the audit's
central terminology finding — the ladder's upper rungs were undefined:
**Balance, Beat, Cadence, Isocolon, Offbeat, Rhythm, Tricolon**,
defined once, in the senses the rebuilt chapter uses (Q4). File:
`book-project/working/GOSExercises-revised.md`. (The exercises book's
outputs were not rebuilt in this job; its control file carries the
change for its next build.)

**Individuality of Effect.** Untouched except the King wording
conformed under Q7 (see §3).

---

## 2. Word counts

| | Before | After |
|---|---|---|
| Chapter 14, total | 10,219 | **12,500** |
| "Rhythm" → "What Rhythm Is…" | 279 | 935 |
| "Rhythm in Practice" | 707 | 1,983 |
| Balance (incl. Shylock, Fahnestock and Leech & Short repairs) | 1,499 | 1,781 |
| Book (control file) | 975,001 bytes frozen after | 564 pp. built (was 558) |

Counts by the project's word-count method; the chapter lands at the
ceiling of the Q8 range, not over it.

---

## 3. Quotation verification (Q7 and the rebuild's own quotations)

Every quotation that enters or is touched by the rebuild was verified
against a source text on disk before drafting — wording and speaker.

| Quotation | Status | Held source |
|---|---|---|
| Ecclesiastes 3:1–2 (KJV), chapter opener | **Verified** | `literature/texts/bible-kjv.txt`. Verse-2 capital lowered after the colon in the chapter's excerpting — wording otherwise exact |
| King, "Letter from Birmingham Jail" | **Verified, wording conformed** | Fish, *How to Write a Sentence*, held text, pp. 40–41. The chapter had silently dropped "brutalize" and "with impunity"; both restored from the held printing |
| Kennedy, Inaugural Address | **Verified (wording)** | Longknife & Sullivan, held text, p. 218. Their brackets are their own clause annotations; the chapter's punctuation (colon, em dash) follows the canonical form |
| Dickens, *A Tale of Two Cities* opening | **Verified** | Catalogue record kolln-understanding-english-grammar-0078 (Kolln, p. 336, layer-verified); the chapter's four clauses match exactly |
| Fahnestock, *Rhetorical Style* | **Not held — demoted** | No primary text on disk. Blockquote removed; the distinction is reported in summary with the fact stated in the text. **Nothing of Fahnestock's is quoted in the chapter.** Acquiring the book remains the audit's standing recommendation |
| Leech & Short (repaired quote) | **Verified** | Their held text, printed p. 130; both quoted sentences located verbatim |
| Isaiah 60:1–3 | **Verified** | Record saintsbury-0069 (layer); also the held KJV text |
| Saintsbury, nisus passage | **Verified** | His held text (Isaiah discussion); OCR spacing normalized, wording as printed |
| Saintsbury, scansion passage | **Verified as his words** | His held text, pp. 190–191 — see §5 for what could not be printed |
| Saintsbury on Lyly ("see-saw…") | **Verified** | Record saintsbury-0064 teaches (layer) |
| Attridge ("stressed and unstressed syllables…") | **Verified** | *The Rhythms of English Poetry*, held text |
| Harding on Classe ("usefully put to objective test…") | **Verified** | *Words into Rhythm*, held text, Ch. 9 |
| Shylock | **Verified** | Record kolln-gray-0047 (layer), Kolln & Gray p. 189 |
| Hooker, Browne, De Quincey, Malory, Dickens-Paul, Latimer, Conrad exhibits | **Verified** | Catalogue records as listed in the working notes; Latimer and Conrad also located in their exhibiting books' held texts |

No quotation in the rebuilt sections rests on a source not on disk.
The one unverifiable item (Fahnestock) is handled by demotion, as
ruled — reported to Paul here plainly rather than silently asserted.

---

## 4. Q3 filing — the discovery pilot's twelve lines

Ruled as proposed by Paul (Q3, 2026-12-22) and filed the same day:

- **`grammar-and-style/data/aptness.jsonl`**: 12 rows appended
  (145 → 157): ten `additional` rows under the privileged concept
  **rhythm** at their proposed aptness (Latimer 3, Conrad 3,
  Hemingway-trout 3, Hemingway-George 2, O'Brien 2, White 2, Gawande 2,
  Fussell 2, *Guardian* brief 2, Tan 1) and two `contrast` rows
  (Lanham Official Style; Gibbon), each with its pilot note and
  passage SHA-256 computed from the stored record; scorer
  `discovery-pilot-ruling-2026-12-22`.
- **Concept layer**: the same twelve filed as
  `reference-ingestion/discovery/batches/batch-23-assignments.tsv`
  (mapping editorial; polarity positive ×10, contrast ×2).
  `build_concepts.py` re-run: privileged **rhythm rows 799 → 811**
  (exactly +12); `rebuild/checks.py`: **ALL CHECKS PASSED**
  (23,384 records, 22,390 references, 152 exemplary).
- **`DISCOVERY_RHYTHM_PLAIN_PROSE.md`**: headnote and closing line
  updated to record the ruling and the filing; the proposals themselves
  stand unaltered.
- Nothing was committed or pushed (per this job's instructions); the
  grammar-and-style working tree carries the changes, alongside the
  pre-existing untracked `docs/RHYTHM_GAP_REGISTER.md`, which is not
  part of this job.

---

## 5. What did not go as planned — stated plainly

1. **The barred scansion could not be printed.** Q5 ruled Saintsbury's
   Browne scansion into the chapter, labelled as his. His *words*
   about the scansion are held and are printed (pp. 190–191: the
   discovery that "no two identical feet ever follow each other"). His
   barred foot-notation is **not recoverable from the held scan** —
   the Saintsbury ingestion notes record "scansion bars unrecoverable
   from the OCR throughout — wording captured, notation not," and the
   item stands on the register for a recovery pass (a second Archive
   copy should supply it). The chapter therefore prints the scansion
   in his prose form, labelled as his; if Paul wants the barred layout
   itself, it waits on that recovery.
2. **Length forced three deviations from the audit plan** (all logged
   in the working notes): the Gibbon Constantius exhibit was dropped
   (its point is carried by Hooker; the passage remains in the
   catalogue, and the pilot's Gibbon contrast stands in the ranking
   data); five retained Tufte exhibits (Salinger, Bailyn, Forster,
   Joyce, Lockridge) are folded into prose or mentions rather than
   standing as blockquotes; and several catalogue exhibits are printed
   as sentence-boundary excerpts of their records (Hooker, Browne,
   Malory with the omission marked, De Quincey with the omission
   marked, Dickens with the omission disclosed in the lead-in).
   Malory's and Gibbon's records carry OCR flags; the printed Malory
   excerpt ends before the flagged phrase, and no flagged reading is
   quoted anywhere in the rebuild.
3. **A first editing pass briefly corrupted the control file** (a
   section replacement anchored on a heading that also occurs in
   Chapter 10 deleted intervening text). It was caught by the
   containment check, the file was restored from the pre-rebuild
   archive copy, all edits were re-applied inside chapter-scoped
   spans, and the final file passes the byte-for-byte containment
   verification in §1. No residue remains.
4. **Two wording defects in my own draft were caught in the
   adversarial pass and fixed before the final build**: the
   anapaest/dactyl definitions were transposed, and the Conrad
   analysis claimed the sentences grow "narrower" when the third is
   in fact the longest — rewritten to the tightening-circle claim the
   passage supports.
5. The audit plan's §4 restorations (Empson, the Streisand programme
   note, "if length allows") were **not** made: length did not allow,
   and they were not in this job's build list.

---

## 6. Build status and delivery gate

- Pipeline run on the frozen final source (975,001 bytes, SHA-256
  bf6f40a0…f47a): `print/build_interior.py` (contents links 20,
  chapter h1s 16), `print/build_print.py` (20 Contents entries parsed,
  front_count 10, pagination stable), EPUB via pandoc from the
  regenerated `build/epub-source.md` with the established metadata.
- Outputs: `print/GAS-print-interior.pdf` and `build/GAS-revised.pdf`
  — **564 pages**, byte-identical (SHA-256 260ca5bb…0955);
  `build/GAS-revised.epub` (SHA-256 641921fb…e28). Build log entry
  appended to `build/BUILD_LOG.md`. Cover geometry for 564 pp.:
  spine 1.330 in (cover not built).
- Contents verified against the rendered PDF for the affected
  chapters (Ch. 14 p. 398, Ch. 15 p. 442, Ch. 16 p. 470 — all match);
  new material probed present in both PDF and EPUB; process-term
  sweep clean (the three raw hits are the previous builds' known
  benign ones: "its anchor:", "second passive/passage", a quoted
  "harvest").
- **Delivery gate (AGENTS.md):** completeness — every plan element is
  present or its deviation is stated in §5; quotations — §3, each
  verified against held text or demoted/reported; consistency — the
  seven glossary terms are the chapter's senses, the table's two
  errors fixed, no term used in two senses unmarked (the *stress*
  separation is made in the text); read-back — chapter headings and
  tail read after writing, rebuilt outputs probed; adversarial pass —
  §5.4. **Not uploaded to Drive or GitHub** (per instructions):
  ready for delivery on Paul's word.

*End of report.*
