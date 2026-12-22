#!/usr/bin/env python3
"""Stage 3 application: DEEP_RULING_SUPPLEMENT Groups A + B + incorporated items.
Every replacement is count-asserted at exactly 1 on the current text before it is
applied; any failure aborts the whole run before anything is written."""
import re, sys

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

def rex(label, pattern, new):
    global text
    n = len(re.findall(pattern, text))
    if n != 1:
        failures.append(f'{label}: regex count {n} (expected 1)')
        return
    text = re.sub(pattern, new.replace('\\', '\\\\'), text, count=1)

# ---------------- Group A ----------------
lit('A1', 'the long subordinate clause, itself in free modification set off by a comma and introduced by *when*',
    'the long supplementary relative clause, set off by a comma and introduced by the relative adverb *when*, which modifies *moment*')
lit('A2a', 'Inserted between a subject and its verb—or between a verb and its complement—a **mid-branching** adverbial clause briefly suspends the sentence’s forward momentum.',
    'Inserted between a subject and its verb—or between a verb and its complement—a **mid-branching** adverbial clause briefly suspends the sentence’s forward momentum; an insertion may also stand between a fronted adjunct and the subject it delays, as in the Márquez sentence that follows, and there too the delay is the point.')
lit('A2b', 'The *as*-clause is wedged between the fronted time phrase and the subject it delays.',
    'The *as*-clause stands between the fronted time phrase and the subject it delays—before the subject, not inside the clause: the delay is real, but it is the delay of an opening, not of an interruption.')
lit('A3', 'The four words of resolution', 'The five words of resolution')
lit('A4', 'Two past participles register what is accomplished (*re-asserted, renewed*)',
    'Four past-participial forms stand in the sentence: *distorted* and *frayed*, which stage 2 above filed as adjectives in “a distorted, frayed moon,” and the two that register what is accomplished (*re-asserted, renewed*)')
lit('A5', 'Mantel opens *Wolf Hall* with a triad of isolated modifiers—two past participles (*Felled, dazed*) subsiding into a pure adjective (*silent*)—making',
    'In its second sentence, *Wolf Hall* gives a triad of isolated modifiers—two past participles (*Felled, dazed*) subsiding into a pure adjective (*silent*)—making')
lit('A7', 'and the second word of the title *Up the Down Staircase*',
    'and the third word of the title *Up the Down Staircase*')
lit('A8', 'Underlines that *two* elements apply together (rarely used for three or more).',
    'Underlines that *two* elements apply together; *both* is restricted to exactly two coordinates, and a third coordinate is ungrammatical, not merely rare.')
lit('A9', '(think of what novelists like Dostoevsky and Stendahl and Faulkner, among others equally preeminent, have made of this theme!)',
    '*(think of what novelists like Dostoevsky and Stendhal and Faulkner, among others equally preeminent, have made of this theme!)*')
lit('A10', '**degree modifier** (*sharply white*)', '**degree modifier** (*very white*)')
lit('A11', 'Not one connector appears, and the three middle sentences share no words with one another.',
    'No connective adverbial or subordinating conjunction links the sentences; the only coordinator in the passage is the *and* inside the fourth sentence, and the third and fourth sentences share the verb *travel* (and the article *the*).')
lit('A12i', 'distilled into three bare pairs of identical grammatical shape, separated by semicolons.',
    'distilled into three bare pairs of nearly identical grammatical shape, separated by semicolons: the second pair is noun + particle (*out*), and the third pair’s *stop* is ambiguous between noun and verb.')
lit('A12ii', 'sketching youth and early adulthood in two or three words each.',
    'sketching youth and early adulthood in one to three words each (*marries* is a single word).')
lit('A13', 'Three appositives rename the subject without advancing the predicate.',
    'One subject complement, *a persistent offering of obstacles*, renames what the subject *It* stands for, and one appositive noun phrase, *a calculated system…*, renames that complement—two noun phrases in all, neither of them renaming the subject itself.')
lit('A14', 'Every unit has the same frame, *a time to . . .*, and the units come in opposed pairs',
    'Every unit after the colon has the same frame, *a time to . . .*, and the units come in opposed pairs')
lit('A15', 'Francis Christensen, examining the first 200 sentences from works by 20 American authors, found something before the subject in less than a quarter of them.',
    'Francis Christensen, examining four thousand sentences—the first 200 sentences from works by each of 20 American authors—found something before the subject in less than a quarter of them.')
lit('A16', '——, "Newspaperman," *The New Yorker*, January 5, 1952 (164)',
    'Thurber, James, "Newspaperman," *The New Yorker*, January 5, 1952 (164)')
lit('A17', 'Together they carry him progressively farther from the work, until *out of* removes him from existence altogether.',
    'Together they carry him progressively farther from the work. The sentence then removes him from existence by a separate device: he is *refined out of existence*, where *out of* belongs to the participial phrase, not to the four-preposition series.')
lit('A18', 'Used deliberately, it brilliantly evokes a child’s breathless perspective or the unstudied flow of spoken storytelling—a technique Mark Twain perfected across *Adventures of Huckleberry Finn*:',
    'Used deliberately, it brilliantly evokes a child’s breathless perspective or the unstudied flow of spoken storytelling. The passage that follows is Agee’s:')

# ---------------- Group B ----------------
lit('B1-intro', 'Three constructions strand the preposition; of the three, only the passive strictly requires the stranding:',
    'Eight constructions strand the preposition (CGEL, Ch. 7 §4.1). In the first four, the preposition may instead be fronted with its complement—in principle, and subject to register; in the remaining four, stranding is the norm and each construction has its own escape, given in the last column. One construction not in the table strands obligatorily: the fused relative (*the only kind of construction where a stranded preposition cannot be fronted is the fused relative construction*—*what graffiti artists write on*, where *\\*on what graffiti artists write* is impossible):')
rex('B1-table', r'\| Construction[^\n]*\n\|[-\s|]+\|\n\| Question in ordinary register[^\n]*\n\| Passive[^\n]*\n\| Relative clause with no relative pronoun[^\n]*',
    '| Construction | Stranding example | Fronting |\n'
    '|--------------|-------------------|----------|\n'
    '| Preposing | *the house in which she lived* / *the house which she lived in* | Fronting available: the preposition is fronted, with its complement, to the head of the phrase |\n'
    '| Open interrogative | *What are you looking at?* | Fronting available in principle (*At what are you looking?*), formal in register |\n'
    '| Exclamative | *What a mess he got himself into!* | Fronting available in principle |\n'
    '| *Wh* relative | *the life out of which the words came* / *the life which the words came out of* | Fronting available in principle |\n'
    '| Non-*wh* relative | *the life the words came out of* | No fronting within the construction; the escape is to change to a *wh* relative (*the life out of which the words came*) |\n'
    '| Comparative | *As dreams are made on* (see the *Tempest* quotation above) | No fronting; the escape is reduction of the comparative clause |\n'
    '| Hollow clause | *a man to talk to* | No fronting; the escape is a change of construction |\n'
    '| Passive | *She was laughed at.* | No fronting; the escape is the active (*They laughed at her*)—the passive is the one construction in the table that strictly requires the stranding |')
