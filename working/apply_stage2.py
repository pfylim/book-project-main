#!/usr/bin/env python3
"""Stage 2 application: REVET Group C per apply-stage2-spec.md, as amended.
Reconciliations applied (recorded in the run report):
- C2: ONLY the harmonising sentence (the refined wording is superseded by supplement B1).
- C9 Wimsatt: first orphan continuation converted to a full-form lead (spec's recommended reconciliation).
- C10: substring-level 'usually' insertions (B8/B10 re-anchor in Stage 3).
- C13: NOT applied here — folded into supplement B12's row repair in Stage 3.
- C15(ii): NOT applied — supplement B6 governs (Stage 3), carrying the boundary-case clause.
- C16: no text change (findings only).
- C6(a): prose unit inserted WITHOUT the table marker; re-set table follows in Stage 4.
Aborts before writing on any failed assertion."""
import hashlib, sys

PATH = 'working/GAS-2.1-working.md'
text = open(PATH, encoding='utf-8').read()
assert hashlib.sha256(text.encode()).hexdigest().startswith('3943551e'), 'Stage-1 hash expected'

R = []  # (item, old, new)
def rep(item, old, new): R.append((item, old, new))

# C1(i) bridge box
rep('C1(i)',
 "a *content clause* is a clause in complement function;",
 "a *content clause* is a clause functioning typically as a complement—of a verb, a noun, or a preposition—and occasionally as subject or adjunct;")
# C1(ii) bridge note ending
rep('C1(ii)',
 "The grouping here is the coarser one; the doctrine is the same.",
 "The grouping here is the coarser one; the doctrine is the same, the grouping coarser—with two presentational differences. First, Type 1 here admits a locative or temporal complement—*He was in Hell* stands as a *be*-kernel below—where the exercises volume’s Pattern 1 allows a subject complement of noun or adjective only, and Quirk separates the adverbial case (SVA) from the complement case (SVC). Second, Styron’s *crushed the child into her arms* is filed below in the fourth slot as an adverbial, where Quirk (SVOA) and the Cambridge Grammar treat the directional phrase as a complement: the child ends up in her arms. The exhibits are the same in both books; only their filing differs.")
# C2 harmonising sentence (insertion after the definition paragraph)
rep('C2-harm',
 'In "slid down in the seat," *in* relates *seat* to *slid*.',
 'In "slid down in the seat," *in* relates *seat* to *slid*.\n\nThe definition above describes the preposition with a complement. Where no complement follows—as in *go out* or *turn around*—this book keeps the traditional label *adverb*; the Cambridge Grammar’s wider use, which counts such words as prepositions that happen to take no object (intransitive prepositions), is set out under “The boundaries of the class” below. The difference is one of analysis, not of fact, and nothing in what follows turns on the choice.')
# C3 middles support sentence (append to paragraph)
rep('C3',
 "A writer who chooses *reads well* over *is read with pleasure* is making a claim about the book, not about its readers.",
 "A writer who chooses *reads well* over *is read with pleasure* is making a claim about the book, not about its readers. A middle normally needs support—a manner adverb (*easily, well*), a modal, or negation—and it states a standing property of the subject, not a particular event: *This bread cuts easily* is a claim about the bread, true even when no loaf is being cut.")
# C4 basis sentence
rep('C4',
 "A note on this chapter’s basis: its central notion, *iconicity*, comes from rhetorical and literary scholarship—from Peirce’s account of the icon and Haiman’s development of it—not from the reference grammars, which do not treat the subject. It is stated on that basis throughout.",
 "A note on this chapter’s basis: its central notion, *iconicity*, is drawn from semiotics and linguistics—from Peirce’s account of the icon and its development by Jakobson and Haiman—but it is used here in the rhetorical and literary sense, as a claim about foregrounding in individual sentences, not as a typological claim about grammar; the reference grammars on this book’s shelf barely treat the subject. It is stated on that basis throughout.")
