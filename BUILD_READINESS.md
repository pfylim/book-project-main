# Main-book rebuild — readiness check (2026-12-09, after Phase 3 applied)

Prepared in research; no control-file edits made, no build run, nothing uploaded.
Awaiting Paul's word, as offered in the main-book chat 2026-12-09 14:30 UTC.

## Verified starting point

- Working copy `working/GAS-2.1-working.md`: 840,008 bytes, 9,439 lines,
  SHA-256 `124369a66dd6e850a5741e1b5bdd97780b879f02df9ce760ec4c3a4630da384a`
  — matches the hash reported when Phase 3 Parts 2–3 were applied.
- Structure: 20 top-level headings — title, Preface, Chapters 1–16,
  Bibliography-Index of Authors and Editions Quoted, Index of Terms.
- Register (`ISSUE_REGISTER.md`): "Remaining for Phase 3: the rebuild and
  the six-step verification ending in the cross-book comparison (incl. the
  Commager punctuation divergence)."
- Six-step verification is STYLE_GUIDE.md §6: counts; labels re-derived;
  definitions against usage; rendered output (printed Contents parsed from
  the PDF, never from markdown); cold pass; cross-book comparison.

## Decisions needed before the build runs

1. **Contents — required, but absent from the markdown.** STYLE_GUIDE
   (production section): each book carries title page, copyright page,
   Contents, chapters, back matter. The main book's markdown goes
   title → copyright → Preface → Chapter 1, with no Contents section.
   The exercises pipeline (`print/build_interior.py`) takes the manuscript
   from `'# Contents'` and does a two-pass Contents build, so the
   main-book build needs a Contents generated first (Preface, Chs. 1–16,
   Bibliography-Index, Index of Terms) and verified by parsing the
   printed Contents out of the finished PDF.
2. **Glossary — owner's call.** The main book has no Glossary. The
   exercises Glossary (94 entries) is the normative term list for both
   books (STYLE_GUIDE §2); terms the main book uses that the glossary
   lacks are candidates for glossary entries, with the owner's approval.
   Decide: add a Glossary on the exercises model, or keep the main book
   without one.
3. **Three production artifacts still in the control file** (Phase 0
   intake observations, all present in the frozen baseline too, so they
   are inherited, not Phase 3 regressions):
   - Line 2: `#inprogress` directly under the title heading.
   - Line 27: `+++` separator in the front matter.
   - Chapter 10 heading: `# 3. Chapter 10: Free Modifiers: Branching`
     (baseline line 4386) — the stray "3." the other fifteen chapter
     headings lack.
   Per PROJECT_GUIDE, corrections go in the control file and outputs are
   regenerated — so these want a small scripted, count-asserted fix in
   the working copy before the build, not a silent strip at build time.
   Needs Paul's ruling (they are his original file's apparatus, and the
   `+++` line was flagged "production artifact or deliberate divider").

## Pipeline to adapt (exercises model)

- Print: `~/workspace/book-project/print/build_interior.py`
  (regenerate print source from the working copy → pandoc → HTML →
  WeasyPrint two-pass) plus `build_print.py`; 8.5×11, Noto Serif.
- Reading PDF / EPUB: `~/workspace/book-project/build/` (23-chapter split).
- The main book has no `build/` directory yet — the pipeline must be
  set up, not just run. Front matter here is title page + 1971 copyright
  page + Preface; there are no separate dedication/epigraph pages in the
  markdown, and display pages print no folio per PROJECT_GUIDE Phase 5.2.

## Proposed build order (on Paul's word)

1. Rule on the three decisions above; apply the artifact fixes in the
   control file (count-asserted, hash re-verified).
2. Set up the main-book build on the exercises model; generate Contents.
3. Build reading PDF + EPUB + print interior; verify per PROJECT_GUIDE
   Phase 5 (rendered spot-read, printed Contents parsed from the PDF,
   page count/size, markup-artifact search clean).
4. Upload to the main book's Dropbox Revision folder; download back and
   match SHA-256 hashes (proof of currency is content, not timestamps).
5. Run the six-step verification, ending in the cross-book comparison.
   Cover/spine geometry waits on the final page count (Lulu formula:
   spine = pages ÷ 444 + 0.06 in).