lit('B1-tempest', 'The construction, which grammarians now call a *stranded* preposition, is older than Chaucer and has never been absent from good English:',
    'The construction, which grammarians now call a *stranded* preposition, is older than Chaucer and has never been absent from good English. The first example below is comparative stranding—the *as*-clause of comparison strands its preposition, a construction the table at the end of this section sets out in full:')
lit('B2', 'Excludes both (or all) elements; clauses opening with *neither* or *nor* require inversion.',
    'Excludes both (or all) elements; a second clause opening with *nor* requires inversion, but correlative *neither* cannot itself open a main clause—clause-initial inverted *Neither…* is the adverb use, not the correlative.')
lit('B3-headnote', 'In the first group below, the clause is partly unspoken—an **elliptical subordinate clause**, whose missing subject and verb the reader supplies without noticing the gap (the completions are given in brackets):',
    'In the first group below, the clause is presented in print as partly unspoken—an **elliptical subordinate clause**, whose missing subject and verb the reader is said to supply without noticing the gap. The brackets are the 1971 book’s own, and they do not all do the same work: only a bracket that supplies exactly the words the grammar leaves out is a completion. Of the three exhibits that follow, none of the brackets is a straightforward completion, and the differences are the lesson of the group.')
lit('B4i', '### An Inversion that Clarifies', '### A Fronting that Clarifies')
lit('B4ii', "Joyce's inversion is of object and object complement",
    'Joyce’s fronting is of object and object complement, inside the verb phrase and with no inversion of subject and verb')
lit('B4iii', 'True inversions lifted from the predicate can produce the same circling effect.',
    'Frontings lifted from the predicate can produce the same circling effect.')
lit('B4iii-b', 'the more striking inversions', 'the more striking of these departures')
lit('B4iv', 'Nothing is wrong with these inversions, and nothing would have been wrong with their passive alternatives.',
    'Nothing is wrong with these frontings, and nothing would have been wrong with their passive alternatives.')
lit('B5', '### Other Unobtrusive Inversions',
    'One inversion the map so far omits belongs to the subordinate clause. In a conditional adjunct, the auxiliary may precede the subject and the subordinator *if* disappears: *Had I known earlier*, *Were she to refuse*, *Should you need help*. The construction—conditional inversion—takes only three auxiliaries, *had*, *were*, and *should*, and it is formal in register; the *if*-clause it replaces remains the ordinary form. It is subject–auxiliary inversion, not subject–verb: no lexical verb can stand in the auxiliary’s place (*\\*Knew I earlier* is not English). A chapter on inversion is incomplete without it, because it is the one inversion that does its work inside a dependent clause, where the reader may not notice that any inversion has occurred.\n\n### Other Unobtrusive Inversions')
lit('B6-comp2', 'Some grammars nonetheless classify such sentences as clausal apposition. Others treat them as two independent clauses linked by explanatory punctuation. We need not settle the dispute.',
    'Some grammars use the term *appositive clause*—but for a different construction, the noun content clause (the *that*-clause completing a noun, as in *the belief that all celestial bodies orbited the Earth*), which this chapter does not exhibit; no grammar on the reference shelf classifies the colon-clause parallel as apposition, and CGEL expressly denies apposition for it. Others treat them as two independent clauses linked by explanatory punctuation.')
lit('B8', 'The first group of interrogatives below, then, are leading questions, assuming the desired answer and usually leaving room for little else:',
    'The *rhetorical question* is what might be called a question after the fact, an announcement that we have arrived at an answer, and a celebration of the fact that to form a question in the face of such unquestionable fact is to do so simply for ironic emphasis.\n\nThe first group of interrogatives below, then, are leading questions, assuming the desired answer and usually leaving room for little else:')
lit('B9-part2', 'In fiction, an imperative may be addressed to the self rather than to another person:',
    'The three exhibits that follow stood, in the 1971 book, inside the five-type taxonomy: Baldwin’s as a Type 1 standard command, Cornford’s as the first exhibit of Type 2, and Woolf’s as a Type 5 rhetorical imperative. They are discussed here, outside the taxonomy, because the points they make—about self-address, about guidance, and about the wish-like *let*—are clearer in this order; the re-housing is the revision’s, and is recorded here so that a reader comparing editions is not misled.\n\nIn fiction, an imperative may be addressed to the self rather than to another person:')
lit('B10-limb1', 'The next class of samples we will call the imperative of permission, which employs the verb “let” and which may take as its object the first person singular:',
    'The next class of samples we will call the imperative of permission. Its characteristic form employs the verb “let”, which may take as its object the first person singular; but the type is not confined to *let*, as its climactic exhibit—the Russell peroration, framed by *Be it ours…*—shows:')
lit('B10-limb2', 'The same “let” form is used in our last examples as a kind of heightening device to create the rhetorical imperative:',
    'The “let” form is used in most of our last examples as a kind of heightening device to create the rhetorical imperative; the closing exhibit opens, exceptionally, with two plain imperatives—*Break up the forms and melt the letters back*—before its *let*-series begins:')
lit('B10-limb3', 'the leading question, which Perry Mason is allowed to ask only of hostile witnesses because it is designed to imply and to elicit the answer it intends',
    'the leading question, which Perry Mason is allowed to ask on cross-examination of any witness—leading questions being generally permitted on cross-examination, restricted on direct examination, and allowed on direct only of a hostile witness—because it is designed to imply and to elicit the answer it intends')
lit('B11-sub2', 'A second common passive pattern uses *get*:',
    'A second passive pattern uses *get*—common as a type in the literature, but extremely rare in text, occurring only in conversation (and occasional colloquial fiction) and accounting for only about 0.1% of all verbs even there:')
lit('B11-sub3', 'A ditransitive verb yields two passives, and both belong in a writer’s ear. From *They gave Mary the book*, English promotes either object: the recipient (*Mary was given the book*) or the thing given (*The book was given to Mary*).',
    'A ditransitive verb yields two passives, and both belong in a writer’s ear. From *They gave Mary the book*, English promotes either object: the recipient (*Mary was given the book*) or the thing given (*The book was given to Mary*). One restriction belongs with the second form: the passive in which the thing given becomes subject while the recipient stands without *to*—*The book was given Mary*—is hardly possible in American English and limited even in British English (CGEL §10.1.2); the *to*-form, *The book was given to Mary*, is the safe second passive.')
lit('B11-sub5', 'The first is a non-finite passive phrase; the second is a headline fragment with the auxiliary omitted.',
    'The first is a non-finite passive phrase; the second is a headline fragment in the bare passive—the passive in its unexpanded form, which contains neither *be* nor *get* (CGEL §10.1.1).')