# C5 complement/modifier paragraph (insertion after anatomy paragraph)
rep('C5',
 "A noun phrase is a noun together with the words that cluster around it. The noun is the *head*. Everything else stands in one of three positions: a determiner in front, modifiers between determiner and head, and modifiers after the head.",
 "A noun phrase is a noun together with the words that cluster around it. The noun is the *head*. Everything else stands in one of three positions: a determiner in front, modifiers between determiner and head, and modifiers after the head.\n\nOne distinction inside the phrase must be added at once, because everything after the head is not a modifier in the same sense. A **modifier** adds information about the head noun; a **complement** completes the head’s meaning, and must be licensed by it. In *a length of black tape*—the first row of the table below—the phrase *of black tape* is a complement: it says what the length is a length *of*, and *a length* alone does not mean the same thing. In *the green glove silk slip with the tea-colored lace*, the phrase *with the tea-colored lace* merely adds a feature: a modifier. The difference is practical, not pedantic. A complement is bound to its head— it cannot be lifted out or reordered like a modifier—and the weight of the long noun phrases examined later in this chapter comes as often from stacked complements as from decoration.")
# C6(a) adjective-order unit (insertion after Compare paragraph; table marker omitted)
rep('C6(a)',
 "In the *Progressive Architecture* sentence, a torrent of visual and tactile adjectives spills directly into a matching catalog of nouns, mimicking the sensory profusion of the designs themselves.",
 "In the *Progressive Architecture* sentence, a torrent of visual and tactile adjectives spills directly into a matching catalog of nouns, mimicking the sensory profusion of the designs themselves.\n\n### The order of adjectives before a noun\n\nWhen several adjectives stand before a noun, their order is not free. Quirk’s grammar sorts premodifiers into four zones, running from the determiner toward the head: **I, Precentral**—peripheral, nongradable intensifiers (*certain, definite, sheer, complete, slight*); **II, Central**—the most adjectival adjectives, gradable qualities (*big, funny, intelligent, silent*); **III, Postcentral**—participles and colour adjectives (*retired, sleeping; red, pink*); **IV, Prehead**—the least adjectival, most nominal members: denominal adjectives of nationality, provenance, or relation (*American, Gothic; annual, economic, medical, political*) and attributive nouns themselves. Within the central zone there is a further order: nonderived adjectives before deverbal, and deverbal before denominal (*a tall attractive woman; a satisfied sleepy look*); among nonderived adjectives, size, length, and height come before other qualities (*a small round table, long straight hair, a tall angry man*); and subjective, evaluative adjectives come before the rest (*beautiful long hair*, not *long beautiful hair*).\n\nThe principle beneath the zones is a polarity: modifiers denoting relatively inherent, visually observable, objectively assessable properties stand nearer the head, and modifiers expressing the observer’s opinion stand farther from it. Quirk states it as a tendency, not a rule—there is “no total freedom,” but there is “plenty of room for difference of opinion”—and the familiar classroom sequence (opinion, size, age, colour, material) is a serviceable mnemonic for part of it, not the whole doctrine. Two consequences follow for the exhibits already quoted. First, an unbroken, comma-less string is hypotactic: each modifier scopes over everything that follows it, which is the grammatical fact behind the contrast, drawn above, between O’Faolain’s coordinate, comma-separated adjectives and Knowles’s cumulative string. Second, premodifier order tends to invert predicative order: *beautiful long hair* answers to *hair that is long and beautiful*.\n\nKnowles’s string—*glorious blazing golden limitless*—tests the doctrine and confirms its hedge. It runs evaluative (*glorious*, central and subjective) → participial (*blazing*, postcentral) → colour (*golden*, postcentral) → nonderived quality (*limitless*, central). At its last step it violates strict zone order: a central adjective stands after the colour adjective, inside the head. A rigid classroom sequence would have to call the book’s most rhapsodic exhibit wrong. Quirk’s formulation—tendencies, not absolute rules—explains both why the string is intelligible and why it feels like a surge: the order holds until the final adjective breaks it, and the break is part of the rapture.")
