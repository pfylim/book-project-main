# Build log — Grammar as Style (Revised Edition), main book

## Chapter 14 rhythm rebuild (2026-12-22)

Rebuild of Chapter 14's rhythm third under Paul's rulings Q1–Q8 on the
Chapter 14 rhythm audit (all ruled as recommended, 2026-12-22). Full
record: `research/CH14_REBUILD_REPORT.md`; working notes:
`research/CH14_REBUILD_NOTES.md`. Pre-rebuild control file archived at
`archive/GAS-2.1-working.pre-ch14-rhythm-rebuild-2026-12-22.md`.

### Frozen source
- Control file: `working/GAS-2.1-working.md`
- **975,001 bytes, SHA-256 bf6f40a0f29493a01018e6900dea316e98fc222f47af21edbc93983b4043f47a**
- Chapter 14: 10,219 → **12,500 words** (Q8 range 11,500–12,500).
  Containment verified: text before Ch. 14 and from Ch. 15 on is
  byte-identical to the pre-rebuild file.

### Pipeline (same as before)
- `print/build_interior.py` FIRST: "contents links: 20", chapter h1s: 16.
- `print/build_print.py`: pass 1 parsed 20 Contents entries,
  front_count = 10; pass 2 stability check passed ("pagination stable").
- EPUB: pandoc from `build/epub-source.md` (regenerated from the frozen
  source with the same heading normalization). Metadata confirmed in the
  OPF: title "Grammar as Style (Revised Edition)", creator "Virginia
  Tufte; revised edition", lang en-US, --toc --toc-depth=2.
- `build/GAS-revised.pdf` is a byte-identical copy of the print
  interior (verified with hashes below).

### Outputs
- `print/GAS-print-interior.pdf` — **564 pages** (was 558),
  1,655,810 bytes, SHA-256 260ca5bb541a2b53414bb842597d7f706af16ffa18349a8b6631c3e8d2220955
- `build/GAS-revised.pdf` — byte-identical to the interior (same hash)
- `build/GAS-revised.epub` — 418,221 bytes,
  SHA-256 641921fb192479e8305d2bbcf8d2c4fabbc0f88c6879b362fa0dc09cda2aa66e

### Verification
- Contents spot checks against the rendered PDF: Chapter 14 p. 398,
  Chapter 15 p. 442, Chapter 16 p. 470 — all match the printed
  Contents. New material present in PDF and EPUB (Shylock, Latimer,
  Conrad, Browne scansion passage, Hooker).
- Cover geometry: 564 pages → spine = 564 ÷ 444 + 0.06 = **1.330 in**
  (cover not built).

---

## British-spelling adjudication sweep rebuild (2026-12-09)