rex('B12-limb1', r'\| \*\*Conjunction\*\*[^\n]*',
    '| **Conjunction**      | Signals an additive, adversative, causal or temporal relation | *and, but, for, yet, however, therefore, then*                                                       |')
lit('B12-limb2', 'simple repetition, synonymy, pronoun substitution and demonstrative reference up to the most complex patterns of parallelism. We begin with the simplest.',
    'simple repetition, synonymy, reference and substitution up to the most complex patterns of parallelism. Reference, carried chiefly by pronouns, demonstratives and the definite article, points back (or forward) to something already present in the text; it is not substitution, which puts a different word—a substitute form such as *one* or *do so*—in the place of what it stands for. We begin with the simplest.')
lit('B12-limb3', 'The passage shows how much linkage a confident writer can carry on reference alone, and how the definite article—*the* spite—is itself a',
    'The passage shows how much linkage a confident writer can carry without a single conjunction—on reference, substitution, ellipsis and reiteration together, of which reference is only the largest share—and how the definite article—*the* spite—is itself a')
lit('B12-companion', '*the spite*, with its definite article, repeats *spiteful* as a noun and marks it as already known; *its* takes us back to the house itself. Four short sentences, seven ties, and not one conjunction.',
    '*the spite* carries two ties at once: its definite article marks the referent as already known (reference), and *spite* itself repeats *spiteful* as a noun (reiteration)—one element, two ties, by Halliday and Hasan’s own counting (their [1:3] precedent, where a single element carries a reference tie and a repetition tie together); *its* takes us back to the house itself. Four short sentences, seven ties—ellipsis one; *it* and *so did* two; *each*, *the*, *spite* and *its* four—and not one conjunction.')
lit('B13', 'Here pairing and chiasmus combine. The subject of the first clause (*Art*) and the complement of the second (*the flux and the dying*) exchange positions, and the paradox lands on the final verb.',
    'This is not chiasmus, by the table’s own definition: chiasmus repeats parallel elements in reverse order (ABBA), and here nothing repeats—*Art*, *permanent and primary* and *the flux and the dying* each occur once. It is antithesis with ellipsis. The two noun phrases do not exchange positions: both occupy subject position, *Art* in the first clause and *the flux and the dying*—subject, not complement, of the second clause, whose verb is *is*. What reverses is not the order of repeated elements but the valuation: permanence is denied to art and transience is asserted as its essence, the second clause supplying by ellipsis the predicate the first clause withholds.')
lit('B14-limb1-body', '**2. Degree and Manner Adverbs Modifying Adjectives.** Unlike mobile clause adverbs, an adverb that modifies an adjective (or another adverb) is syntactically bound directly in front of its target.',
    '**2. Degree and Manner Adverbs Modifying Adjectives.** Unlike mobile clause adverbs, an adverb that modifies an adjective (or another adverb) is syntactically bound to its target—directly in front of it in the general case, but behind it in two standing exceptions: *enough* follows the adjective it modifies (*serious enough*), and *indeed* may follow it for emphasis (*serious indeed*, in this chapter’s own Lillard exhibit).')
lit('B14-limb1-table', 'tightly bound right before the headword as degree modifiers',
    'bound to the headword, before it in the general case; *enough* and *indeed* follow it')
lit('B14-IC54', 'that nobody could thereafter bear to think of', 'that could not thereafter be thought of')
rex('B14-limb2', r'Leavis.s three noun-plus-participle compounds distill Dickensian physical grotesquerie into three compounds',
    'Leavis’s compounds—one noun-plus-participle compound, *brandy-soaked*, and two denominal *-ed* adjectives, *game-eyed* and *flabby-surfaced*, adjectives formed from a noun phrase by the suffix *-ed*, “having” what the phrase names (CGEL Ch. 19 §5.8), not participles at all—distill Dickensian physical grotesquerie into three words')
lit('B14-limb3', 'each ending on an isolated postpositive adjective (*musical . . . irrevocable*)',
    'each ending on a predicative adjective in an elliptical clause (*musical . . . irrevocable*—Big Ben striking, understood)')
lit('B14-limb4', 'adjectives like *utter, mere,* and *former* can appear only attributively, as in *utter nonsense*',
    'adjectives like *utter* and *mere* can appear only attributively, as in *utter nonsense*; *former* belongs with them in its ordinary use, with one standing exception—CGEL’s fused-head construction (Ch. 6 §4.1), in which *the former* itself stands as head of the noun phrase')
rex('B15-limb1', r'1\. \*\*Convertibility:\*\* [^.]*\.',
    '1. **Convertibility:** Any independent clause that is a statement can be converted into a dependent clause and attached to, or inserted within, another sentence. The qualifier matters: there is no subordinate imperative construction, so a command as such cannot be converted—only reported, in a content clause (*He told them to leave* is not the imperative subordinated).')
lit('B15-limb2', 'or they can float outside the grammatical core as free modifiers at the beginning, middle, or end of a sentence.',
    'or they can float outside the grammatical core as free modifiers at the beginning, middle, or end of a sentence. This principle states a positional likeness, and it should be read as one: CGEL (Ch. 2 §11) rejects functional analogies between subordinate clauses and word categories as a basis of classification, and this chapter’s own classification, in the table that follows, does not rest on the analogy.')
rex('B15-limb3a', r'In the second, \*that\* is a relative pronoun:.*?—\*the letter which he wrote\*',
    'In the second, *that* is the relative marker: it does no work inside its clause itself—the object of *wrote* is a gap, the relativized element missing, not replaced—but it marks the clause as a relative clause pointing back to *letter*, and it can be replaced by *which*—*the letter which he wrote*')
rex('B15-limb3b', r'\(relative: \*that\* is the thing she spread\)',
    '(relative: the clause has an object gap—she spread [the news])')
lit('B15-limb4', 'McCarthy strings four short prepositional phrases inside', 'McCarthy strings a series of short prepositional phrases inside')
lit('B16-limb1', 'A negative or near-negative element placed first (*nor, neither, never, nowhere, not till, not only, no sooner, scarcely, hardly, little*) obliges the auxiliary to precede the subject.',
    'A negative or near-negative element placed first (*nor, neither, never, nowhere, not till, not only, no sooner, scarcely, hardly, little*) obliges the auxiliary to precede the subject only when the negation has scope over the whole clause. Where the fronted negative is confined to an adverbial, no inversion follows: *No doubt he will issue…*; *Not surprisingly, most studies have…*; *Not many years ago, it seemed…* (LGSWE §11.2.3.2C).')
lit('B16-limb3', 'Full subject–verb inversion is triggered, quietly, by sequence adverbs (*first, then, next*), by *thus* and *so*, by comparatives, and above all by adverbials of place and direction.',
    'Full subject–verb inversion is triggered, quietly, by sequence adverbs (*first, then, next*), by *thus*, and by degree *so*—which takes subject–operator inversion, not full inversion (LGSWE §11.2.3.2D)—by comparatives, and above all by adverbials of place and direction. Inversion after these triggers is a tendency governed by the complexity and information value of the subject and the verb, not an automatic rule: where the subject is light and the verb carries little new information, the uninverted order remains available (LGSWE §11.2.3.1G).')