# C6(b) focus particles (insertion before the disjuncts paragraph)
rep('C6(b)',
 "Second, commas naturally isolate **sentence adverbs** (often called **disjuncts**)—adverbs that modify not the verb’s manner of action, but the speaker’s attitude toward the entire proposition or the conceptual domain within which the statement holds true:",
 "One small family deserves its own notice first: the **focusing adverbs** *only* and *even*. They do not modify an action; they aim the sentence’s attention, and their scope is whatever the reader takes them to govern. *Only* is famously mobile—*She only lent him the car*, *She lent only him the car*, and *She lent him only the car* make three different promises—and careful writers set it beside the word it limits, while allowing that idiom and rhythm sometimes argue for the looser placement. *Even* works by surprise: it marks its focus as the least expected member of a set (*Even the dean came*). Both are small levers with long arms. The sentence adverbs taken up next are their larger cousins: where *only* and *even* fix the scope of a word or phrase, the disjunct fixes the scope of the whole proposition.\n\nSecond, commas naturally isolate **sentence adverbs** (often called **disjuncts**)—adverbs that modify not the verb’s manner of action, but the speaker’s attitude toward the entire proposition or the conceptual domain within which the statement holds true:")
# C17 disjunct caution (insertion after the same paragraph — applied after C6(b) since anchor sentence still unique)
rep('C17',
 "Second, commas naturally isolate **sentence adverbs** (often called **disjuncts**)—adverbs that modify not the verb’s manner of action, but the speaker’s attitude toward the entire proposition or the conceptual domain within which the statement holds true:",
 "Second, commas naturally isolate **sentence adverbs** (often called **disjuncts**)—adverbs that modify not the verb’s manner of action, but the speaker’s attitude toward the entire proposition or the conceptual domain within which the statement holds true:\n\nA terminological caution. Quirk’s grammar splits the class this chapter gathers under *disjuncts*. Ransom’s *mortifyingly* is, in Quirk’s terms (Ch. 8), a content (attitudinal) disjunct: it comments on the truth or manner of the proposition itself. Blackmur’s pair, *intellectually* and *imaginatively*, are not disjuncts in Quirk at all but viewpoint subjuncts: they delimit the domain within which the statement holds. *An Advanced English Grammar* supports the broader use, and this chapter keeps it—*disjunct* here covers both the speaker’s attitude toward the proposition and the domain within which it is offered—but the reader who goes to Quirk should know that the split exists and that this book’s use is the wider one, deliberately chosen.")
# C7 Editor's Note (insertion before '# Preface')
NOTE = """# Editor’s Note

## The book and this edition

*Grammar as Style* was first published in 1971 by Holt, Rinehart and Winston, Inc. (Library of Congress Catalog Card Number 70-133048). This edition retains Virginia Tufte’s text, chapter order, and examples as its basis. The revision corrects errors, restores material, updates the grammatical analysis at points where the reference grammars on which the revision rests—the *Cambridge Grammar of the English Language* chief among them—have settled questions the original left open, and adds examples from writers published after 1971. The companion volume, *Grammar as Style: Exercises in Creativity*, has been revised on the same principles.

## The examples, then and now

The Preface describes the book’s samples as twentieth-century fiction and nonfiction, many of them “written in the past five years.” That was accurate in 1971. The revised book quotes a wider span: the original examples stand, and examples first published as late as 2006 have been added (among them Cormac McCarthy’s *The Road*). The Preface is reprinted in Tufte’s 1971 voice and has not been rewritten to accommodate the later examples; this note, not the Preface, is the description of the corpus as it now stands.

## Two chapters in particular

Two chapters are not straight restorations of the 1971 text, and the reader is entitled to know it. Chapter 8, “Dependent Clauses,” is a merger commissioned for this edition: the surviving revised text, the 1971 chapter’s example stock, and newly written analysis were combined into a single chapter. Chapter 12 was completed from the printed 1971 chapter, restoring its taxonomy and exhibit series where the revised draft had left the chapter short. In both chapters the analysis follows the house doctrines stated in Chapter 2 and Chapter 8’s note on terms.

## The indexes

The Bibliography-Index of Authors and Editions Quoted and the Index of Terms are printed at the end of the book. Every page reference in both indexes is to the pagination of the 1971 edition. This edition is paginated afresh; the indexes are retained as records of the original book, and their references should be read on that basis.

"""
rep('C7', '# Preface', NOTE + '# Preface')
# C8 Index of Terms headnote
rep('C8', '# Index of Terms\n',
 "# Index of Terms\n\nThis index is reprinted as it stood in the 1971 edition. Its page references are to that edition’s pagination, not to the pagination of this edition, and its terminology is the 1971 book’s: a term as indexed here may since have been narrowed, renamed, or superseded in the revised text—*equative*, for example, is retained in this index in its 1971 breadth, where the revised Chapter 2 reserves it for the limiting case. Entries should be read as a record of the original book.\n")