Final rebuild after the British-spelling adjudication sweep applied to
the control file by the parent process (60 tokens changed to American
forms in the book's own prose; quotation forms exempt and untouched).
The control file was NOT modified by this build.

### Frozen source
- Control file: `working/GAS-2.1-working.md`
- **961,219 bytes, SHA-256 0f20b9e021c7d8e1e9376e6f0c0fa0b6b76bd589dd60f798dc6349a7bb65e25c**
  (verified exact before building and re-verified unchanged after)

### Pipeline (same as before)
- `print/build_interior.py` FIRST: "contents links: 20", chapter h1s: 16.
- `print/build_print.py`: pass 1 parsed 20 Contents entries,
  front_count = 10; pass 2 stability check passed ("pagination stable").
- EPUB: pandoc from `build/epub-source.md` (freshly regenerated from
  the new frozen source with the same heading normalization; 961,235
  bytes). Metadata confirmed in the OPF: title "Grammar as Style
  (Revised Edition)", creator "Virginia Tufte; revised edition",
  lang en-US, --toc --toc-depth=2.
- `build/GAS-revised.pdf` is a byte-identical copy of the print
  interior (verified with `cmp`).

### Outputs
- `print/GAS-print-interior.pdf` — **558 pages (front 10 roman i–x +
  548 arabic)**, 612×792 pt, 1,634,377 bytes,
  SHA-256 fe7122ec9ac19663240298cea892846b59a06974986be5e000d4e01d29868262
- `build/GAS-revised.pdf` — reading PDF, byte-identical to the interior
  (same size and hash)
- `build/GAS-revised.epub` — 412,655 bytes,
  SHA-256 6f1f9d593c14fd174bd30f2d91af56bfb484757d214eaef37d0896888a27a0c2

### Cover geometry
- 558 pages → spine = 558 ÷ 444 + 0.06 = **1.317 in** (cover not built).

### Verification
- **Contents: all 20 entries parsed from the printed Contents of the
  new PDF and checked by word-sequence match against their stated
  pages — 0 mismatches.** Pagination identical to the previous build
  (Editor's Note iv → phys 4, Chapter 1 p. 1 → phys 11, Chapter 8
  p. 218 → phys 228, Index of Terms p. 544 → phys 554).
- **Spelling confirmation in the rendered PDF:** "judgment" ×17 in
  prose, "judgement" **0**; "neighbor/neighboring/neighborhood" ×4,
  "neighbour" 0; "labeled" ×3, "labelled" 0; "percent" ×11, incl. the
  statistical prose ("nearly 7 percent begin with a coordinating
  conjunction", "over 18 percent", "15–20 percent in initial
  position"); "catalog" ×22. The only "per cent" (×1) and "catalogue"
  (×1) hits stand inside quotations (Mollenhoff, *Tentacles of Power*;
  a quoted campus passage) and are exempt. **Exempt forms intact:**
  "grey" in the Quirk adjective-order table exhibits ("a certain grey
  church tower", "these crumbling grey Gothic church towers");
  "learnt" in the Cornford passage ("more than it has learnt since
  Athens fell"); the title *The Seven Storey Mountain* (×3); the name
  Richard Armour (prose and Bibliography-Index). EPUB counts agree
  (judgement 0, judgment 17, percent 11, grey 11, learnt 4, Storey 3,
  Armour 3).
- **Twelve-term process sweep over PDF + EPUB text — zero genuine
  hits.** Terms: `\g<0>`, STYLE_GUIDE, "Anchor:", Drafter, "[OCR",
  #inprogress, +++, REVET, "ruling sheet", "second pass", "deep pass",
  "fix list". Raw string matches were all ordinary prose: "its anchor:"
  (CGEL supplement terminology) and "second passive"/"second passage".

## Spelling-fix rebuild (2026-12-09, superseded)

Rebuild after a four-word American-spelling fix applied to the control
file by the parent process (licence→license ×2, generalisation→
generalization, reanalysed→reanalyzed; byte length unchanged). The
control file was NOT modified by this build.

### Frozen source
- Control file: `working/GAS-2.1-working.md`
- **961,276 bytes, SHA-256 b499d66a434457d2de0dc1a336a5782e881a6d20bf2df76c1e3f0f623958f41a**
  (verified exact before building and re-verified unchanged after)

### Pipeline (same as before)
- `print/build_interior.py` FIRST: "contents links: 20", chapter h1s: 16.
- `print/build_print.py`: pass 1 parsed 20 Contents entries,
  front_count = 10; pass 2 stability check passed ("pagination stable").
- EPUB: pandoc from `build/epub-source.md` (freshly regenerated from
  the new frozen source with the same heading normalization; 961,292
  bytes — identical size to the previous build's, as expected).
  Metadata confirmed in the OPF: title "Grammar as Style (Revised
  Edition)", creator "Virginia Tufte; revised edition", lang en-US,
  --toc --toc-depth=2.
- `build/GAS-revised.pdf` is a byte-identical copy of the print
  interior (verified with `cmp`).

### Outputs
- `print/GAS-print-interior.pdf` — **558 pages (front 10 roman i–x +
  548 arabic)**, 612×792 pt, 1,634,576 bytes,
  SHA-256 b3d12bd39546d938109f610047c6322705542525f53281e9703e345f24b54ef7
- `build/GAS-revised.pdf` — reading PDF, byte-identical to the interior
  (same size and hash)
- `build/GAS-revised.epub` — 412,678 bytes,
  SHA-256 85bbdbdc034f368475aa1677a8b1c273703a275c08ef93996417ae016b550dc7

### Verification
- **Contents: all 20 entries parsed from the printed Contents of the
  new PDF and checked by word-sequence match against their stated
  pages — 0 mismatches.** Pagination is identical to the previous
  build (Editor's Note iv → phys 4, Chapter 1 p. 1 → phys 11,
  Chapter 8 p. 218 → phys 228, Index of Terms p. 544 → phys 554).
- **The four fixed words confirmed in the rendered PDF in American
  form:** "license" stands in the Ch. 9 inversion prose ("the license
  and the trigger", "What the license forbids is new-before-old") and
  elsewhere (7 hits total, incl. a quoted Consumer Reports
  "broadcaster's three-year license"); "generalization" ×5;
  "reanalyzed" ×1 ("reanalyzed as a pronoun (CGEL §6.1)"). British
  forms licence / generalisation / reanalysed: **0 hits** in PDF and
  EPUB.
- **British-spelling spot sweep (rendered PDF + EPUB text):**
  licence 0 · generalisation 0 · internalised 0 · analysed 0 ·
  reanalysed 0 · typologises 0 (the one "typolog…" match is the
  American "typologizes" in Ch. 9 prose on CGEL §6.2.2 — not a hit).
  **Three genuine British forms in the book's own prose, all
  pre-existing (outside the four-word fix; reported as findings, not
  changed):** "organise" ×1 — Ch. 14, "Chiasmus can also be spread
  over a long sentence and organise the whole:" (source l. 7342);
  "labelled" ×2 — Ch. 10 display lead-in, "The following are labelled
  by type of addition…" (source l. 5163), and Ch. 15, "every sentence
  arrives pre-labelled:" (source l. 7699). Incidental observation
  outside the specified term list: "favour" ×2 in Ch. 9 prose at
  source l. 4512 ("indefinite displaced subjects favour the
  existential… definite ones favour the plain construction").
- **Twelve-term process sweep over rendered PDF text AND EPUB text —
  zero genuine hits** for: `\g<0>`, "STYLE_GUIDE", "Anchor:",
  "Drafter", "[OCR", "#inprogress", "+++", "REVET", "ruling sheet",
  "the audit", "second pass", "harvest". (Raw substring counts:
  "second pass" 3 = "second passive" ×2 + "second passage" ×1;
  "harvest" 1 = inside a quotation, "a harvest of mythological
  poems" — all benign, same as the previous build.)

### Cover geometry (unchanged — not built)
- Pages 558 → spine = 558 ÷ 444 + 0.06 = **1.317 in**; sheet
  **18.567 × 11.25 in**; front-cover left offset 9.942 in.

---

## Incorporation-round build (2026-12-09, superseded)

Build date: 2026-12-09. Builder: subagent final-build run for the
incorporation round (sentence-audit fixes, harvest MUST/SHOULD insertions,
new-batch items applied to the control file by the parent process).

### Frozen source
- Control file: `working/GAS-2.1-working.md`
- **961,276 bytes, SHA-256 aac6256de0ecd20b56787df5e032d0842b0bfb0c2211faa068b4eb0c332bfc30**
  (verified exact before building; the control file was NOT modified by
  this build)

### Pipeline (same as the first build)
- `print/build_interior.py` FIRST: "contents links: 20", chapter h1s: 16.
  Build-source-only normalization unchanged (blank line before ATX
  headings following a text line, outside fenced blocks).
- `print/build_print.py`: pass 1 parsed 20 Contents entries,
  front_count = 10; pass 2 stability check passed ("pagination stable").
- EPUB: pandoc from `build/epub-source.md` (freshly regenerated from the
  new frozen source with the same normalization; 961,292 bytes).
  Metadata confirmed in the OPF: title "Grammar as Style (Revised
  Edition)", creator "Virginia Tufte; revised edition", lang en-US,
  --toc --toc-depth=2.
- `build/GAS-revised.pdf` is a byte-identical copy of the print interior
  (verified with `cmp`).

### Outputs
- `print/GAS-print-interior.pdf` — **558 pages (front 10 roman i–x +
  548 arabic)**, 612×792 pt, 1,634,579 bytes,
  SHA-256 6736f709d58649c526cba7722df94a35049c3c937592cc45547c77ff26be97bc
- `build/GAS-revised.pdf` — reading PDF, byte-identical to the interior
  (same size and hash)
- `build/GAS-revised.epub` — 412,682 bytes,
  SHA-256 62311f2b16ed6245db20105dde6d579cd103aab80ae576c16de4e2ddd885299a

### Verification
- **Contents: all 20 entries parsed from the printed Contents of the new
  PDF and checked by word-sequence match against their stated pages —
  0 mismatches** (physical = front_count 10 + arabic; Editor's Note
  iv → phys 4, Chapter 1 p. 1 → phys 11, Chapter 8 p. 218 → phys 228,
  Index of Terms p. 544 → phys 554).
- Visual inspection:
  - Ch. 14 **Climax subsection** (arabic 404): heading, Kolln definition,
    Williams & Bizup's five closers, Fallows suspension exhibit — clean.
  - Ch. 4 **perception-verb passage** (arabic 112): *We saw Kim leave /
    leaving the bank*, *We saw him to be an impostor*, and the passive
    diagnostic with the corrected wording ("The passive keeps the
    distinction, and does not belong to the to-form alone: *Kim was seen
    leaving the bank* is English, and so is *He was seen to be an
    impostor*…") — clean.
  - Ch. 15 **Daneš block relocated**: thematic progressions + chain
    display at the end of §3 (arabic 453, immediately before §4); the
    Gettysburg lead-in ("The second passage is the most closely analyzed
    short text in American prose…") now runs straight into its exhibit
    on arabic 460 — no intervening block.
  - Ch. 13 **corrected display** (arabic 366): passive-types table plus
    the rewritten "Three facts" sentence (short dynamic merely ties
    short stative in conversation; long passive ≈1 in 5 news, ≈1 in 9
    academic, ≈1 in 7 only as a pooled figure) — clean.
  - Harvest display of choice: Ch. 16 Attridge notation passage
    (arabic 473) introducing the re-set Alexandrine scansion display —
    clean.
  - Ch. 8 **McCarthy attribution now reads "p. 3"** (arabic 229):
    "—Cormac McCarthy, *The Road*, p. 3." Confirmed in the rendered PDF.
- **Placeholder/process sweep over rendered PDF text AND EPUB text —
  zero genuine hits** for: `\g<0>`, "STYLE_GUIDE", "Anchor:", "Drafter",
  "[OCR", "#inprogress", "+++", "REVET", "ruling sheet", "the audit",
  "second pass", "harvest". (Raw substring counts: "second pass" 3 =
  "second passive" ×2 + "second passage" ×1; "harvest" 1 = inside a
  quotation, "a harvest of mythological poems" — all benign.)
- **British-spelling spot sweep (rendered PDF text) — 4 flagged
  occurrences in the book's own prose** (details in the build report):
  "licence" (noun) ×2 in Ch. 9; "generalisation" ×1; "reanalysed"
  (contains "analysed") ×1. "internalised" 0, "typologises" 0.
  Reported to the parent as findings; the control file was not modified
  by this build.

### Cover geometry (not built — reported for the parent)
- Pages 558 → spine = 558 ÷ 444 + 0.06 = **1.317 in**
- Sheet: 17.25 + 1.317 = **18.567 in wide × 11.25 in high**;
  front-cover left offset = 8.625 + 1.317 = 9.942 in.

---

## First build (2026-12-09, superseded)

Built under Paul's ruling "Build it — Contents, artifacts fixed, no
Glossary" from the frozen source 895,703 bytes, SHA-256 c324b569…:
529 pages (front 10 + arabic 519); interior/reading PDF SHA-256
20c51679…, EPUB SHA-256 43d61b1b…; Contents 20 entries, 0 mismatches;
placeholder sweep clean. A subsequent leak-fix rebuild (source 895,686
bytes, ff825908…) kept 529 pages (PDF d017201c…, EPUB 6d391e05…).
Full record of the first build's pipeline design, folio scheme, and the
cross-book comparison (Commager punctuation recorded, not harmonized)
stands in the project register and the parent agent's delivery reports.