lit('B17-framing', 'A free modifier can be recognized by three tests:',
    'The master contrast is between two kinds of post-head material. A **supplement** is loosely attached to its anchor: it is not integrated into the syntax of the main clause, its anchor is the whole clause or a noun phrase in it, and it stands outside the clause’s valency. A **bound modifier** (restrictive relative clause, complement) is integrated: it is selected by, or restricts, its head, and cannot be detached without changing what the head denotes. The three familiar tests are practical diagnostics of that contrast, not definitions of it:')
rex('B17-delrow', r'\| \*\*Deletion\*\*[^\n]*',
    '| **Deletion**    | Can be removed; the base clause stands complete in structure (its meaning is of course the poorer) | Removal leaves a grammatical clause too, but strips an integrated part of its structure—the relative clause’s clause is not a supplement but a constituent |')
lit('B17-demo', 'and its content could travel: *having sold me the car, the man was lying*.',
    'and its content could travel—though what travels is the content re-expressed as a gerund-participial supplement, not the relative clause itself moved: *having sold me the car, the man was lying*.')
lit('B17-limb4', 'In each case the recapitulation is the grammatical subject, so the reader is handed the stack of modifiers and told, in one word, what to attach it to.',
    'In two of the three cases the recapitulation is the grammatical subject—Trilling’s *this* and Blackmur’s *reading all this*—so the reader is handed the stack of modifiers and told, in one word, what to attach it to. Albee’s case is the exception that proves the device’s flexibility: his recapitulated *with the exception of that* is a fronted prepositional adjunct, and the grammatical subject is the list that follows it.')
lit('B17-limb5', '| After the base clause  | **Right-branching** | Loose, or *cumulative* | States first, elaborates afterwards',
    '| After the base clause  | **Right-branching** | Loose, or *cumulative* (when the additions are free modifiers—see the definition below) | States first, elaborates afterwards')
lit('B18-limb1', 'Joyce leaves the second *neither* understood before *church*, tightening four stark absences into a chill portrait of isolation.',
    'Joyce’s single *neither* marks a four-term multiple coordination—*neither* companions *nor* friends, church *nor* creed—with no second *neither* present or understood (CGEL §2.4); the single marker tightening four stark absences into a chill portrait of isolation.')
lit('B18-limb2', 'No subordinator could replace that *So*, and no grammatical rule forbids it.',
    'No subordinator could replace that *So* without demoting the clause to a dependent and reversing its logic—and leaving a fragment in place of the sentence; and no grammatical rule forbids it.')
lit('B18-limb3', '(Reversing the clauses reverses the event.)',
    '(The sequence is an implicature, not an entailment: reversing the clauses reverses the implicated sequence of events, and the order can be explicitly cancelled—*…and phoned his wife, though I don’t know which he did first*.)')
lit('B19-limb1', 'An **analogue** resembles its object in one particular respect and in no other.',
    'An *analogue*, as this chapter uses the word, is a structure whose shape resembles what it presents in at least one respect—and ordinarily in several at once: the chapter’s own map example resembles its coastline in outline, in relative distance, and in direction together, and no authority on the reference shelf restricts the term to a single respect.')
lit('B20-limb1', 'A preposition connects by subordinating, attaching a noun to the sentence as a modifier of something else.',
    'A preposition connects by subordinating: it takes its object—a noun phrase, or any of the other complements the object table in this chapter sets out—and the phrase it forms may modify a noun or a verb, complete a verb or an adjective, or serve as predicate after *be*.')
lit('B20-limb3', 'Every nominalization therefore costs at least one preposition.',
    'Every nominalization therefore costs at least one reattachment device—a preposition, or a possessive, which reattaches with no preposition at all (*the sequences’ convergence*; compare the *of*-table below, where *the poem’s argument* is the possessive alternative, and revision step 4, “Try the possessive”). The preposition is the default cost, not the only one.')

# ---------------- Incorporated by reference ----------------
lit('I-C5.1', 'Placed **medially**, expanded adverbials interrupt the expected flow from subject to verb, or from verb to object, creating parenthetical suspension that increases the weight of what follows:',
    'Placed **medially**, adverbials—expanded and single-word alike—interrupt the expected flow from subject to verb, or from verb to object, creating parenthetical suspension that increases the weight of what follows. (Breslin’s series, which follows, mixes the two kinds: *somewhere* and *somehow* are single words; only *after a long struggle* is expanded. It illustrates medial placement of adverbials generally, not of expanded adverbials specifically.)')
lit('I-C5.2', 'In both Mumford and Updike, the main predication finishes early; the trailing adverbial series transforms a static statement into a journey through landscape.',
    'In Updike, the main predication finishes early, complete at *Wilson Avenue*. Mumford’s sentence is an *it*-cleft—*it is in the pioneer’s secret pride that…*—and its trailing series (*in distant historic territory, over the buried ashes…, near a spring…*) stands inside the cleft’s *that*-clause, not after a completed main predication; the early-completion effect is real there too, one clause level down. In both, the trailing adverbial series transforms a static statement into a journey through landscape.')
lit('I-C5.3', 'by delaying long, syntactically complex subjects—such as Lillard’s triple *of*-phrases or McCarthy’s expanding vista ending on *a few last wolves*—inversion prevents the verb (*are, lie, lies*) from being stranded awkwardly at the tail end of a top-heavy sentence.',
    'by delaying long, syntactically complex subjects—such as Lillard’s second subject, a triple *of*-phrase series (*the dangers of prodigality, of valuing change…, of destroying the basic elements…*), where his first is long by an infinitival chain with a single *of*, or McCarthy’s expanding vista ending on *a few last wolves*—inversion prevents the verb (*are, lie, lies*) from being stranded awkwardly at the tail end of a top-heavy sentence.')
lit('I-C5.5', 'At the furthest extreme, finite main verbs disappear altogether, leaving verbless **nominal-adjectival fragments** in which modification alone sustains the scene:',
    'At the furthest extreme, finite main verbs disappear altogether, leaving verbless fragments in which the scene is sustained by noun phrases carrying adjectival *and participial* modification:')
lit('I-C5.6', ', and preceding *absolutely* with *often* compounds the muddle.',
    '. *Often* is innocent: it is a frequency adjunct scoping over occasions—on many occasions the coast is absolutely vegetationless—and coasts can be vegetationless at some seasons and places and not at others. The muddle is *absolutely*’s alone.')