# C9 headnote amendment
rep('C9-head',
 "Authors who are quoted in *Grammar as Style* are listed alphabetically, with the page numbers of *Grammar as Style* on which the quoted matter appears italicized and enclosed in parentheses at the end of each entry. The particular edition of each book quoted is identified by title, publisher, and date. Where it is of special interest, the date of *first* publication of a work is added in parentheses.",
 "Authors who are quoted in *Grammar as Style* are listed alphabetically, with the page numbers of the 1971 edition of *Grammar as Style* on which the quoted matter appears enclosed in parentheses at the end of each entry. Entries carried over from the 1971 edition identify the particular edition of each book quoted by title, publisher, and date; where it is of special interest, the date of *first* publication of a work is added in parentheses. Entries added in this edition are given in a shorter form—author, title, and date only—and follow the same alphabetical order and the same parenthesised page references.")
# C9 Wimsatt: convert first orphan continuation into the full-form lead
rep('C9-Wimsatt',
 "——, *The Prose Style of Samuel Johnson*. New Haven, Conn.: Yale University Press, 1941 (5)",
 "Wimsatt, William K., Jr., *The Prose Style of Samuel Johnson*. New Haven, Conn.: Yale University Press, 1941 (5)")
# C10 usually insertions
rep('C10a', 'to which any answer at all would be superfluous', 'to which any answer at all would usually be superfluous')
rep('C10b', 'assuming the desired answer and leaving room for little else:', 'assuming the desired answer and usually leaving room for little else:')
# C12 Cousins italics
rep('C12-Cousins',
 "> This is not just a matter of enlarged responsibility that is proportionate to the growth of the nation, the intensification of its problems, or its involvement in world affairs at a time when the world has become a single enclosure.",
 "> This is not just a matter of enlarged responsibility *that is proportionate to the growth of the nation, the intensification of its problems, or its involvement in world affairs at a time when the world has become a single enclosure.*")
rep('C12-Cousins2',
 "The fear that one man or a small group of men could *capture a nation and perpetuate themselves in power* convinced",
 "The fear *that one man or a small group of men could capture a nation and perpetuate themselves in power* convinced")
rep('C12-Cousins3',
 "What the Constitution-makers could not anticipate was that within two centuries an imbalance would be created because of vast pressures brought to bear directly on the Presidency.",
 "*What the Constitution-makers could not anticipate* was *that within two centuries an imbalance would be created because of vast pressures brought to bear directly on the Presidency.*")
# C12 Frye italics
rep('C12-Frye1',
 "Taste, when acquired, may in turn lead to general theories about the process or products of literature, if a general theory happens to be the bent of a critic’s interest.",
 "Taste, *when acquired,* may in turn lead to general theories about the process or products of literature, *if a general theory happens to be the bent of a critic’s interest*.")
rep('C12-Frye2',
 "gives us the conception of the study of literature as organized by a theory of criticism, which is what is usually meant by poetics.",
 "gives us the conception of the study of literature as organized by a theory of criticism, *which is what is usually meant by poetics*.")
# C14 there rewrite
rep('C14a',
 "A distinction is worth drawing here, because the same word does two jobs. The sentences above are **existential**: *there* is a dummy, the verb is *be*, and the clause asserts that something exists. The Tolkien sentence below is **presentational**: *there* keeps a trace of its locative force, the verb is one of existing or appearing in a place, and the clause does not merely assert a hobbit but sets him on the scene. Modern grammar (CGEL §6.3) keeps the two apart; this book follows it.",
 "A distinction is worth drawing here, because the same word does two jobs—but it is not the distinction the older grammars drew. In both sets of sentences *there* is the same dummy word, bleached of its locative meaning and reanalysed as a pronoun (CGEL §6.1); no trace of place survives in it. What differs is the verb. The sentences above are **existential**: the verb is *be*, and the clause asserts that something exists. The Tolkien sentence below is **presentational**: the same dummy *there* stands with a verb other than *be*—typically a verb of appearing, existing, or remaining, here *lived*—and the clause does not merely assert a hobbit but presents him on the scene, the scene-setting being done not by *there* but by the locative phrase that opens the sentence, *In a hole in the ground*. Modern grammar (CGEL §§6.1, 6.3) keeps the two apart on exactly this test; this book follows it.")
