#!/usr/bin/env python3
"""Stage 4 Part 5: Bibliography-Index continuation audit.
Reads the working copy only; writes a JSON dump of entry lines, classifications,
lead attachments, and heuristic flags. No book file is modified.
Region: from the '# Bibliography-Index of Authors and Editions Quoted' heading
to the '# Index of Terms' heading. (The task brief calls the first heading
'# Bibliography-Index'; the working copy's actual heading is the longer form.)
"""
import json, re, sys

WC = "/home/hatch/workspace/book-project-main/working/GAS-2.1-working.md"
REV = "/home/hatch/workspace/book-project-main/research/biblio-index-revision.md"

lines = open(WC, encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("# Bibliography-Index"))
end = next(i for i, l in enumerate(lines) if l.startswith("# Index of Terms"))
region = lines[start:end]  # 0-based; line numbers = start+idx+1

CONT_RE = re.compile(r"^—+[, ]")          # starts with an em-dash run
HEADNOTE_START = "Authors who are quoted in"

entries = []   # dicts: lineno, kind ('lead'|'continuation'), text, lead_lineno, lead_text
current_lead = None
skipped = []   # heading / headnote / stub lines excluded from the entry census
in_headnote = False
for idx, raw in enumerate(region):
    ln = start + idx + 1
    text = raw.strip()
    if idx == 0:
        skipped.append((ln, "region heading")); continue
    if not text:
        continue
    if text.startswith(HEADNOTE_START):
        in_headnote = True
        skipped.append((ln, "headnote paragraph")); continue
    if in_headnote:
        # headnote is a single paragraph line in this file; nothing else to skip
        in_headnote = False
    if CONT_RE.match(text):
        entries.append({"lineno": ln, "kind": "continuation", "text": text,
                        "lead_lineno": current_lead["lineno"] if current_lead else None,
                        "lead_text": current_lead["text"] if current_lead else None})
    else:
        e = {"lineno": ln, "kind": "lead", "text": text,
             "lead_lineno": ln, "lead_text": text}
        entries.append(e)
        current_lead = e

leads = [e for e in entries if e["kind"] == "lead"]
conts = [e for e in entries if e["kind"] == "continuation"]
orphans_no_lead = [e for e in conts if e["lead_lineno"] is None]

# --- prune list (biblio-index-revision.md, section II, lines 179-401 of that file)
rev = open(REV, encoding="utf-8").read().split("\n")
prune_authors = set()
prune_entries = []
in_prune = False
for l in rev:
    if l.startswith("## II. PRUNE LIST"):
        in_prune = True; continue
    if in_prune and l.startswith("## III."):
        break
    if in_prune:
        m = re.match(r"\d+\. \*\*\[line \d+\]\*\*\s*(.+)", l)
        if m:
            txt = m.group(1)
            prune_entries.append(txt)
            surname = txt.split(",")[0].strip().strip("*")
            prune_authors.add(surname)

def surname_of(lead_text):
    return lead_text.split(",")[0].strip().strip("*") if lead_text else None

# (b) continuations whose current lead's author was pruned as a lead in Phase 3
#     (i.e. the lead surname appears in the prune list AND the specific lead entry
#      text matches a pruned entry's author+work start)
flag_b = []
for e in conts:
    s = surname_of(e["lead_text"])
    if s in prune_authors:
        flag_b.append({"lineno": e["lineno"], "lead": e["lead_text"], "surname": s})

# (a) heuristic: title of the continuation work searched in the book body;
#     attribution surname near the quotation compared with the lead surname.
body = lines[:start]
def find_attribution(title):
    """Return set of surnames appearing in attribution lines near a mention of title."""
    found = set()
    if not title or len(title) < 4:
        return found
    t = title.lower()
    for i, l in enumerate(body):
        if t in l.lower():
            for j in range(i, min(i + 4, len(body))):
                m = re.match(r"^>\s*—\s*(.+)", body[j].strip())
                if m:
                    attr = m.group(1)
                    # first token(s) before comma usually 'First Last' or 'Last, First'
                    found.add(attr[:60])
            # also inline 'by X' / author mentions on same line
    return found

flag_a = []
for e in conts:
    txt = e["text"]
    m = re.search(r"\*([^*]+)\*", txt) or re.search(r'"([^"]+)"', txt) or re.search(r"“([^”]+)”", txt)
    title = m.group(1) if m else None
    attrs = find_attribution(title)
    lead_surname = surname_of(e["lead_text"]) or ""
    mismatch = [a for a in attrs if lead_surname.lower() not in a.lower()]
    if attrs and mismatch and not any(lead_surname.lower() in a.lower() for a in attrs):
        flag_a.append({"lineno": e["lineno"], "text": txt, "lead": e["lead_text"],
                       "title": title, "attributions_found": sorted(attrs)})

out = {
    "region": {"start_line": start + 1, "end_line": end + 1,
               "start_heading": lines[start], "end_heading": lines[end]},
    "total_entry_lines": len(entries),
    "lead_count": len(leads),
    "continuation_count": len(conts),
    "skipped_nonentry": skipped,
    "orphans_no_lead": orphans_no_lead,
    "prune_entries_parsed": len(prune_entries),
    "prune_authors": sorted(prune_authors),
    "flag_b_lead_pruned_candidates": flag_b,
    "flag_a_attribution_mismatch_candidates": flag_a,
    "entries": entries,
}
json.dump(out, open("/tmp/stage4/audit.json", "w"), indent=1, ensure_ascii=False)
print(f"region lines {start+1}-{end} (heading at {end+1})")
print(f"total entry lines {len(entries)}  leads {len(leads)}  continuations {len(conts)}")
print(f"orphans with no lead: {len(orphans_no_lead)}")
print(f"prune entries parsed: {len(prune_entries)}; prune authors: {len(prune_authors)}")
print(f"flag (b) candidates: {len(flag_b)}")
for f in flag_b: print("  B", f["lineno"], f["surname"], "|", f["lead"][:90])
print(f"flag (a) candidates: {len(flag_a)}")
for f in flag_a: print("  A", f["lineno"], "| lead:", (f["lead"] or "")[:60], "| title:", f["title"], "| attrs:", f["attributions_found"])