lit('I-C5.7-gloss', 'Lawrence’s *thick dark* makes darkness feel palpable, like coal dust or fog settling in a mining town, while Golding’s colloquial *terrible black* strips away the polite, worn-down salon ring of *terribly* (the very word Marianne Moore mocked) to restore a raw sense of terror.',
    'Lawrence’s *thick dark*, on the more natural parse, is no functional shift at all: *dark* is the noun (darkness), and *thick* an ordinary attributive adjective—which is why the phrase makes darkness feel palpable, like coal dust or fog settling in a mining town. Golding’s *terrible black* is the section’s genuine exhibit, if *black* is read as an adjective: *terrible* then occupies the degree slot where formal prose expects *terribly*, and strips away the polite, worn-down salon ring of the *-ly* form (the very word Marianne Moore mocked) to restore a raw sense of terror. If *black* is read as a noun, Golding’s phrase too is ordinary modification; neither exhibit is “unmistakable,” and the section’s claim should be read with that caution.')
lit('I-C5.7-thesis', 'places unmistakable adjectives in adverbial degree slots', 'places adjectives in adverbial degree slots')
lit('I-C5.8', 'Whereas a predicative adjective *asserts* a quality as the main point of the clause (*The relationship is disgraceful*), an attributive adjective *presupposes* that quality, tucking it inside a noun phrase so the verb can carry the action onward.',
    'Whereas a predicative adjective typically *asserts* a quality as the main point of the clause (*The relationship is disgraceful*), an attributive adjective typically *presupposes* that quality, tucking it inside a noun phrase so the verb can carry the action onward. This is a serviceable stylistic heuristic, not a law of English grammar: an attributive adjective in a restrictive noun phrase can carry the clause’s main assertion (*I want a **red** one*—the news is attributive), and a predicative adjective can be discourse-given. Neither CGEL (Ch. 6 §2) nor Quirk (§7.2ff.) states an assert/presuppose split by position.')
lit('I-C5.9', 'Yet single-word adverbs are the most mobile of all parts of speech, capable of shifting to the opening or the interior of a sentence to alter its rhythm, suspense, and emphasis.',
    'Yet single-word adverbs are the most mobile elements in the clause, capable of shifting to the opening or the interior of a sentence to alter its rhythm, suspense, and emphasis. (Quirk §8.14 ranks *adverbial realisations* in just this way—single-word adverb phrases most mobile, finite clauses least; no grammar on the reference shelf ranks word classes themselves for mobility, and the claim is made here only in Quirk’s narrower sense.)')
lit('I-C9.13', 'Between determiner and head noun may come a predeterminer (*all, both, half*) and modifying adjectives or nouns.',
    'A predeterminer (*all, both, half*) may also stand in the noun phrase—but before the determiner, not between determiner and head: the sequence is predeterminer–determiner–head, as in *all the …*, *both the …*, *half the …*. Between determiner and head noun may come modifying adjectives or nouns.')
rex('I-C9.36', r'\| \*\*Subject-postponing constructions\*\*[^\n]*',
    '| **Existential and presentational *there*** | A dummy word (*there*) fills the subject slot so the real subject can come later. | Not strictly an inversion—and not one in CGEL’s filing (Ch. 16 §6) | *There lived a hobbit.* |\n| **The *it*-cleft** | A specifying *be* construction: the focused noun phrase stays in complement position, and the relative clause follows it. | Not an inversion, and not a postponement of its focused element (CGEL Ch. 16 §9) | *It is the High Table … that we must think of.* |')
lit('I-C9.55', '(*We must think of the High Table of Christ Church here* says the same; the cleft says *this and not something else*.)',
    '(*We must think of the High Table of Christ Church here* does **not** say the same: the cleft carries a presupposition—that we must think of something—and an exhaustiveness implicature that the plain sentence lacks, as the difference shows under negation (CGEL Ch. 16 §9.1). What the cleft adds is *this and not something else*.)')
rex('I-C9.73', r'A long adverbial before an existential \*there\* prolongs the wait for a subject that then emerges, in Kermode.s sentence, like the design it names:',
    'A long adverbial before a presentational *there* prolongs the wait for a subject that then emerges, in Kermode’s sentence, like the design it names. The verb is *begins* (in *begins to emerge*), not *be*: the construction is presentational *there* (CGEL Ch. 16 §6.3; compare *there remain / there came*), not the existential construction:')
lit('I-C9.78', 'And in two novels the adverbials, followed at once by the verb, hold the subject back for final disclosure:',
    'And in two novels the adverbials hold the subject back for final disclosure—though not in quite the same way. Fitzgerald’s sentence fits the simpler description exactly: the adverbials are followed at once by the verb (*stands*), and the subject is held back behind it. Michener’s does not: between the adverbials and *lay* stands the participial supplement *imprisoned by this watertight cap of rock*—a depictive participial clause—so the verb is not “at once” after the adverbials, and the supplement does part of the holding-back itself:')
lit('I-C9.U-C9.23', 'The logic of the fronted adverbial is sound: a reader can hold a time or place in mind indefinitely while waiting to learn who acted. The same cannot be said of a fronted verbal, which describes an action before the reader knows whose it is.',
    'The logic of the fronted adverbial is sound: a reader can hold a time or place in mind over a long fronted stretch, and with less strain than a fronted verbal imposes, which describes an action before the reader knows whose it is. How long is “indefinitely” no source on the reference shelf tests, and very long fronted adverbial clauses—the Albee exhibit below runs thirty-three words before its main clause—do strain the holding.')
lit('I-C9.U-C9.28', '*Present participles.* The commonest verbal opener and the one most likely to dangle:',
    '*Present participles.* A frequent verbal opener, and in this book’s exhibits the one most likely to dangle; no opener census by verbal type exists on the reference shelf to rank them:')
lit('I-C9.U-C9.44', 'because it is the most frequent full inversion in printed English',
    'because it is a very common full inversion in printed English; LGSWE (§11.2.3.6) treats reporting-clause inversion as a construction of its own and gives no comparative frequency against locative inversion, and CGEL does not file it under subject–dependent inversion at all,')
lit('I-C9.U-C9.69', "Emphasis is the commonest motive for inversion, and the commonest emphatic pattern is adverbial → verb → subject, which delivers the subject as the sentence's news:",
    'Emphasis is a leading motive for inversion—LGSWE (§11.2.3) lists cohesion and contextual fit first for subject–verb inversion, and intensification for subject–operator inversion—and a common emphatic pattern is adverbial → verb → subject, which delivers the subject as the sentence’s news. No ranking of motives exists in CGEL or LGSWE:')
lit('I-C10.93', 'The balance can be sustained over successive additions:', 'The balance can be sustained inside a single addition:')
lit('I-C10.U-C10.3', 'While reading, we hold incomplete patterns in mind and wait for their completion.',
    'While reading, we hold incomplete patterns in mind and wait for their completion. The picture should be read with a qualification: Leech and Short (§7.5.3) support the memory-holding of anticipatory constituents specifically; no shelf authority supports punctuation-pause as a general reading fact, and the claim stands here as the book’s own, awaiting a psycholinguistic source.')
lit('I-C10.U-C10.27', 'The most common is to bind the branch to the subject by *recapitulating* it:',
    'A common device is to bind the branch to the subject by *recapitulating* it—no count, corpus or citation on the reference shelf ranks recapitulation against the pivot and punctuation devices that follow:')