rep('C14b',
 "and an existential *there* closes the series", "and a presentational *there* closes the series")
# C15(i) verbal appositive cross-reference
rep('C15(i)',
 "a parenthetical verbal appositive—*mused* restated and expanded—is slipped in",
 "a parenthetical verbal appositive, in Chapter 11’s sense—*mused* restated and expanded—is slipped in")
# C18 for caveat (insertion before 'Students are sometimes puzzled')
rep('C18',
 "Students are sometimes puzzled that *for* belongs in this chapter",
 "The table’s labels are this book’s working toolkit, not settled doctrine. The Cambridge Grammar (Ch. 15) counts only *and*, *or*, *but*, and *nor* as coordinators proper, treating *so* and *yet* as adverbs and *for* as a preposition—on the ground that a *for*-clause behaves as a subordinate content clause, not as a coordinate. This book keeps *for* among the marginal coordinators, for the behavioural reasons the fronting test below sets out; the reader who goes to the Cambridge Grammar should know that its filing differs, and why.\n\nStudents are sometimes puzzled that *for* belongs in this chapter")
# C19 Exclamative
rep('C19a', '# Chapter 12: Interrogative, Imperative, Exclamatory', '# Chapter 12: Interrogative, Imperative, Exclamative')
rep('C19b', '## The Exclamatory Sentence', '## The Exclamative Sentence')
# C20 names + weigh
rep('C20a', 'Roualt, Marin, Hartley', 'Rouault, Marin, Hartley')
rep('C20b', 'Faggi, LaChaisse, Zorach', 'Faggi, LaChaise, Zorach')
rep('C20c', 'Let us not weight in grudging scales', 'Let us not weigh in grudging scales')
# C21.2 seven coordinators caveat
rep('C21.2',
 "And the seven coordinators — *and, but, for, so, or, nor, yet* — when they open a sentence,",
 "And the seven coordinators — *and, but, for, so, or, nor, yet* (four core and three marginal, in Chapter 7’s terms) — when they open a sentence,")
# C21.3 quotative reconciliation
rep('C21.3',
 "Quotative inversion obeys the pronoun rule exactly: *said Mrs. Ramsay* and *said Fern*, but *she said* — never *said she* except in archaic or facetious prose.",
 "Quotative inversion obeys the pronoun rule exactly: *said Mrs. Ramsay* and *said Fern*, but *she said* — never *said she* except in archaic or facetious prose—the newsmagazine affectation exhibited later in this chapter (*Complained he*) is the facetious case in modern dress.")
# C21.4 reader-recovery conform
rep('C21.4',
 "The practical rule follows: a participial branch should either stand next to the noun it modifies or be unmistakably attached to the subject.",
 "The practical rule follows from the recovery test, not from position: a participial branch is sound if the reader recovers its understood subject without a false start, and faulty—dangling—if the reader recovers the wrong subject, even for a moment, wherever the branch stands.")

errors = []
for item, old, new in R:
    c = text.count(old)
    if c != 1:
        errors.append(f'{item}: OLD occurs {c} times: {old[:70]!r}')
if errors:
    print('ABORT — no file written:')
    for e in errors: print(' ', e)
    sys.exit(1)
for item, old, new in R:
    text = text.replace(old, new)

# C21.1 clarifying sentence after the Ch.9 inversion table (insert before the 'Two general facts' paragraph)
anchor = 'Two general facts about these constructions'
assert text.count(anchor) == 1, 'C21.1 anchor'
text = text.replace(anchor, "One point in the table needs a word. Where the verb is *be*, as in *Nor was there any normal forage*, the fronted negative triggers the same subject–auxiliary pattern, with *was* itself doing the auxiliary's work; where a fronted phrase brings the whole verb before the subject, as in the Mills passage discussed below, the book speaks of subject–verb inversion of the copula. The construction is one; the label follows which part of the verb phrase has moved.\n\n" + anchor)

open(PATH, 'w', encoding='utf-8').write(text)
print(f'STAGE 2 APPLIED: {len(R)+1} replacements; new size {len(text.encode())}; sha256 {hashlib.sha256(text.encode()).hexdigest()[:12]}')