lit('I-C11.12', '- **adjectives used without a noun**, placed next to (usually after) the noun phrase they modify, and set off by punctuation.',
    '- **adjective phrases used without a copula**, detached from the noun phrase they describe, and set off by punctuation—*Fifty-four, tall and handsome but a trifle loose in the jowls…* is a detached adjective phrase functioning as a supplement, with its own complements, not an adjective “used without a noun” (that phrase describes substantivised adjectives: *the poor, the French*).')
rex('I-C11.18', r'Asking .Could I say \*X is Y\*\?. is a quick way to see what an appositive asserts about its principal\.',
    '\\g<0> The heuristic has a stated limit: it works only for noun-phrase and adjective-phrase principals. It fails for this chapter’s own prepositional and adverbial exhibits—*\\*The curriculum is by teachers, for students*—and should not be carried beyond the principals it fits.')
lit('I-C11.24', 'In each case, the repetition intensifies: *known* becomes *fully known*, and *its secret* becomes *the secret*.',
    'The two repetitions do different work. *Known* becomes *fully known*: intensification by addition. *Its secret* becomes *the secret*: not an intensification of the same item but a determiner change—possessive to definite article—that *generalises* the secret, which is the chapter’s own next point: that everyone believes it has one.')
lit('I-C11.40', 'Here, three names of people come in a row before the verb. The reader must sort out which name belongs to whom.',
    'Here, three person-expressions come in a row before the verb—*Son of an eminent Puritan preacher* (a description), *the Reverend William Crashaw* and *Richard Crashaw* (the two names). The reader must sort out which belongs to whom.')
rex('I-C11.63-functions', r'\| Functions\s*\|[^\n]*',
    '| Functions                   | Reiteration · renaming/defining · exemplifying · clarifying · adding detail · emphasizing a key word · widening · narrowing · delaying key words                                         |')
lit('I-C11.63-forms', 'infinitives, and (arguably) clauses', 'infinitives (arguably), and clauses (arguably)')
rex('I-C11.64', r'The final sentences of Kunhardt.s passage and White.s pigeons point further still, toward free modifiers that hang from the whole clause rather than from a single word\. Those structures are the next stage in the study of how professional writers add layers of detail to a sentence\.',
    'The final sentences of Kunhardt’s passage and White’s pigeons point further still, toward free modifiers—structures that are the *previous* stage in this book’s study: Chapter 10’s free modifiers, which hang from the whole clause rather than from a single word, and to which the appositive is the natural sequel.')
lit('I-C11.65', '² Quoted by Francis Christensen.',
    '² Quoted by Francis Christensen—the Frye passage’s ultimate source is given only at second hand, in print and in this edition alike, and a reader cannot verify the quotation from this chapter’s apparatus.')
lit('I-C11.U-C11.10', 'Grammarians have drawn the boundaries of apposition at three widths.',
    'This chapter draws the boundaries of apposition at three widths.')
lit('I-C11.U-C11.11', 'Used this way, it takes in even nominative absolutes.',
    'Used this way, it would take in even nominative absolutes—a width no modern grammar on the reference shelf adopts: CGEL treats absolutes as verbless or non-finite clause supplements (Ch. 15 §5.2), never as apposition. The width survives here only as the etymology report (*apposition* = “placing beside”).')
lit('I-C11.U-C11.20', 'In one very useful form, rarely mentioned in textbooks, the appositive simply **repeats** its principal.',
    'In one very useful form, the appositive simply **repeats** its principal.')
lit('I-C11.U-C11.25', 'More often, the appositive is a **synonym** for its principal, or a fuller expression of it. Frequently, the appositive is the more important of the two.',
    'The appositive in this section *supplies the content the principal leaves empty*; synonymy is the limiting case, not the norm. Frequently, the appositive is the more important of the two.')
lit('I-C11.U-C11.39', 'It is much less frequent in professional writing and harder to use well.',
    'It is harder to use well; in this book’s exhibits it is less at home in professional writing, and the claim that it is much less frequent there stands as pedagogy, not as a frequency finding—no count of professional writing is offered, here or in print.')
lit('I-C11.U-C11.58', 'The dash then delivers *four shotgun blasts*, the first violent words in the book.',
    'The dash then delivers *four shotgun blasts*, the first violent words of the excerpt.')
lit('I-C12.19', 'any interrogative formulation demands more of a reader than a declarative.',
    'any interrogative formulation demands more of a reader than a declarative—print’s doctrine, retained here as the 1971 book states it; the comparative processing claim at its center (that an interrogative *by definition* demands more of a reader than a declarative) is asserted, not evidenced, in print and here, and nothing in CGEL or Quirk supports it as a general law: a rhetorical or embedded interrogative makes no such demand, as this chapter’s own exhibits show.')
lit('I-C12.24', 'which itself includes the answer in the form of a negative question of the “Isn’t it so that . . .?” variety.',
    'which in its commonest form includes the answer in the form of a negative question of the “Isn’t it so that . . .?” variety—though a leading question need not be negative at all, as this chapter’s own positive declarative-plus-tag example shows, and as Salinger’s *Is he never wrong?* below shows, its negativity may live in an adverb (*never*) rather than in a negated auxiliary.')
lit('I-C12.38', 'First are the standard command forms, much more common in speech than in writing, and usually translated into the latter with an exclamation point. This group includes such brief sentences as “Beware of the dog!” “Keep off the grass!” “R.S.V.P.” “Carpe diem!” and “Drop dead!”',
    'Standard commands are, in the 1971 book’s presentation, “much more common in speech than in writing, and usually translated into the latter with an exclamation point”—a frequency claim no count on the reference shelf supports. Of the group’s traditional examples—“Beware of the dog!” “Keep off the grass!” “R.S.V.P.” “Carpe diem!” and “Drop dead!”—the first, second and last are English imperative clauses; *R.S.V.P.* (a French abbreviation, *répondez s’il vous plaît*, conventionally unpunctuated by any exclamation point) and *Carpe diem!* (Latin) are not, and neither can support a claim about English imperative frequency or punctuation. Print’s list (p. 181) is identical—the fault is inherited, and is flagged here rather than silently repaired.')
lit('I-C13-Jespersen', 'In phrases such as *became known* or *became attached*, *become* is normally a linking verb followed by an adjective, not an auxiliary forming an ordinary passive.',
    'In phrases such as *became known* or *became attached*, *become* is normally a linking verb followed by an adjective, not an auxiliary forming an ordinary passive. Jespersen’s “second participle,” finally, is his period term for what this book calls the **past participle**—the name the chapter itself uses for the same form two pages on.')
lit('I-C14.31', 'This principle will return when we reach antithesis and climax.',
    'This principle will return when we reach antithesis. (Climax is named here as the epigraph names it, and is invoked once below as an effect, and once as a heading for pattern-breaking; it is never delivered as a figure in its own right—no definition, no table entry, and no ascending-arrangement exhibit—and the promise is corrected here so that the reader is not sent looking for a treatment the chapter does not contain.)')
lit('I-C14.42a', '### The genuine rarity: zeugma', '### Zeugma')
lit('I-C14.42b', 'A truly unusual economy occurs when one word governs two items *in different senses*:',
    'A pointed economy occurs when one word governs two items *in different senses*:')

if failures:
    print('ABORT — no file written. Failures:')
    for f in failures: print(' -', f)
    sys.exit(1)

# ---------------- Line-level operations ----------------
lines = text.split('\n')
lfail = []

def find_line(label, substr):
    idx = [i for i, l in enumerate(lines) if substr in l]
    if len(idx) != 1:
        lfail.append(f'{label}: anchor lines {len(idx)} (expected 1)')
        return None
    return idx[0]

def insert_after(label, substr, block):
    i = find_line(label, substr)
    if i is None: return
    lines[i+1:i+1] = ['', block]

def insert_before(label, substr, block_lines):
    i = find_line(label, substr)
    if i is None: return
    lines[i:i] = block_lines

def replace_line(label, substr, newline):
    i = find_line(label, substr)
    if i is None: return
    lines[i] = newline

# B6 main note replacement
replace_line('B6-main', 'A note on the width of this chapter',
    '> **A note on the boundary this chapter actually observes.** The broad use above is this book’s stated position, here as in the companion exercises volume. The exhibits that follow are filed by the two-group test stated above—group 1, appositives that pass the substitution test, and group 2, appositive adjectives and related adjectivals—but the chapter’s practice is wider than that boundary, and the reader is entitled to have the width owned. Of the seventy-three exhibit units in this chapter, forty-five fall cleanly inside the two groups; the rest stand at the boundary or beyond it: mixed units, borderline cases, and a small number—sentence appositives, supplements anchored to a whole clause, clauses after a colon—that the two-group test excludes and the chapter exhibits anyway. That is not carelessness. Apposition in real prose is a family-resemblance category: its members share overlapping likenesses—juxtaposition, renaming, omissibility, detachment—without every member showing every mark. The chapter therefore keeps the two-group test as its working instrument, and exhibits the wider family around it, flagging the exhibits that the test itself would turn away. The strictest modern treatment (Huddleston and Pullum) narrows *apposition* further, to noun-phrase pairs whose substitution preserves not only grammaticality but the sentence’s whole truth; that strict core sits inside this chapter’s first group. A reader who meets the narrower term elsewhere should know the difference is one of width, deliberately chosen, not of error.')
insert_after('B6-comp3', 'A note on the boundary this chapter actually observes',
    'The chapter’s largest exhibit class beyond the boundary is the ascriptive noun-phrase supplement—the detached noun phrase that characterises its anchor rather than renaming it. That is the place where CGEL draws its line: what this chapter exhibits as the outer edge of apposition, CGEL files as supplementation, not apposition. The exhibits are kept; the line is now marked.')
insert_after('B6-comp1-Steinbeck', '*The Winter of Our Discontent*, p. 163',
    'Flag: the appositive here renames the *people*, not its stated principal *community*; the exhibit is retained because the referent shift is itself the stylistic event, but by the chapter’s own test it stands outside the boundary.')
insert_after('B3-Alsop', '*The Reporter’s Trade*, p. 8.',
    'Alsop’s bracket omits the predicate the completion requires: *rare*. Supplied in full, the clause must carry the adjective with it; without it, the bracket completes the form and loses the sense.')
insert_after('B3-Barzun', '*God’s Country and Mine*, p. 3.',
    '*Come daylight* is not an elliptical subordinate clause at all. It is the formulaic subjunctive—the construction of *Come what may*—in which the verb stands first and its subject follows it, with no subordinator present or omitted. The bracket therefore does not complete the clause: it rewrites it, changing *come* to *has come* and supplying a subordinator that was never ellipted. Nothing is missing from Barzun’s sentence.')
insert_after('B3-Spooner', '*The Pheasant-lined Vest of Charlie Freedman*, p. 23.',
    'Spooner’s bracket completes nothing: the clause is already complete, an inverted clause standing whole. It belongs in this group only as print’s limiting case—a sentence that looks elliptical until it is read.')
insert_after('B11-sub1', 'scientific prose does not have to avoid it.',
    'The distribution can be put in numbers. Biber and his colleagues (*Longman Grammar of Spoken and Written English*, §6.4.1) count finite passives at about 18,500 per million words in academic prose and about 12,000 per million in news; passives account for about 25% of all finite verbs in academic prose, about 15% in news, and only about 2% in conversation. The passive is therefore not a uniformly available resource that writers use or abuse at a constant rate: it is a resource of expository prose, dense where information is packaged for readers who were not present, and rare where people are talking. Every register claim in this chapter should be read against those figures.')
insert_after('B11-sub4', 'passive constructions extend beyond *be + past participle*',
    'One member of the passive family this chapter has so far used without naming is the **catenative passive** (the raising passive): *He is said to have left*, *She is expected to win*, where the subject is raised out of the subordinate clause into the passive matrix and corresponds to no object of the matrix verb—*say* and *expect* take the whole proposition, not the person. It belongs to the family set out in Chapter 13’s terms in STYLE_GUIDE §1.5, alongside the bare, concealed, prepositional and adjectival passives.')
insert_after('B16-limb2', 'Second, full inversion resists a pronoun subject.',
    'Two qualifications complete the theory. First, end-focus is not a free choice of the emphatic word: in CGEL’s statement (Ch. 16 §5.2), subject–verb inversion of the locative kind is licensed only when three conditions hold together—the preposed element is familiar or inferable, the subject expresses new information against an open proposition the discourse has already set up, and the verb itself is not new. Second, end-focus and end-weight explain the *effect* of inversion; they do not state its *trigger*. What triggers subject–auxiliary inversion is grammatical, not rhetorical: a fronted negative with clause-wide scope, a fronted degree *so*, a conditional with *if* suppressed (see the conditional-inversion paragraph in this chapter), or a question form. A theory of inversion needs both halves—the licence and the trigger—and this chapter’s exhibits should be read with both in hand.')
insert_after('B17-Spark', '*The Prime of Miss Jean Brodie*, p. 36',
    'The Spark insertion is not dispensable, and the chapter’s definition must make room for the fact: delete the bracketed *fact*-phrase and the residue—*The lack of team spirit alone were enough…*—is ungrammatical, because the plural verb *were* requires the inserted phrase as a second, appositive subject. The insertion is load-bearing: an appositive subject expansion, exhibited here as the limiting case of mid-branching, in which the “insertion” carries part of the base clause’s own grammar.')
insert_after('B17-Lawrence', '*Sons and Lovers*, p. 252',
    '(NP—postposed subject, not an addition) *that thickening and quickening of his blood, that peculiar concentration in the breast*: in *Often, as he talked to Clara Dawes, came that thickening…*, the coordinated noun phrases are the postposed grammatical subject of the inverted verb *came*; the sentence has no complete base before them for them to be added to.')
insert_after('B19-limb4', '### A first example, and the first rule',
    'The mechanism at work in most of these exhibits has a name in the stylistic literature: **foregrounding**—the making-prominent of a stretch of language, either by deviation from a norm the reader has internalised or by parallelism that sets up a pattern and then satisfies or breaks it (Leech and Short, *Style in Fiction*, §1.4; §7.7, on iconicity). A foregrounded sentence is one the reader cannot process on autopilot; syntactic symbolism is foregrounding put to mimetic use.')
insert_after('B19-limbs23', 'as a convenient and familiar name, but our subtitle is the more exact one',
    'Peirce’s third term completes the triad. An **index** is a sign tied to its object neither by convention (the *symbol*) nor by resemblance (the *icon*) but by a real connection—by causation or by pointing: smoke is an index of fire, a weathercock of the wind’s direction, and a pointing finger, or a demonstrative *this*, of the thing it indicates. Syntax has its indices too: the deictic words and the tense system point from the sentence to the situation of utterance, and much of what this chapter calls symbolism works, on inspection, by indexical pointing as much as by iconic resemblance.')
insert_after('B19-limb3', 'Peirce’s third term completes the triad.',
    'Where the resemblance is not of outline but of structure—where the relations among the sentence’s parts answer, one for one, to the relations among the things presented—the precise term is **isomorphism**: a sameness of form between two structures whose materials differ. Several of this chapter’s strongest exhibits are isomorphisms in that strict sense, and the word is used in that sense from here on.')
insert_after('I-C10.59a', '*A New Life*, p. 289',
    'Malamud’s insertion does not sit where Austen’s does. The grammatical subject of his sentence is expletive *it* (*Of course it was a hell of a nerve for an instructor… to ask them…*), and the cluster—*an Easterner not long in the West, until recently a stranger to most of his colleagues*—renames *an instructor* inside the *for*-phrase of an extraposed infinitive. The pair therefore shows the same *device* (a noun cluster and an adjective cluster doing renaming work) in a different *position*, and the difference is worth the reader’s notice.')
insert_after('I-C11.42', '*Consumer Reports*, October 1968, p. 535',
    'The caveat stated below for the Wilson sentence applies to these three exhibits first: some grammarians analyse this structure as left dislocation—a topic moved to the front and picked up by a pronoun—rather than as apposition (CGEL Ch. 16 §8.1). The analysis applies to all four sentences or to none.')
insert_after('I-C11.49', '*Four Metaphysical Poets*, p. 11',
    'Filed precisely, this is CGEL’s content-specifying prepositional supplement (Ch. 15 §5.2 (h))—the *of*-phrase specifies the *content* of the pattern of thought—rather than a straightforward appositive: substitution gives only the marginal *?Donne’s mind is of a mind moving…*, and the entailment direction fails. It stands in the chapter’s PP class as its borderline member, and is flagged as such.')
insert_after('I-C11.62', 'Everything that makes the passage memorable lives in its appositives.',
    'Two of the passage’s seven appositive-like elements fall outside both groups, and the summary above should be read with them in view. *A rare occurrence in itself* is a sentence appositive—an NP supplement whose anchor is the whole preceding clause (CGEL Ch. 15 §5.2, the [23i] type); it cannot substitute for any principal in its sentence. And the closing catalogue of *of*-phrases is in apposition not to *vast ranges of mountains* but to *mountains* inside that phrase: substitution of any one *of*-phrase for the whole principal fails (*\\*His country was of dawn making a jagged black line…*). The four functions listed are all genuinely present; the passage is the chapter’s showcase, and also the place where its system fits worst—which is why it repays the closest reading.')

# B20 limb 2 — object table rows inserted before the Fused relative row
i = find_line('B20-limb2', 'under whatever it was')
if i is not None:
    if 'Fused relative' not in lines[i]:
        lfail.append('B20-limb2: anchor line is not the Fused relative row')
    else:
        lines[i:i] = ['| Adjective phrase             | *for dead*, *in short*                       |',
                      '| Clause (genuine complement)  | *on whether we should call in the police*, *after you promised to help* |']

# B9 Part 1 — Type 2 exhibits inserted before the Orwell flanking exhibit
insert_before('B9-part1', 'Look at these ... extracts, two English, two American:', [
    '> . . . *Consider*',
    '> But we are old, and . . . .',
    '> —William Empson, *Seven Types of Ambiguity*, p. 95',
    '',
    'Or, in imperatives following the quoted material:',
    '',
    '> . . . give to me o',
    '> my cruel one.',
    '> Compare this poem with almost any of the published poems in which he speaks of his beloved.',
    '> —M. L. Rosenthal, ed., “The Poetry of Yeats,” *Selected Poems and Two Plays of William Butler Yeats*, p. xxviii',
    '',
    '> . . . over her a snow-shower of roses.',
    '> Now compare this with the annual twentieth-century Miss America pageant in Atlantic City, New Jersey.',
    '> —Harvey Cox, *The Secular City*, p. 193',
    '',
])

# B7 — delete the Steiner/Krieger disavowal block; insert it, recast, at Type 3
start = find_line('B7-delete-start', 'Some imperatives operate like conditions or instructions for following an argument.')
end = find_line('B7-delete-end', 'They show how a familiar imperative form can guide an inference.')
if start is not None and end is not None:
    if end < start:
        lfail.append('B7: delete block end precedes start')
    else:
        del lines[start:end+2]  # block plus the blank line that followed it
insert_after('B7-insert', 'The formula or recipe imperative.** The third is a less common type of imperative',
    'Print’s first exhibit for the type is George Steiner’s:\n\n> Call for justice or explanation, and the sea will thunder back its mute clamour.\n>\n> —George Steiner, *The Death of Tragedy*, p. 6\n\nThe pattern *Do X, and Y follows* can be understood roughly as *If X happens, Y will follow*. Steiner’s sentence is not a literal recipe; its metaphor borrows the recipe imperative’s air of certainty and presents the sea’s response as inevitable. In a related argumentative use, Murray Krieger writes:\n\n> Add to these the parade of further commentators and of characters in positions analogous to Jim’s, all made available to us by Marlow, and we have a brilliant series of variations upon a theme.\n>\n> —Murray Krieger, “Afterword,” *Lord Jim*, p. 314\n\nThe reader is asked to perform a mental operation—add one set of evidence to another—and the result is stated in the following clause: the formula imperative turned to argument. Wright’s exhibit, which follows, is the type in its literal form:')

if lfail:
    print('ABORT — no file written. Line-op failures:')
    for f in lfail: print(' -', f)
    sys.exit(1)

out = '\n'.join(lines)
open(PATH, 'w', encoding='utf-8').write(out)
import hashlib
print('Stage 3 applied. New size:', len(out.encode('utf-8')), 'SHA-256:', hashlib.sha256(out.encode('utf-8')).hexdigest())
