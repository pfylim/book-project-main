# Stage 4 — Bibliography-Index Continuation Audit

**Status: AUDIT ONLY. No book file has been edited.** Script: `research/audit_continuations.py` (rerunnable; reads the working copy only). Region audited: from the heading at working-copy **l. 8050** to the heading at **l. 9099**.

**Heading note:** the brief names the region's start as `# Bibliography-Index`; the working copy's actual heading is `# Bibliography-Index of Authors and Editions Quoted` (l. 8050), and it ends at `# Index of Terms` (l. 9099). The audit used the actual headings.

**Line-number note:** all line numbers here are canonical (grep/awk) numbers for the file as audited. The deep reports and the ruling supplement cite this region in a numbering ~35 lines higher in the back matter (e.g. the Thurber case at their ll. 8964–8967 = ll. 8929–8932 here), because those reports' counts came from a text split that treated some in-text characters as line boundaries. Content, not number, identifies each line below; every repair gives the exact old string.

**Concurrency note:** the working copy was being edited by a concurrent Stage 1 application while this audit ran (a new `working/apply_stage1.py` appeared and the file's mtime/size changed). The census below is from the audit's final run; if Stage 1 touches the back matter, re-run the script before applying repairs.

## Census

- **Total entry lines: 572**
- **Lead lines: 405**
- **Continuation lines (begin with an em-dash run `———` / `——` / `—`): 167**
- Non-entry lines excluded: the region heading (l. 8050) and the headnote paragraph (l. 8052).
- **Frame check:** the ruling supplement (item C2) gives the frame as 404 lead + 167 continuation = 571. This audit finds **405 + 167 = 572**: the continuation count agrees exactly; the lead count is one higher than the supplement's frame. The extra lead was not identified with any defect — the likeliest explanation is that the supplement's frame was counted before one Phase 3 addition (several added leads, e.g. the Austen stub at l. 8089 and the title-only lead 'A Graduate School Announcement (200)' at l. 8397, carry no locators). Recorded as a one-line frame discrepancy for the register.
- Continuations with **no preceding lead at all** (class c, strict sense): **0**. Every continuation attaches to *some* lead; the failures below are attachments to the *wrong* lead.

## Orphans found — 15 continuation lines in 7 blocks

All seven blocks are the same failure (classes **(a)** and **(b)** together): in Phase 3's prune re-adjudication, the author's lead entry was pruned as stale (the pruned *work* is indeed absent from the revised text), but the author's other works — still quoted — were left as continuations, which now file under the preceding, unrelated lead. The Thurber case specified in the brief is block 5. In every block the orphaned works are **live** (quoted in the revised text, verified against body attributions), so the repair in every case is to **re-head the block's first continuation as a full lead** (the bibliographic text is unchanged; only the dash run is replaced by the author's name), leaving any later continuations in the block as continuations under the restored lead. The pruned stale leads themselves are **not** restored.

### 1. GOLDMAN under Golding — 1 line

Pruned lead: `Goldman, William, "Judy Floats," *Esquire*, January 1969 (238)` — prune list §B item 13 in `research/biblio-index-revision.md`. The orphan is Goldman's novel, quoted in the text (attribution: 'William Goldman, *Soldier in the Rain*, p. 308').

- **l. 8389** — OLD: `——, *Soldier in the Rain*. New York: Atheneum Publishers, 1960 (22, 83)`
  NEW: `Goldman, William, *Soldier in the Rain*. New York: Atheneum Publishers, 1960 (22, 83)`

### 2. HEMINGWAY under Heller — 2 lines

Pruned lead: `Hemingway, Ernest, *By-Line: Ernest Hemingway*, ed. William White. New York: Charles Scribner's Sons, 1967 (227)` — prune §B item 16. Both orphans are live: the *Men at War* introduction is quoted with the attribution '—Ernest Hemingway, ed., "Introduction," *Men at War*' and *The Sun Also Rises* is quoted repeatedly under Hemingway's name.

- **l. 8442** — OLD: `——, "Introduction," *Men at War: The Best War Stories of All Time*. New York: Crown Publishers, Inc., 1942 (37, 232)`
  NEW: `Hemingway, Ernest, "Introduction," *Men at War: The Best War Stories of All Time*. New York: Crown Publishers, Inc., 1942 (37, 232)`
- **l. 8443** — `——, *The Sun Also Rises*. New York: Charles Scribner's Sons, 1954 (1926) (29, 72, 100, 159)` — unchanged; attaches correctly once the block's first line is re-headed.

### 3. HERSEY under Heller — 3 lines

Pruned lead: `Hersey, John, *The Algiers Motel Incident*. New York: Alfred A. Knopf, Inc., 1968 (191)` — prune §B item 17. All three orphans are quoted under John Hersey's name in the text. (They follow the Hemingway block, so as filed they read as works of Heller, Joseph.)

- **l. 8445** — OLD: `——, *Here to Stay*. New York: Alfred A. Knopf, Inc. 1963 (65, 72, 94)`
  NEW: `Hersey, John, *Here to Stay*. New York: Alfred A. Knopf, Inc. 1963 (65, 72, 94)`
- **l. 8446** — `——, *A Single Pebble*. New York: Alfred A. Knopf, Inc., 1956 (91, 136, 237)` — unchanged; attaches correctly once the block's first line is re-headed.
- **l. 8447** — `——, *White Lotus*. New York: Bantam Books, Inc., 1969 (172)` — unchanged; attaches correctly once the block's first line is re-headed.

### 4. HUXLEY under Hughes-Stanton — 4 lines

Pruned lead: `Huxley, Aldous, *After Many a Summer Dies the Swan*. New York: Harper & Row, Publishers, Inc., 1965 (1939) (23)` — prune §B item 20. All four orphans are quoted under Aldous Huxley's name (e.g. *Two or Three Graces* at the Ch. 2 kernel discussion; *The Olive Tree* in Ch. 15).

- **l. 8482** — OLD: `——, *Brave New World*. New York: Harper & Brothers, Publishers, 1946 (1932) (92)`
  NEW: `Huxley, Aldous, *Brave New World*. New York: Harper & Brothers, Publishers, 1946 (1932) (92)`
- **l. 8483** — `——, *Literature and Science*. New York: Harper & Row, Publishers, Inc., 1963 (91, 132)` — unchanged; attaches correctly once the block's first line is re-headed.
- **l. 8484** — `——, *The Olive Tree and Other Essays*. New York: Harper & Brothers, Publishers, 1937 (231)` — unchanged; attaches correctly once the block's first line is re-headed.
- **l. 8485** — `——, *Two or Three Graces and Other Stories*. New York: George H. Doran Co., 1926 (26)` — unchanged; attaches correctly once the block's first line is re-headed.

### 5. THURBER under Thomson — 2 lines (the brief's known case)

Pruned lead: `Thurber, James, *Let Your Mind Alone*. New York: Grosset & Dunlap, Inc., 1960 (1935) (28)` — prune item 42 in `research/biblio-index-revision.md`; cross-checked against `research/deep-part-backmatter.md` headline 1 / sample S24 and the printed index (`original-final-pages.txt`), which files both continuations under 'Thurber, James'. Both works are quoted in the revised text by Thurber ('Newspaperman' and *The Wonderful O* attributions). Current (wrong) lead: `Thomson, David, *England in the Nineteenth Century*. Baltimore, Md.: Penguin Books, 1963 (1950) (218)` at l. 8929. **Specified repair (re-head, as blocks 1–4, 6–7):** replace l. 8931's dash run with the Thurber name (new string below); l. 8932 then attaches correctly. *Alternative* (supplement item A16's other option): restore the pruned lead line `Thurber, James, *Let Your Mind Alone*. New York: Grosset & Dunlap, Inc., 1960 (1935) (28)` before l. 8931 — not recommended, because *Let Your Mind Alone* is not quoted in the revised text and its locator (28) is stale; a restored lead would re-import a stale entry solely to carry two live continuations.

- **l. 8931** — OLD: `——, "Newspaperman," *The New Yorker*, January 5, 1952 (164)`
  NEW: `Thurber, James, "Newspaperman," *The New Yorker*, January 5, 1952 (164)`
- **l. 8932** — `——, *The Wonderful O*. New York: Simon & Schuster, 1957 (148, 237)` — unchanged; attaches correctly once the block's first line is re-headed.

### 6. WILDER under Wiener — 1 line

Pruned lead: `Wilder, Thornton, *The Cabala*. New York: Washington Square Press, Inc., 1961 (20)` — prune §B item 49. The orphan is quoted under Thornton Wilder's name in the text ('—Thornton Wilder, *The Eighth Day*, p. 435').

- **l. 9041** — OLD: `——, *The Eighth Day*. New York: Harper & Row, Publishers, Inc., 1967 (203, 232)`
  NEW: `Wilder, Thornton, *The Eighth Day*. New York: Harper & Row, Publishers, Inc., 1967 (203, 232)`

### 7. WIMSATT under Wilson, Wilbor O. — 2 lines

Pruned lead: `Wimsatt, W. K., Jr., *Philosophic Words*. New Haven, Conn.: Yale University Press, 1948 (64)` — prune §B item 51. Both orphans are live: *The Prose Style of Samuel Johnson* is cited in the Ch. 1 notes (Wimsatt's 'Introduction: Style as Meaning'), and *The Verbal Icon* is discussed by name in Ch. 16 §1. As filed they read as works of Wilbor O. Wilson, a poultry-production author.

- **l. 9067** — OLD: `——, *The Prose Style of Samuel Johnson*. New Haven, Conn.: Yale University Press, 1941 (5)`
  NEW: `Wimsatt, W. K., Jr., *The Prose Style of Samuel Johnson*. New Haven, Conn.: Yale University Press, 1941 (5)`
- **l. 9068** — `——, *The Verbal Icon: Studies in the Meaning of Poetry*. Lexington, Ky.: University of Kentucky Press, 1954 (235)` — unchanged; attaches correctly once the block's first line is re-headed.

**Total specified repairs: 7 line replacements** (one per block), converting 7 dash continuations into leads; the other 8 orphan lines are unchanged and re-attach. After repair: leads 412, continuations 160, total entry lines unchanged at 572.

## Checks that came back clean

- **Class (b), surname-level sweep:** the script flagged every continuation whose lead's surname also appears anywhere in the 135-item prune list (14 lines: Merton, O'Connor, Tillich, Waugh, Wilson ×several). Each was inspected: in every case the *lead itself* was not pruned (a different work by the same surname was), and the continuations attach to their correct authors. No further orphans there.
- **Class (a), attribution sweep:** every continuation whose extracted title could be found in the book body with a nearby attribution line was compared with its lead (16 candidates). Apart from the 7 blocks above, the candidates are false positives where the attribution line omits the author's name because the work is the lead author's own (e.g. Graves's 'Introduction' to *Selected Poems of Robert Frost*, l. 8404; Maugham's *The Summing Up*; O'Connor's *The Violent Bear It Away*; Tillich's *On the Boundary*; Warren's *Wilderness*) — all correctly attached.
- **Class (c):** no continuation lacks a lead; several orphan blocks are additionally separated from their (wrong) lead by a blank line (Goldman l. 8389; Hersey ll. 8445–8447; Wimsatt ll. 9067–9068), which is part of how the misattachment survived proofreading — the re-head repair removes the ambiguity in each case.
- The Phase 3 Lewisohn orphan (the class's first instance) is **not** present: the Lewisohn continuations attach to a live Lewisohn lead in the current file.

## Full listing — every entry line, with each continuation's current lead

Lead lines are shown in bold with their line number; continuations are indented under the lead they currently attach to. Orphan blocks are marked ⚠.


**l. 8054 — Abrams, M. H., *A Glossary of Critical Terms*. New York: Holt, Rinehart and Winston, Inc., 1957 (181)**

**l. 8055 — Adler, Irving, *A New Look at Arithmetic*. New York: Stein & Day, 1964 (230-231)**

**l. 8056 — Agee, James, *A Death in the Family*. New York: Avon Library, 1966 (1957) (24, 85, 93, 110, 168, 240, 250)**

**l. 8057 — Aiken, Conrad, *Ushant: An Essay*, Boston: Little, Brown & Co., 1952 (16, 47, 61, 83)**
  - l. 8058 — ———, "William Faulkner: The Novel as Form," 1939. *William Faulkner: Three Decades of Criticism*, ed. Frederick J. Hoffman and Olga W. Vickery. New York: Harcourt, Brace & World, Inc., 1963 (253) → attaches to l. 8057 (Aiken, Conrad, *Ushant: An Essay*, Boston: Little, Brown & C…)

**l. 8059 — Albee, Edward, "Creativity and Commitment," *Saturday Review*, June 4, 1966 (129)**
  - l. 8060 — ———, *The American Dream and The Zoo Story: Two Plays by Edward Albee*. New York: New American Library, Inc. (Signet Books), 1961 (1959) (146) → attaches to l. 8059 (Albee, Edward, "Creativity and Commitment," *Saturday Review…)

**l. 8061 — Alexander, Shana, *Life*, May 19, 1967 (47, 64)**

**l. 8062 — Allen, Don Cameron, *The Ph. D. in English and American Literature*. New York: Holt, Rinehart and Winston, Inc., 1968 (60, 84)**

**l. 8063 — Allen, Jerry, *The Thunder and the Sunshine: A Biography of Joseph Conrad*. New York: G. P. Putnam's Sons, 1958 (73, 135)**

**l. 8064 — Alsop, Joseph and Stewart, *The Reporter's Trade*. New York: Reynal & Co., 1958 (118)**

**l. 8065 — Alsop, Stewart, *The Center*. New York: Harper & Row, Publishers, Inc., 1968 (236)**

**l. 8066 — Altick, Richard, *Preface to Critical Reading*. New York: Holt, Rinehart and Winston, Inc., 1963 (206)**

**l. 8067 — Ambler, Eric, *Intrigue*. New York: Alfred A. Knopf, Inc., 1943 (16, 190)**

**l. 8069 — Amis, Kingsley, *The Anti-Death League*. New York: Harcourt, Brace & World, Inc., 1966 (134)**
  - l. 8070 — ——, *Lucky Jim*. New York: The Viking Press, 1965 (23, 50, 176) → attaches to l. 8069 (Amis, Kingsley, *The Anti-Death League*. New York: Harcourt,…)

**l. 8072 — Angoff, Charles, *The Tone of the Twenties and Other Essays*. South Brunswick, N. J.: A. S. Barnes & Co., 1966 (130)**

**l. 8074 — Ardrey, Robert, *African Genesis*. New York: Atheneum Publishers, 1961 (114–115, 138, 177, 182, 213–214)**

**l. 8076 — Armour, Richard, *American Lit Relit*. New York: McGraw-Hill Book Co., 1964 (194)**

**l. 8078 — Arnold, Magda B., *Emotion and Personality*. New York: Columbia University Press, 1960 (210)**

**l. 8080 — Arvin, Newton, *Herman Melville: A Critical Biography*. New York: William Sloane Associates, 1950 (49, 82)**

**l. 8083 — Asimov, Isaac, *From Earth to Heaven*. Garden City, N. Y.: Doubleday & Co., Inc., 1960 (198–199, 223)**

**l. 8085 — Atkinson, Brooks, *Brief Chronicles*. New York: Coward-McCann, Inc., 1966 (31, 47, 65, 148)**

**l. 8087 — Auden, W. H., *The Dyer's Hand and Other Essays*. New York: Random House, 1962 (1945) (18)**

**l. 8089 — Austen, Jane, *Emma***
  - l. 8090 — ———, *Pride and Prejudice* → attaches to l. 8089 (Austen, Jane, *Emma*…)

**l. 8094 — Baez, Joan, in "Foreword" to *Long Time Coming and a Long Time Gone* by Richard Fariña. New York: Random House, Inc., 1969 (77)**

**l. 8096 — Bailyn, Bernard, *Education in the Forming of American Society*. Chapel Hill: University of North Carolina Press, 1960 (220, 244)**

**l. 8098 — Bainton, Roland H., *Here I Stand: A Life of Martin Luther*. New York: New American Library, Inc. (Mentor Books), 1950 (191, 223)**

**l. 8100 — Baker, Carlos, *Ernest Hemingway—A Life Story*. New York: Charles Scribner's Sons, 1969 (1968) (16)**

**l. 8102 — Baker, Sheridan, *The Complete Stylist*. New York: Thomas Y. Crowell Co., 1966 (29, 198)**

**l. 8104 — Baldwin, James, *Another Country*. New York: Dell Publishing Co., Inc., 1969 (46)**
  - l. 8105 — ——, *Giovanni's Room*. New York: Dial Press, Inc., 1963 (1956) (113, 147, 181, 242, 245) → attaches to l. 8104 (Baldwin, James, *Another Country*. New York: Dell Publishing…)
  - l. 8106 — ——, *Go Tell It on the Mountain*. New York: Grosset & Dunlap, Inc., 1952 (18, 169) → attaches to l. 8104 (Baldwin, James, *Another Country*. New York: Dell Publishing…)
  - l. 8107 — ——, *Tell Me How Long the Train's Been Gone*. New York: Dial Press, Inc., 1968 (18, 76) → attaches to l. 8104 (Baldwin, James, *Another Country*. New York: Dell Publishing…)

**l. 8109 — Baldwin, Norman R., "Island Cottage," *The Countryman*, Summer 1966 (169)**

**l. 8112 — Barth, John, *The Floating Opera*. Garden City, N. Y.: Doubleday & Co., Inc., 1967 (131)**
  - l. 8113 — ——, "The Literature of Exhaustion," *The Atlantic*, August 1967 (187) → attaches to l. 8112 (Barth, John, *The Floating Opera*. Garden City, N. Y.: Doubl…)
  - l. 8114 — ——, *Lost in the Funhouse*. Garden City, N. Y.: Doubleday & Co., Inc., 1968 (1963) (58, 93, 135) → attaches to l. 8112 (Barth, John, *The Floating Opera*. Garden City, N. Y.: Doubl…)

**l. 8116 — Barzun, Jacques, *Classic, Romantic and Modern*. Boston: Little, Brown & Co., 1961 (1943) (22, 47, 65, 222)**

**l. 8118 — Beckett, Samuel, *Murphy*. New York: Grove Press, Inc., 1957 (1938) (17)**

**l. 8120 — Bedient, Calvin, "No Pretense to Coherency," *The Nation*, May 27, 1968 (80)**

**l. 8122 — Beerbohm, Max, *Yet Again*. London: Chapman & Hall, 1909 (16)**

**l. 8125 — Belloc, Hilaire, *A Conversation with an Angel and Other Essays*. New York: Harper & Brothers, Publishers, 1929 (1928) (135)**

**l. 8127 — Bellow, Saul, *The Adventures of Augie March*. New York: The Viking Press, 1960 (1949) (44, 45, 46, 172)**
  - l. 8128 — ——, *Henderson the Rain King*. Greenwich, Conn.: Fawcett Publications, Inc., 1958 (75) → attaches to l. 8127 (Bellow, Saul, *The Adventures of Augie March*. New York: The…)
  - l. 8129 — ——, *Herzog*. Greenwich, Conn.: Fawcett Publications, Inc., 1965 (93, 108, 150, 156, 176, 251) → attaches to l. 8127 (Bellow, Saul, *The Adventures of Augie March*. New York: The…)
  - l. 8130 — ——, *Mosby's Memoirs and Other Stories*. New York: The Viking Press, Inc., 1968 (1951) (47) → attaches to l. 8127 (Bellow, Saul, *The Adventures of Augie March*. New York: The…)
  - l. 8131 — ——, *Seize the Day*. New York: The Viking Press, 1961 (1956) (172) → attaches to l. 8127 (Bellow, Saul, *The Adventures of Augie March*. New York: The…)
  - l. 8132 — ——, *The Victim*. New York: The Viking Press, 1964 (1947) (75) → attaches to l. 8127 (Bellow, Saul, *The Adventures of Augie March*. New York: The…)

**l. 8134 — Benchley, Nathaniel, *Welcome to Xanadu*. New York: Atheneum Publishers, 1968 (44)**

**l. 8136 — Benedict, Ruth, *Patterns of Culture*. New York: New American Library, Inc. (Mentor Books), 1958 (1934) (160, 220)**

**l. 8139 — Bennett, Joan, *Four Metaphysical Poets*. New York: Vintage Books, Inc., 1960 (1934) (133, 169)**

**l. 8142 — Berlin, Isaiah, *Karl Marx: His Life and Environment*. New York: Oxford University Press, 1959 (158)**

**l. 8144 — Blackmur, R. P., *Eleven Essays in the European Novel*. New York: Harcourt, Brace & World, Inc., 1948 (1943) (76, 146)**
  - l. 8145 — ——, *The Lion and the Honeycomb: Essays in Solicitude and Critique*. New York: Harcourt, Brace & World, Inc., 1964 (1935) (67, 185-186) → attaches to l. 8144 (Blackmur, R. P., *Eleven Essays in the European Novel*. New …)

**l. 8147 — Blanshard, Brand, "The Case for Determinism," *Determinism and Freedom*, ed. Sidney Hook. New York: New York University Press, 1958 (28)**

**l. 8149 — Bodsworth, Fred, *The Sparrow's Fall*. Garden City, N. Y.: Doubleday & Co., Inc., 1967 (225)**

**l. 8151 — Bolinger, Dwight, *Aspects of Language*. New York: Harcourt, Brace & World, Inc., 1968 (125)**

**l. 8153 — Bowden, Edwin T., *The Dungeon of the Heart: Human Isolation and the American Novel*. New York: Macmillan Co., 1961 (218)**

**l. 8155 — Bowen, Catherine Drinker, *Adventures of a Biographer*. Boston: Little, Brown & Co., 1959 (1946) (53, 204)**

**l. 8158 — Breslin, Jimmy, "Jimmy Breslin's New York," *Los Angeles Times Magazine*, June 16, 1968 (72)**

**l. 8162 — Brooke, Rupert, *The Prose of Rupert Brooke*, ed. Christopher Hassal. London: Sidgwick & Jackson, 1956 (16)**

**l. 8164 — Brooks, Van Wyck, *A Chilmark Miscellany*. New York: E. P. Dutton & Co., Inc., 1948 (27, 148, 205)**

**l. 8166 — Brower, David, ed., *The Sierra Club Wilderness Handbook*. New York: Ballantine Books, Inc., 1967 (1951) (43)**

**l. 8168 — Brown, Huntington, *Prose Styles: Five Primary Types*. Minneapolis: University of Minnesota Press, 1966 (3, 102)**

**l. 8170 — Buckley, Jerome H., *The Victorian Temper*. New York: Vintage Books, Inc., 1951 (117)**

**l. 8172 — Buckley, William F., Jr., *The Unmaking of a Mayor*. New York: The Viking Press, 1966 (78, 209)**

**l. 8175 — Burgess, Anthony, *Enderby*. New York: W. W. Norton & Co., Inc., 1963 (13, 130, 190)**
  - l. 8176 — ——, *The Novel Now*. New York: W. W. Norton & Co., Inc., 1967 (79) → attaches to l. 8175 (Burgess, Anthony, *Enderby*. New York: W. W. Norton & Co., I…)

**l. 8178 — Bush, Douglas, *Engaged and Disengaged*. Cambridge, Mass.: Harvard University Press, 1966 (209)**
  - l. 8179 — ——, *Mythology and the Romantic Tradition in English Poetry*. New York: W. W. Norton & Co., Inc., 1963 (1937) (106, 152) → attaches to l. 8178 (Bush, Douglas, *Engaged and Disengaged*. Cambridge, Mass.: H…)
  - l. 8180 — ——, *Pagan Myth and Christian Tradition in English Poetry*. Philadelphia: American Philosophical Society, 1968 (66) → attaches to l. 8178 (Bush, Douglas, *Engaged and Disengaged*. Cambridge, Mass.: H…)

**l. 8182 — Campbell, Lily B., *Shakespeare's Histories*. San Marino, Calif.: Huntington Library, 1947 (202)**

**l. 8184 — Capote, Truman, "A Christmas Memory," *Breakfast at Tiffany's*. New York: Random House, 1958 (1950) (89, 92)**
  - l. 8185 — ——, *The Grass Harp*. New York: New American Library (Signet Books), 1956 (1951) (130, 241) → attaches to l. 8184 (Capote, Truman, "A Christmas Memory," *Breakfast at Tiffany'…)
  - l. 8186 — ——, *In Cold Blood*. New York: Random House, 1965 (2, 3, 171) → attaches to l. 8184 (Capote, Truman, "A Christmas Memory," *Breakfast at Tiffany'…)
  - l. 8187 — ——, *Local Color*. New York: Random House, 1950 (1946) (17, 104) → attaches to l. 8184 (Capote, Truman, "A Christmas Memory," *Breakfast at Tiffany'…)
  - l. 8188 — ——, *Other Voices, Other Rooms*. New York: Random House, 1948 (138) → attaches to l. 8184 (Capote, Truman, "A Christmas Memory," *Breakfast at Tiffany'…)

**l. 8191 — Carr, John Dickson, *Poison in Jest*. New York: Collier Books, 1965 (1932) (160)**

**l. 8193 — Cary, Joyce, *An American Visitor*. New York: Harper & Row, Publishers, Inc., [n. d.] (1933) (17)**
  - l. 8194 — ——, *Herself Surprised*. New York: Harper & Row, Publishers, Inc., 1941 (109) → attaches to l. 8193 (Cary, Joyce, *An American Visitor*. New York: Harper & Row, …)

**l. 8196 — Cecil, Lord David, *The Fine Art of Reading*. Indianapolis: Bobbs-Merrill Co., 1956 (81)**

**l. 8198 — Champlin, Charles, "Jayne Mansfield—Almost a Star," *Los Angeles Times*, July 3, 1967 (211)**

**l. 8200 — Chase, Gilbert, *America's Music*, 1st ed. New York: McGraw-Hill Book Co., 1955 (122)**

**l. 8202 — Chase, Mary Ellen, *The Bible and the Common Reader*. New York: Macmillan Co., 1945 (26)**

**l. 8204 — Chase, Richard, *The American Novel and Its Tradition*. Garden City, N. Y.: Double-day & Co., Inc. (Anchor Books), 1957 (128, 217)**

**l. 8206 — Cheever, John, *The Wapshot Chronicle*. New York: Harper & Row, Publishers, Inc., 1957 (1954) (92)**

**l. 8208 — Child, Lee, *Killing Floor***

**l. 8209 — Chomsky, Noam, *Aspects of the Theory of Syntax*. Cambridge, Mass.: Harvard University Press, 1965 (14)**
  - l. 8211 — ———, *Cartesian Linguistics: A Chapter in the History of Rationalist Thought*. New York: Harper & Row, Publishers, Inc., 1966 (171) → attaches to l. 8209 (Chomsky, Noam, *Aspects of the Theory of Syntax*. Cambridge,…)
  - l. 8212 — ——, *Syntactic Structures*. The Hague: Mouton & Co., 1957 (14) → attaches to l. 8209 (Chomsky, Noam, *Aspects of the Theory of Syntax*. Cambridge,…)

**l. 8215 — Christensen, Francis, *Notes Toward a New Rhetoric*. New York: Harper & Row, Publishers, Inc., 1967 (126, 127, 141, 156, 162–163)**
  - l. 8216 — ——, "The Problems of Defining a Mature Style," *English Journal*, April 1968 (41, 42, 55) → attaches to l. 8215 (Christensen, Francis, *Notes Toward a New Rhetoric*. New Yor…)

**l. 8218 — *The Christian Science Monitor*, June 3, 1969 (47)**

**l. 8220 — Churchill, Winston S., *Painting as a Pastime*. New York: Whistlesay House, 1950 (81)**
  - l. 8221 — ——, *A Roving Commission: My Early Life*. New York: Charles Scribner's Sons, 1930 (167, 225) → attaches to l. 8220 (Churchill, Winston S., *Painting as a Pastime*. New York: Wh…)

**l. 8223 — Chute, Marchette, *Two Gentle Men: The Lives of George Herbert and Robert Herrick*. New York: E. P. Dutton & Co., Inc., 1959 (132)**

**l. 8225 — Clark, Sir George, *The Seventeenth Century*, 2d ed. New York: Oxford University Press, 1961 (1947) (218)**

**l. 8227 — Clark, Sir Kenneth, *Ruskin Today*. London: John Murray, 1964 (65, 177)**

**l. 8230 — Condon, Richard, *Any God Will Do*. New York: Random House, 1966 (59)**
  - l. 8231 — ——, *An Infinity of Mirrors*. New York: Random House, 1964 (118) → attaches to l. 8230 (Condon, Richard, *Any God Will Do*. New York: Random House, …)

**l. 8233 — *Consumer Reports*, "How to be a Turned-on, Tuned-in Citizen," October 1968 (166)**

**l. 8235 — Cornford, F. M., *Before and After Socrates*. Cambridge: Cambridge University Press, 1966 (1932) (38–39, 65, 121, 158, 182)**

**l. 8238 — Cousins, Norman, "Is the Presidency Manageable?" *Saturday Review*, April 13, 1968 (123–124)**

**l. 8240 — Cox, Harvey, *The Secular City*. New York: Macmillan Co., 1965 (177, 183, 192, 231)**

**l. 8242 — Cozzens, James Gould, *Children and Others*. New York: Harcourt, Brace & World, Inc., 1964 (1958) (111)**
  - l. 8243 — ——, *Morning Noon and Night*. New York: Harcourt, Brace & World, Inc., 1968 (59, 81, 190) → attaches to l. 8242 (Cozzens, James Gould, *Children and Others*. New York: Harco…)

**l. 8245 — Crews, Frederick C., *E. M. Forster: The Perils of Humanism*. Princeton, N. J.: Princeton University Press, 1962 (207)**

**l. 8247 — Crichton, Robert, *The Secret of Santa Vittoria*. New York: Simon and Schuster, 1965 (19)**

**l. 8249 — Cronin, A. J. *The Green Years*. Boston: Little, Brown & Co., 1944 (143, 145)**
  - l. 8250 — ——, *The Keys of the Kingdom*. Boston: Little, Brown & Co., 1948 (1941) (39, 136, 154) → attaches to l. 8249 (Cronin, A. J. *The Green Years*. Boston: Little, Brown & Co.…)

**l. 8254 — Cyr, Don, "Montage as Visual Synthesis," *Design*, May/June 1966 (90)**

**l. 8258 — Davie, Donald, *Articulate Energy: An Enquiry into the Syntax of English Poetry*. New York: Harcourt, Brace & World, Inc., 1958 (1955) (235, 243–244)**

**l. 8260 — Davis, David Brian, "Violence in American Literature," *The Annals of the American Academy of Political and Social Sciences*, March 1966 (67)**

**l. 8262 — Day, Donald, *Uncle Sam's Uncle Josh*. Boston: Little, Brown & Co., 1953 (61, 62, 66)**

**l. 8264 — Deese, James, "Behavior and Fact," *American Psychologist*, May 1967 (95)**

**l. 8268 — Dickey, James, *Babel to Byzantium*. New York: Farrar, Straus & Giroux, Inc., 1968 (196)**
  - l. 8269 — ——, *Spinning the Crystal Ball*. Washington, D. C.: Library of Congress, 1967 (164) → attaches to l. 8268 (Dickey, James, *Babel to Byzantium*. New York: Farrar, Strau…)

**l. 8271 — Didion, Joan, "The White Album" (1979)**
  - l. 8272 — ———, *The Year of Magical Thinking* (2005) → attaches to l. 8271 (Didion, Joan, "The White Album" (1979)…)

**l. 8273 — Dolan, Joseph P., and Lloyd J. Holloway, *The Treatment and Prevention of Athletic Injuries*. Danville, Ill.: Interstate Printing & Publishers, Inc., 1961 (54)**

**l. 8275 — Dorson, Richard M., *American Folklore*. Chicago: University of Chicago Press, 1959 (166)**

**l. 8277 — Dreiser, Theodore, *Sister Carrie*. New York: Holt, Rinehart and Winston, Inc., 1965 (1907) (131)**

**l. 8279 — Drinkwater, John, *Inheritance*. New York: Henry Holt & Co., 1931 (25)**

**l. 8281 — Durant, Will, *The Story of Philosophy*, 2d ed. New York: Washington Square Press, 1952 (1943) (101, 191, 214)**

**l. 8283 — Durrell, Lawrence, *Justine*. New York: E. P. Dutton & Co., Inc., 1957 (23)**

**l. 8285 — Eastman, Max, *Art and the Life of Action*. New York: Alfred A. Knopf, Inc., 1954 (205)**

**l. 8287 — Eckert, John E. and Frank R. Shaw, *Beekeeping*. New York: Macmillan Co., 1960 (54)**

**l. 8289 — *The Economist*, London, Book Review, June 4, 1966 (165)**

**l. 8291 — Edman, Irwin, "Introduction," *The Consolation of Philosophy*. New York: Random House (Modern Library), 1943 (101)**

**l. 8293 — Eliot, T. S., *On Poetry and Poets*. New York: Farrar, Straus & Cudahy, 1962 (1943) (178, 207)**

**l. 8295 — Elks, Benevolent and Protective Order of, "To Our Wondering Wives," Matchbook Cover (75)**

**l. 8298 — Ellison, Ralph, *Invisible Man*. New York: New American Library, Inc. (Signet Books), 1952 (33, 46, 50, 100, 142, 198, 245)**
  - l. 8299 — ——, *Shadow and Act*. New York: Random House, 1964 (61, 72, 74, 149) → attaches to l. 8298 (Ellison, Ralph, *Invisible Man*. New York: New American Libr…)

**l. 8301 — Ellmann, Lucy, *Ducks, Newburyport* (2019)**

**l. 8302 — Empson, William, *Seven Types of Ambiguity*. New York: New Directions, [n. d.] (144, 182, 207)**
  - l. 8303 — ——, *Some Versions of Pastoral*. New York: New Directions, 1960 (42, 97, 131) → attaches to l. 8302 (Empson, William, *Seven Types of Ambiguity*. New York: New D…)

**l. 8305 — Erikson, Erik H., *Identity, Youth, and Crisis*. New York: W. W. Norton & Co., Inc., 1968 (65)**

**l. 8307 — Espey, John, *The Anniversaries*. New York: Harcourt, Brace & World, Inc., 1963 (89, 114)**

**l. 8309 — Esslin, Martin, *The Theater of the Absurd*. Garden City, N. Y.: Doubleday & Co., Inc. (Anchor Books), 1961 (133, 177, 213)**

**l. 8311 — Faulkner, William, *Absalom, Absalom!* New York: Random House (Modern Library), 1951 (1936) (108, 152, 153, 238)**
  - l. 8312 — ——, *The Hamlet*. New York: Vintage Books, Inc., 1964 (1931) (106) → attaches to l. 8311 (Faulkner, William, *Absalom, Absalom!* New York: Random Hous…)
  - l. 8313 — ——, *The Mansion*. New York: Vintage Books, Inc., 1959 (1955) (168) → attaches to l. 8311 (Faulkner, William, *Absalom, Absalom!* New York: Random Hous…)
  - l. 8314 — ——, *Sartoris*. New York: Harcourt, Brace & Co., Inc., 1929 (106, 139) → attaches to l. 8311 (Faulkner, William, *Absalom, Absalom!* New York: Random Hous…)
  - l. 8315 — ——, "The Stockholm Address," *William Faulkner: Three Decades of Criticism*, ed. Frederick J. Hoffman and Olga W. Vickery. New York: Harcourt, Brace & World, Inc., 1963 (1960) (105) → attaches to l. 8311 (Faulkner, William, *Absalom, Absalom!* New York: Random Hous…)
  - l. 8317 — ———, *The Town*. New York: Vintage Books, Inc., 1957 (168, 246–247, 251) → attaches to l. 8311 (Faulkner, William, *Absalom, Absalom!* New York: Random Hous…)

**l. 8319 — Fiedler, Leslie, *The Last Jew in America*. New York: Stein & Day, 1966 (22)**
  - l. 8320 — ——, *Waiting for the End*. New York: Stein & Day, 1964 (90) → attaches to l. 8319 (Fiedler, Leslie, *The Last Jew in America*. New York: Stein …)

**l. 8322 — Finney, Jack, *The Woodrow Wilson Dime*. New York: Simon & Schuster, 1968 (38)**

**l. 8324 — Firbas, Jan, "From Comparative Word-order Studies," *Brno Studies in English*, 1964 (125)**

**l. 8326 — Fischer, John, *The Stupidity Problem and Other Harassments*. New York: Harper & Row, Publishers, Inc., 1948 (80, 161)**

**l. 8328 — Fitzgerald, F. Scott, *Babylon Revisited and Other Stories*. New York: Charles Scribner's Sons, 1960 (1920) (91)**
  - l. 8329 — ——, *The Crack-up*, ed. Edmund Wilson. New York: New Directions, 1945 (1931) (56, 163, 164) → attaches to l. 8328 (Fitzgerald, F. Scott, *Babylon Revisited and Other Stories*.…)
  - l. 8330 — ——, *The Great Gatsby*. New York: Charles Scribner's Sons, 1953 (1925) (107, 128) → attaches to l. 8328 (Fitzgerald, F. Scott, *Babylon Revisited and Other Stories*.…)
  - l. 8331 — ——, *Tender Is the Night*. New York: Charles Scribner's Sons, 1962 (1933) (135, 172, 185, 210, 242) → attaches to l. 8328 (Fitzgerald, F. Scott, *Babylon Revisited and Other Stories*.…)
  - l. 8332 — ——, *This Side of Paradise*. New York: Charles Scribner's Sons, 1960 (1920) (23, 27, 32) → attaches to l. 8328 (Fitzgerald, F. Scott, *Babylon Revisited and Other Stories*.…)

**l. 8334 — Forster, E. M., *A Passage to India*. New York: Harcourt, Brace & Co., Inc., 1924 (220, 234, 240, 244)**
  - l. 8335 — ——, *Two Cheers For Democracy*. New York: Harcourt, Brace & World, Inc., 1951 (1938) (228) → attaches to l. 8334 (Forster, E. M., *A Passage to India*. New York: Harcourt, Br…)

**l. 8337 — Fowler, H. W., *A Dictionary of Modern English Usage*, 2d ed. revised by E. Gowers. New York: Oxford University Press, 1965 (198)**

**l. 8339 — Fowles, John, *The Magus*. Boston: Little, Brown & Co., 1965 (45, 153)**

**l. 8342 — Frame, Janet, *The Reservoir: Stories and Sketches*. New York: George Braziller, Inc., 1963 (19, 31, 70)**
  - l. 8343 — ——, *Scented Gardens for the Blind*. New York: George Braziller, Inc., 1964 (21) → attaches to l. 8342 (Frame, Janet, *The Reservoir: Stories and Sketches*. New Yor…)

**l. 8345 — Frayn, Michael, *Against Entropy*. New York: The Viking Press, 1967 (224)**

**l. 8347 — Freedman, Ralph, *The Lyrical Novel: Studies in Herman Hesse, André Gide and Virginia Woolf*. Princeton, N. J.: Princeton University Press, 1963 (94)**

**l. 8350 — Friedman, Albert B., "Introduction," *The Viking Book of Folk Ballads of the English-Speaking World*. New York: The Viking Press, 1966 (1956) (64)**

**l. 8352 — Friedman, Norman, "The Waters of Annihilation: Double Vision in *To the Light-house*," *A Journal of English Literary History*, 1955 (219)**

**l. 8355 — Frye, Northrop, *Fables of Identity*. New York: Harcourt, Brace & World, Inc., 1963 (44, 185)**
  - l. 8356 — ——, *The Well-Tempered Critic*. Bloomington: Indiana University Press, 1963 (124) → attaches to l. 8355 (Frye, Northrop, *Fables of Identity*. New York: Harcourt, Br…)

**l. 8358 — Fuller, Roy, "Poetry: Tradition and Belief," *The Craft of Letters in England: A Symposium*, ed. John Lehmann. London: Cresset Press, 1956 (195)**

**l. 8360 — Furlong, William Barry, "Out in the Bleachers Where the Action Is," *Harper's*, July 1966 (137)**

**l. 8362 — Galbraith, John Kenneth, *The Great Crash, 1929*. Boston: Houghton Mifflin Co., 1961 (1955) (36)**
  - l. 8364 — ———, *The Triumph*. Boston: Houghton Mifflin Co., 1968 (131) → attaches to l. 8362 (Galbraith, John Kenneth, *The Great Crash, 1929*. Boston: Ho…)

**l. 8366 — Gardner, Helen, *The Art of T. S. Eliot*. New York: E. P. Dutton & Co., 1959 (151)**

**l. 8369 — Gary, Romain, *Nothing Important Ever Dies*. London: Cresset Press, 1960 (36, 71, 72)**

**l. 8371 — Geismar, Maxwell, *Writers in Crisis*. Boston: Houghton Mifflin Co., 1942 (147, 180, 187–188)**

**l. 8373 — Genauer, Emily, "Skyscraper a Blockbuster of Controversy," *Los Angeles Times Calendar*, July 7, 1968 (222)**

**l. 8375 — Gibson, Walker, *Tough, Sweet & Stuffy: An Essay on Modern American Prose Styles*. Bloomington: Indiana University Press, 1966 (4, 55, 198, 199–200)**

**l. 8377 — Gibson, William, *A Mass for the Dead*. New York: Atheneum Publishers, 1968 (17)**

**l. 8379 — Glazer, Nathan, "Student Politics in a Democratic Society," *The American Scholar*, Spring 1967 (179)**

**l. 8381 — Glueck, Grace, "The Kinetic Eye: Environmental Art," *House Beautiful*, October 1968 (167)**

**l. 8383 — Golding, William, *Free Fall*. London: Faber & Faber, Ltd., 1959 (46, 75, 128, 168, 247)**
  - l. 8384 — ——, *Lord of the Flies*. New York: G. P. Putnam's Sons, 1959 (1954) (21) → attaches to l. 8383 (Golding, William, *Free Fall*. London: Faber & Faber, Ltd., …)
  - l. 8385 — ——, *Pincher Martin*. New York: G. P. Putnam's Sons, 1966 (1956) (18, 21, 25, 85, 88, 93, 190) → attaches to l. 8383 (Golding, William, *Free Fall*. London: Faber & Faber, Ltd., …)
  - l. 8386 — ——, *The Pyramid*. New York: Harcourt, Brace & World, Inc., 1967 (1966) (70, 81) → attaches to l. 8383 (Golding, William, *Free Fall*. London: Faber & Faber, Ltd., …)
  - l. 8387 — ——, *The Spire*. New York: Pocket Books, Inc., 1966 (91) → attaches to l. 8383 (Golding, William, *Free Fall*. London: Faber & Faber, Ltd., …)
  - l. 8389 — ——, *Soldier in the Rain*. New York: Atheneum Publishers, 1960 (22, 83) → attaches to l. 8383 (Golding, William, *Free Fall*. London: Faber & Faber, Ltd., …) ⚠ ORPHAN (see above)

**l. 8391 — Goodman, Paul, *The Society I Live In Is Mine*. New York: Horizon Press, 1962 (229)**

**l. 8393 — Gordimer, Nadine, *The Soft Voice of the Serpent*. New York: The Viking Press, 1962 (1950) (127)**

**l. 8395 — Gordon, Ian A., *The Movement of English Prose*. London: Longmans, Green & Co., Ltd., 1966 (141)**

**l. 8397 — A Graduate School Announcement (200)**

**l. 8399 — Grafton, Sue, *Keziah Dane*. New York: Macmillan Co., 1967 (52, 220, 245)**

**l. 8401 — Graham, Sheila, *The College of One*. New York: The Viking Press, 1967 (1966) (17)**

**l. 8403 — Graves, Robert, *Count Belisarius*. New York: Pyramid Publications, Inc., 1938 (47, 58, 85)**
  - l. 8404 — ——, "Introduction," *Selected Poems of Robert Frost*. New York: Holt, Rinehart and Winston, Inc., 1963 (203–204) → attaches to l. 8403 (Graves, Robert, *Count Belisarius*. New York: Pyramid Public…)
  - l. 8405 — ——, *Man Does, Woman Is*. Garden City, N. Y.: Doubleday & Co., Inc., 1964 (28) → attaches to l. 8403 (Graves, Robert, *Count Belisarius*. New York: Pyramid Public…)

**l. 8407 — Green, Martin, "The Image-Maker," *Salinger: A Critical and Personal Portrait*, ed. Henry Anatole Grunwald. New York: Harper & Row, Publishers, Inc., 1962 (180)**

**l. 8409 — Greenaway, Frank, *John Dalton and the Atom*. Ithaca, N. Y.: Cornell University Press, 1966 (224)**

**l. 8411 — Greene, Graham, *The End of the Affair*. New York: The Viking Press, 1962 (1951) (105)**
  - l. 8412 — ——, *The Heart of the Matter*. New York: The Viking Press, 1948 (176, 186) → attaches to l. 8411 (Greene, Graham, *The End of the Affair*. New York: The Vikin…)
  - l. 8413 — ——, *A Sense of Reality*. New York: The Viking Press, 1963 (21) → attaches to l. 8411 (Greene, Graham, *The End of the Affair*. New York: The Vikin…)

**l. 8417 — Halliday, M. A. K., and Ruqaiya Hasan, *Cohesion in English*. London: Longman, 1976**

**l. 8418 — Handlin, Oscar and Mary, *The Dimensions of Liberty*. Cambridge, Mass.: Belknap Press of Harvard University Press, 1961 (178, 231-232)**

**l. 8420 — Hardy, Thomas, *Tess of the D'Urbervilles*. New York: Washington Square Press, 1960 (1891) (43)**

**l. 8422 — Harris, James, *Hermes or a Philosophical Inquiry Concerning Universal Grammar*. London: printed for John Nourse and Paul Vaillant, 1771 (1751) (86-87)**

**l. 8424 — Harsch, Joseph C., "Ghetto Impressions—3," *Christian Science Monitor*, June 3, 1969 (33)**

**l. 8426 — Harshbarger, Karl, "Who Killed Laius?" *Tulane Drama Review*, Summer 1965 (179-180)**

**l. 8430 — Hassan, Ihab, "Sensitive Outsider vs. Vulgarian," *Salinger: A Critical and Personal Portrait*, ed. Henry Anatole Grunwald. New York: Harper & Row, Publishers, Inc., 1962 (215)**

**l. 8432 — Hawkes, John, *The Cannibal*. Norfolk, Conn.: New Directions, 1962 (134, 249)**

**l. 8434 — Hawkes, Terence, "Shakespeare in Our Time," *Yale Review*, Summer 1967 (216)**

**l. 8436 — Hayter, Earl W., *The Troubled Farmer*. Dekalb: Northern Illinois University Press, 1968 (39)**

**l. 8438 — Heckscher, August, "Nature and the City," *Natural History*, March 1968 (216)**

**l. 8440 — Heller, Joseph, *Catch-22*. New York: Dell Publishing Co., Inc., 1965 (1955) (45, 176)**
  - l. 8442 — ——, "Introduction," *Men at War: The Best War Stories of All Time*. New York: Crown Publishers, Inc., 1942 (37, 232) → attaches to l. 8440 (Heller, Joseph, *Catch-22*. New York: Dell Publishing Co., I…) ⚠ ORPHAN (see above)
  - l. 8443 — ——, *The Sun Also Rises*. New York: Charles Scribner's Sons, 1954 (1926) (29, 72, 100, 159) → attaches to l. 8440 (Heller, Joseph, *Catch-22*. New York: Dell Publishing Co., I…) ⚠ ORPHAN (see above)
  - l. 8445 — ——, *Here to Stay*. New York: Alfred A. Knopf, Inc. 1963 (65, 72, 94) → attaches to l. 8440 (Heller, Joseph, *Catch-22*. New York: Dell Publishing Co., I…) ⚠ ORPHAN (see above)
  - l. 8446 — ——, *A Single Pebble*. New York: Alfred A. Knopf, Inc., 1956 (91, 136, 237) → attaches to l. 8440 (Heller, Joseph, *Catch-22*. New York: Dell Publishing Co., I…) ⚠ ORPHAN (see above)
  - l. 8447 — ——, *White Lotus*. New York: Bantam Books, Inc., 1969 (172) → attaches to l. 8440 (Heller, Joseph, *Catch-22*. New York: Dell Publishing Co., I…) ⚠ ORPHAN (see above)

**l. 8449 — Herxheimer, Andrew, ed., *A Symposium on Drugs and Sensory Functions*. Boston: Little, Brown & Co., 1968 (84)**

**l. 8452 — Hilton, James, *Nothing So Strange*. Boston: Little, Brown & Co., 1947 (138)**

**l. 8455 — Hoffer, Eric, *The Passionate State of Mind and Other Aphorisms*. New York: Harper & Brothers, Publishers, 1955 (18, 24, 190, 196)**

**l. 8457 — Hofstadter, Richard, *Anti-Intellectualism in American Life*. New York: Alfred A. Knopf, Inc., 1963 (119)**

**l. 8459 — Hoggart, Richard, "The Voices of Lawrence," *New Statesman*, June 14, 1968 (208)**

**l. 8462 — Holloway, John, *The Colours of Clarity: Essays on Contemporary Literature and Education*. London: Routledge & Kegan Paul, Ltd., 1964 (254)**

**l. 8465 — Horan, Ellen, "Special Report: New England Yachting," *Yachting*, July 1966 (167)**

**l. 8467 — Houghton, Timothy, *The First Season*. New York: William Morrow & Co., Inc., 1967 (226)**

**l. 8469 — Houghton, Walter E., *The Victorian Frame of Mind*, New Haven, Conn.: Yale University Press, 1967 (1957) (178)**

**l. 8471 — Howe, Irving, "First Novels: Sweet and Sour," *Harper's*, May 1968 (31, 218)**
  - l. 8472 — ——, "Radical Questions and the American Intellectual," *Partisan Review*, Spring 1966 (90) → attaches to l. 8471 (Howe, Irving, "First Novels: Sweet and Sour," *Harper's*, Ma…)
  - l. 8473 — ——, *Thomas Hardy*. New York: Macmillan Co., 1967 (65) → attaches to l. 8471 (Howe, Irving, "First Novels: Sweet and Sour," *Harper's*, Ma…)
  - l. 8474 — ——, *A World More Attractive: A View of Modern Literature and Politics*. New York: Horizon Press, 1963 (48, 51) → attaches to l. 8471 (Howe, Irving, "First Novels: Sweet and Sour," *Harper's*, Ma…)

**l. 8477 — Hughes, Langston, *The Langston Hughes Reader*. New York: George Braziller, Inc., 1958 (197)**
  - l. 8478 — ——, *The Ways of White Folks*. New York: Alfred A. Knopf, Inc., 1934 (1933) (20) → attaches to l. 8477 (Hughes, Langston, *The Langston Hughes Reader*. New York: Ge…)

**l. 8480 — Hughes-Stanton, Corin, "Beside the Same Seaside," *The Illustrated London News*, August 6, 1966 (170)**
  - l. 8482 — ——, *Brave New World*. New York: Harper & Brothers, Publishers, 1946 (1932) (92) → attaches to l. 8480 (Hughes-Stanton, Corin, "Beside the Same Seaside," *The Illus…) ⚠ ORPHAN (see above)
  - l. 8483 — ——, *Literature and Science*. New York: Harper & Row, Publishers, Inc., 1963 (91, 132) → attaches to l. 8480 (Hughes-Stanton, Corin, "Beside the Same Seaside," *The Illus…) ⚠ ORPHAN (see above)
  - l. 8484 — ——, *The Olive Tree and Other Essays*. New York: Harper & Brothers, Publishers, 1937 (231) → attaches to l. 8480 (Hughes-Stanton, Corin, "Beside the Same Seaside," *The Illus…) ⚠ ORPHAN (see above)
  - l. 8485 — ——, *Two or Three Graces and Other Stories*. New York: George H. Doran Co., 1926 (26) → attaches to l. 8480 (Hughes-Stanton, Corin, "Beside the Same Seaside," *The Illus…) ⚠ ORPHAN (see above)

**l. 8487 — Hyman, Stanley Edgar, *The Tangled Bank: Darwin, Marx, Frazer and Freud as Imaginative Writers*. New York: Atheneum Publishers, 1962 (216)**

**l. 8489 — Iacopi, Robert, *Earthquake Country*. Menlo Park, Calif.: Lane Book Co., 1969 (1964) (48)**

**l. 8491 — Isherwood, Christopher, *The Memorial*. London: Hogarth Press, 1932 (38, 82)**

**l. 8493 — Ishiguro, Kazuo, *The Remains of the Day* (1989)**

**l. 8494 — Israel, Peter, *The Hen's House*. New York: G. P. Putnam's Sons, 1967 (46)**

**l. 8496 — Jackson, Shirley, *Come Along with Me*. New York: The Viking Press, Inc., 1968 (1948) (69, 194)**

**l. 8498 — Jarrell, Randall, *Pictures from an Institution*. New York: Alfred A. Knopf, Inc., 1954 (79, 121)**

**l. 8500 — Jespersen, Otto, *Essentials of English Grammar*. University, Ala.: University of Alabama Press, 1964 (189)**

**l. 8502 — Johnson, Edgar, *Charles Dickens: His Tragedy & Triumph*. New York: Simon & Schuster, 1952 (34)**

**l. 8504 — Joyce, James, *Dubliners*. New York: The Viking Press, 1967 (1916) (107, 110)**
  - l. 8506 — ——, *A Portrait of the Artist as a Young Man*. New York: The Viking Press, 1964 (1916) (22, 32, 35, 58, 66, 98, 111, 138, 154, 172, 181, 233, 234, 239, 241, 243, 246) → attaches to l. 8504 (Joyce, James, *Dubliners*. New York: The Viking Press, 1967 …)
  - l. 8507 — ———, *Ulysses*. New York: Random House (Modern Library), 1961 (1914) (221) → attaches to l. 8504 (Joyce, James, *Dubliners*. New York: The Viking Press, 1967 …)

**l. 8509 — Kael, Pauline, *Kiss Kiss Bang Bang*. New York: Bantam Books, Inc., 1965 (33)**

**l. 8511 — Kafka, Franz, *The Trial*, trans. Willa and Edwin Muir**

**l. 8512 — Kain, Richard, *Fabulous Voyager: James Joyce's "Ulysses"*. New York: The Viking Press, 1959 (1947) (184, 186–187, 217, 240)**

**l. 8514 — Kanin, Garson, *Remembering Mr. Maugham*. New York: Atheneum Publishers, 1966 (1962) (28, 93)**

**l. 8516 — Kaufmann, Walter, *The Faith of a Heretic*. Garden City, N. Y.: Doubleday & Co., Inc., 1963 (1961) (18, 70, 197)**

**l. 8518 — Kazan, Elia, *The Arrangement*. New York: Stein & Day, 1967 (224)**

**l. 8520 — Kent, Norman, "The Erie Canal: A Record in Pastels by J. Erwin Porter," *American Artists*, Summer 1966 (128)**

**l. 8522 — Kermode, Frank, *Continuities*. New York: Random House, 1968 (1962) (134)**

**l. 8524 — Kerr, Walter, *The Decline of Pleasure*. New York: Simon & Schuster, 1962 (117)**

**l. 8527 — Kincaid, Jamaica, "Girl" (1978)**

**l. 8528 — King, Martin Luther, Jr., "Letter from Birmingham Jail" (1963)**

**l. 8529 — Knight, Arthur, *The Liveliest Art: A Panoramic History of the Movies*. New York: Macmillan Co., 1957 (51)**

**l. 8531 — Knight, G. Wilson, *Chariot of Wrath*. London: Faber & Faber, Ltd., 1942 (48, 137)**
  - l. 8532 — ———, *Poets of Action*. London: Methuen & Co., Ltd., 1967 (18, 52) → attaches to l. 8531 (Knight, G. Wilson, *Chariot of Wrath*. London: Faber & Faber…)
  - l. 8533 — ———, *The Saturnian Quest: A Chart of the Prose Works of John Cowper Powys*. New York: Barnes and Noble, 1964 (50) → attaches to l. 8531 (Knight, G. Wilson, *Chariot of Wrath*. London: Faber & Faber…)
  - l. 8534 — ———, *The Wheel of Fire*. New York: Meridian Books, Inc., 1960 (80, 133) → attaches to l. 8531 (Knight, G. Wilson, *Chariot of Wrath*. London: Faber & Faber…)

**l. 8536 — Knowles, John, *Indian Summer*. New York: Random House, 1966 (19, 78, 205)**
  - l. 8537 — ———, *A Separate Peace*. New York: Macmillan Co., 1959 (88, 107, 155, 245–246) → attaches to l. 8536 (Knowles, John, *Indian Summer*. New York: Random House, 1966…)

**l. 8539 — Krieger, Murray, "Afterword," *Lord Jim* by Joseph Conrad. New York: New American Library, Inc. (Signet Classics), 1961 (183)**

**l. 8541 — Kroll, Jack, "Theater of Crisis," *Newsweek*, May 5, 1969 (191)**

**l. 8543 — Krook, Dorothea, *The Ordeal of Consciousness in Henry James*. Cambridge: Cambridge University Press, 1962 (253)**

**l. 8545 — Kunhardt, Philip B., Jr., *My Father's Country*, quoted in *Life Magazine*, July 4, 1970. New York: Random House, Inc., 1970 (173–174)**

**l. 8547 — Land, Myrick, *The Fine Art of Literary Mayhem*. London: Hamish Hamilton, Ltd., 1963 (1962) (211)**

**l. 8549 — Lasky, Victor, *The Ugly Russian*. New York: Trident Press, 1965 (121)**

**l. 8551 — Lawrence, D. H., *Etruscan Places*. New York: The Viking Press, 1957 (1932) (82, 93)**
  - l. 8552 — ———, *Sons and Lovers*. New York: New American Library, Inc. (Signet Books), 1960 (1913) (81, 91, 93, 138, 155, 220, 239) → attaches to l. 8551 (Lawrence, D. H., *Etruscan Places*. New York: The Viking Pre…)
  - l. 8553 — ———, *Women in Love*. New York: The Viking Press, 1960 (1920) (235–236) → attaches to l. 8551 (Lawrence, D. H., *Etruscan Places*. New York: The Viking Pre…)

**l. 8555 — Leacock, Stephen, *The Bodley Head Leacock*. London: The Bodley Head, 1957 (50)**

**l. 8557 — Leavis, F. R., *The Great Tradition*. New York: New York University Press, 1964 (1948) (79)**

**l. 8559 — Lee, Harper, *To Kill a Mockingbird*. Philadelphia: J. B. Lippincott Co., 1960 (113)**

**l. 8561 — Lees, Francis Noel, "The Keys Are at the Palace," *College English*, November 1966 (215)**

**l. 8563 — Leff, Gordon, *The Tyranny of Concepts: A Critique of Marxism*. London: Merlin Press, 1961 (219)**

**l. 8565 — Lekachman, Robert, *The Age of Keynes*. New York: Random House, 1966 (147)**
  - l. 8567 — ——, "What's Up with Taxes?" *The Atlantic*, August 1966 (180) → attaches to l. 8565 (Lekachman, Robert, *The Age of Keynes*. New York: Random Hou…)

**l. 8569 — Lemon, Richard, "Psychiatry: The Uncertain Science," *The Saturday Evening Post*, August 10, 1968 (119)**

**l. 8571 — Lessing, Doris, *Children of Violence*. New York: Simon & Schuster, 1964 (1952) (134)**
  - l. 8572 — ———, *In Pursuit of the English*. London: MacGibbon & Kee, Ltd., 1960 (57, 81) → attaches to l. 8571 (Lessing, Doris, *Children of Violence*. New York: Simon & Sc…)

**l. 8575 — Levin, Ira, *Rosemary's Baby*. New York: Random House, 1967 (249)**

**l. 8577 — Lewis, C. S., *The Allegory of Love*. New York: Oxford University Press, 1966 (1936) (5, 7, 105)**
  - l. 8578 — ———, *The Pilgrim's Regress*. Grand Rapids, Mich.: William B. Eerdmans Publishing Co., 1958 (133) → attaches to l. 8577 (Lewis, C. S., *The Allegory of Love*. New York: Oxford Unive…)
  - l. 8579 — ———, *That Hideous Strength*. London: The Bodley Head, 1960 (1945) (19, 27, 101) → attaches to l. 8577 (Lewis, C. S., *The Allegory of Love*. New York: Oxford Unive…)
  - l. 8580 — ———, *They Asked for a Paper*. London: Geoffrey Bles, Ltd., 1962 (60) → attaches to l. 8577 (Lewis, C. S., *The Allegory of Love*. New York: Oxford Unive…)

**l. 8582 — Lewis, R. W. B., *The American Adam*. Chicago: University of Chicago Press, 1955 (75, 109, 129)**

**l. 8584 — Lewis, Sinclair, *Babbitt*. New York: New American Library, Inc. (Signet Books), 1961 (1922) (105, 128, 139, 148)**

**l. 8586 — Lewis, Wyndham, *Blasting and Bombardiering*. Berkeley: University of California Press, 1967 (23, 52)**

**l. 8588 — Lewisohn, Ludwig, *Expression in America*. New York: Harper & Brothers, Publishers, 1932 (111, 194-195)**

**l. 8591 — Lillard, Richard G., *Eden in Jeopardy*. New York: Alfred A. Knopf, Inc., 1966 (77, 228)**

**l. 8595 — Lockridge, Ross, Jr., *Raintree County*. New York: Pocket Books, Inc., 1948 (1947) (154, 155, 185, 220, 242, 249)**

**l. 8597 — *London Times Literary Supplement*, October 2, 1937 (163)**

**l. 8599 — *Los Angeles Times*, November 17, 1968 (160)**

**l. 8601 — Lowell, Robert, *Life Studies*. New York: Farrar, Straus & Giroux, Inc., 1959 (1956) (165)**
  - l. 8602 — ———, *Near the Ocean: Poems*. New York: Farrar, Straus & Giroux, Inc., 1967 (1963) (208) → attaches to l. 8601 (Lowell, Robert, *Life Studies*. New York: Farrar, Straus & G…)

**l. 8604 — Lowry, Malcolm, *Ultramarine*. Philadelphia: J. B. Lippincott Co., 1962 (66)**
  - l. 8605 — ———, *Under the Volcano*. Philadelphia: J. B. Lippincott Co., 1965 (1947) (208) → attaches to l. 8604 (Lowry, Malcolm, *Ultramarine*. Philadelphia: J. B. Lippincot…)

**l. 8607 — Lucas, F. L., *The Search for Good Sense*. London: Cassell & Co., Ltd., 1958 (35)**

**l. 8610 — McCarthy, Cormac, *Blood Meridian***
  - l. 8611 — ———, *The Road* (2006) → attaches to l. 8610 (McCarthy, Cormac, *Blood Meridian*…)

**l. 8612 — McCarthy, Mary, *Cast a Cold Eye*. New York: Harcourt, Brace & World, Inc., 1950 (1944) (135)**
  - l. 8613 — ———, *On the Contrary*. New York: Farrar, Straus & Cudahy, Inc., 1961 (1946) (247) → attaches to l. 8612 (McCarthy, Mary, *Cast a Cold Eye*. New York: Harcourt, Brace…)

**l. 8615 — McCartney, William, *Olfaction and Odours: An Osphréiological Essay*. Berlin: Springer-Verlag, 1968 (199)**

**l. 8617 — McCormack, Mike, *Solar Bones* (2016)**

**l. 8618 — McCrea, W. H., "Cosmology after Half a Century," *Science*, June 21, 1968 (46)**

**l. 8620 — McCullers, Carson, *Clock without Hands*. Boston: Houghton Mifflin Co., 1961 (19)**
  - l. 8621 — ———, *The Heart Is a Lonely Hunter*. New York: Bantam Books, Inc., 1958 (1940) (105) → attaches to l. 8620 (McCullers, Carson, *Clock without Hands*. Boston: Houghton M…)
  - l. 8622 — ———, *Reflections in a Golden Eye*. Boston: Houghton Mifflin Co., 1941 (136, 190) → attaches to l. 8620 (McCullers, Carson, *Clock without Hands*. Boston: Houghton M…)

**l. 8624 — McDonald, Forrest, *E Pluribus Unum: The Foundation of the American Republic*. Boston: Houghton Mifflin Co., 1965 (68, 94)**

**l. 8626 — McElroy, Davis Dunbar, *Existentialism and Modern Literature*. New York: Philosophical Library, Inc., 1963 (184)**

**l. 8628 — MacLeish, Archibald, *A Continuing Journey*. Boston: Houghton Mifflin Co., 1968 (68, 87)**
  - l. 8629 — ———, "Why Can't They Say What They Mean?" *To the Young Writer*, ed. A. L. Bader. Ann Arbor: University of Michigan, 1963 (118) → attaches to l. 8628 (MacLeish, Archibald, *A Continuing Journey*. Boston: Houghto…)

**l. 8631 — Mailer, Norman, *Advertisements for Myself*. New York: G. P. Putnam's Sons, 1956 (21, 24)**
  - l. 8632 — ———, *An American Dream*. New York: Dell Publishing Co., Inc., 1965 (103, 157) → attaches to l. 8631 (Mailer, Norman, *Advertisements for Myself*. New York: G. P.…)
  - l. 8633 — ———, *The Armies of the Night*. New York: New American Library, Inc. (Signet Books), 1968 (50, 72) → attaches to l. 8631 (Mailer, Norman, *Advertisements for Myself*. New York: G. P.…)
  - l. 8634 — ———, *Miami and the Siege of Chicago*. New York: New American Library, Inc. (Signet Books), 1968 (103) → attaches to l. 8631 (Mailer, Norman, *Advertisements for Myself*. New York: G. P.…)

**l. 8636 — Malamud, Bernard, *The Assistant*. New York: New American Library, Inc. (Signet Books), 1957 (15, 17, 19, 20, 70, 71)**
  - l. 8637 — ———, *The Fixer*. New York: Dell Publishing Co., Inc., 1967 (1966) (38) → attaches to l. 8636 (Malamud, Bernard, *The Assistant*. New York: New American Li…)
  - l. 8638 — ———, *Idiots First*. New York: Farrar, Straus & Giroux, Inc., 1963 (1950) (106) → attaches to l. 8636 (Malamud, Bernard, *The Assistant*. New York: New American Li…)
  - l. 8639 — ———, *The Magic Barrel*. New York: Farrar, Straus & Giroux, Inc., 1958 (147, 241) → attaches to l. 8636 (Malamud, Bernard, *The Assistant*. New York: New American Li…)
  - l. 8640 — ———, *A New Life*. New York: Dell Publishing Co., Inc., 1961 (59, 74, 150) → attaches to l. 8636 (Malamud, Bernard, *The Assistant*. New York: New American Li…)

**l. 8642 — Mander, Jerry, George Dippel, and Howard Gossage, *The Great International Paper Airplane Book*. New York: Simon & Schuster, 1967 (44)**

**l. 8644 — Marckwardt, Albert H., *American English*. New York: Oxford University Press, 1964 (1958) (132)**

**l. 8646 — Marx, Wesley, *The Frail Ocean*. New York: Ballantine Books, Inc., 1967 (34)**

**l. 8648 — Masefield, John, *Live and Kicking Ned*. New York: Macmillan Co., 1939 (87)**

**l. 8650 — Maugham, Robin, *Somerset and All the Maughams*. New York: New American Library, Inc., 1966 (241)**

**l. 8652 — Maugham, W. Somerset, *Of Human Bondage*. New York: Pocket Books, Inc., 1961 (1915) (91, 113, 127)**
  - l. 8653 — ———, *The Razor's Edge*. Garden City, N. Y.: Doubleday & Co., Inc., 1944 (209) → attaches to l. 8652 (Maugham, W. Somerset, *Of Human Bondage*. New York: Pocket B…)
  - l. 8654 — ———, *The Summing Up*. New York: New American Library, Inc. (Signet Books), 1964 (1938) (48, 198) → attaches to l. 8652 (Maugham, W. Somerset, *Of Human Bondage*. New York: Pocket B…)

**l. 8656 — May, Jacques M., *The Ecology of Malnutrition in the French-Speaking Countries of West Africa and Madagascar*. New York: Hafner Publishing Co., 1968 (45)**

**l. 8658 — Meeuse, Bastiaan J. D., "The Voodoo Lily," *Scientific American*, July 1966 (170)**

**l. 8661 — Merton, Thomas, *The Behavior of Titans*. New York: New Directions, 1961 (25, 26, 134)**
  - l. 8662 — ———, *The Seven Storey Mountain*. New York: Harcourt, Brace & World, Inc., 1948 (38) → attaches to l. 8661 (Merton, Thomas, *The Behavior of Titans*. New York: New Dire…)

**l. 8665 — Michener, James A., *Hawaii*. New York: Random House, 1959 (136, 154, 239, 246)**
  - l. 8667 — ———, *The Source*. New York: Random House, 1965 (16) → attaches to l. 8665 (Michener, James A., *Hawaii*. New York: Random House, 1959 (…)

**l. 8669 — Michigan Millers Mutual Insurance Company, "Windstorm Exterior Paint and Waterproofing Exclusion Clause" (200)**

**l. 8671 — Milic, Louis Tonko, "Metaphysics in the Criticism of Style," *College Composition and Communication*, October 1966 (4)**
  - l. 8672 — ——, *A Quantitative Approach to the Style of Jonathan Swift*. The Hague: Mouton & Co., 1967 (3) → attaches to l. 8671 (Milic, Louis Tonko, "Metaphysics in the Criticism of Style,"…)

**l. 8674 — Miller, Henry, *Henry Miller on Writing*, ed. Thomas H. Moore. New York: New Directions, 1964 (73)**

**l. 8676 — Miller, Perry, ed., *The American Transcendentalists: Their Prose and Poetry*. Garden City, N. Y.: Doubleday & Co., Inc., 1957 (193)**

**l. 8678 — Miller, William Robert, "Is the Church Obsolete?" *The American Scholar*, Spring 1967 (178)**

**l. 8680 — Mills, C. Wright, *Power, Politics, and People: The Collected Essays of C. Wright Mills*, ed. Irving L. Horowitz. New York: Oxford University Press, 1963 (131, 184, 213)**

**l. 8682 — Mitchell, Margaret, *Gone with the Wind*. New York: Macmillan Co., 1964 (1936, 177, 216)**

**l. 8684 — Mollenhoff, Clark R., *Tentacles of Power: The Story of Jimmy Hoffa*. Cleveland: World Publishing Co., 1965 (45)**

**l. 8686 — Moore, Brian, *The Emperor of Ice-Cream*. New York: The Viking Press, 1965 (20, 71)**
  - l. 8687 — ——, *The Lonely Passion of Judith Hearne*. Boston: Little, Brown & Co., 1955 (135, 249) → attaches to l. 8686 (Moore, Brian, *The Emperor of Ice-Cream*. New York: The Viki…)
  - l. 8688 — ——, *The Luck of Ginger Coffey*. Boston: Little, Brown & Co., 1960 (22) → attaches to l. 8686 (Moore, Brian, *The Emperor of Ice-Cream*. New York: The Viki…)

**l. 8690 — Moore, Marianne, *Predilections*. New York: The Viking Press, 1955 (37, 62, 63, 64, 65, 83)**

**l. 8693 — Morris, James, "The Year They Discovered America," *Venture*. August 1964 (212)**

**l. 8695 — Morris, Wright, *The Field of Vision*. New York: Harcourt, Brace & World, Inc., 1956 (17, 44, 47, 66, 84, 93)**

**l. 8697 — Mortimer, Penelope, *The Bright Prison*. New York: Harcourt, Brace & World, Inc., 1956 (91)**
  - l. 8698 — ——, *The Pumpkin Eater*. New York: McGraw-Hill Book Co., 1962 (176) → attaches to l. 8697 (Mortimer, Penelope, *The Bright Prison*. New York: Harcourt,…)

**l. 8700 — Morton, Charles W., *It Has Its Charms*. Philadelphia: J. B. Lippincott Co., 1966 (1960) (119)**

**l. 8702 — Most, Mary, "Une Créature Du Cinéma," *Cinema*, V (29)**

**l. 8705 — Mott, George Fox, *Transportation Century*. Baton Rouge: Louisiana State University Press, 1966 (217)**

**l. 8707 — Mumford, Lewis, *Art and Technics*. New York: Columbia University Press, 1952 (158, 179, 182)**
  - l. 8708 — ——, *Sticks and Stones: A Study of American Architecture and Civilization*. New York: Boni & Liveright, 1924 (73) → attaches to l. 8707 (Mumford, Lewis, *Art and Technics*. New York: Columbia Unive…)

**l. 8710 — Murdoch, Iris, *Bruno's Dream*. New York: The Viking Press, Inc., 1969 (71, 103)**
  - l. 8711 — ——, *The Nice and the Good*. New York: The Viking Press, Inc., 1968 (49) → attaches to l. 8710 (Murdoch, Iris, *Bruno's Dream*. New York: The Viking Press, …)
  - l. 8712 — ——, *An Unofficial Rose*. New York: The Viking Press, Inc., 1962 (21, 32, 36, 65) → attaches to l. 8710 (Murdoch, Iris, *Bruno's Dream*. New York: The Viking Press, …)

**l. 8714 — Murry, John Middleton, *Keats and Shakespeare*. London: Oxford University Press, 1925 (32, 82)**

**l. 8716 — Myers, L. M., *The Roots of Modern English*. Boston: Little, Brown & Co., 1966 (116)**

**l. 8718 — Nabokov, Vladimir, *Ada, or Ardor*. New York: MacGraw-Hill Book Co., 1969 (16, 57, 71)**
  - l. 8719 — ——, *Pale Fire*. New York: Lancer Books, 1966 (176) → attaches to l. 8718 (Nabokov, Vladimir, *Ada, or Ardor*. New York: MacGraw-Hill B…)
  - l. 8720 — ——, *Pnin*. New York: Atheneum Publishers, 1967 (1953) (16, 20, 43, 49, 70, 82, 98) → attaches to l. 8718 (Nabokov, Vladimir, *Ada, or Ardor*. New York: MacGraw-Hill B…)

**l. 8722 — Nelson, Donald F., "The Modulation of Laser Light," *Scientific American*, June 1968 (46)**

**l. 8724 — Nevins, Allan, and Henry Steele Commager, *A Pocket History of the United States*. New York: Pocket Books, Inc., 1951 (1942) (207, 212)**

**l. 8726 — *Newsweek*, "9.4 Miles to the Moon," June 2, 1949 (197)**

**l. 8728 — *The New Yorker*, "The Talk of the Town," July 23, 1966 (167)**

**l. 8732 — O'Brien, Tim, *The Things They Carried* (1990)**

**l. 8733 — O'Connor, Flannery, *Everything That Rises Must Converge*. New York: Farrar, Straus & Giroux, Inc., 1965 (242)**
  - l. 8734 — ——, *A Good Man Is Hard to Find*. New York: Harcourt, Brace & World, Inc., 1955 (1953) (74) → attaches to l. 8733 (O'Connor, Flannery, *Everything That Rises Must Converge*. N…)
  - l. 8735 — ——, *The Violent Bear It Away*. New York: Farrar, Straus & Cudahy, 1960 (1955) (204) → attaches to l. 8733 (O'Connor, Flannery, *Everything That Rises Must Converge*. N…)

**l. 8738 — O'Faolain, Sean, *The Vanishing Hero: Studies of the Hero in the Modern Novel*. New York: Grosset & Dunlap, Inc., 1957 (78)**
  - l. 8739 — ——, *I Remember! I Remember!* Boston: Little, Brown & Co., 1961 (1959) (101) → attaches to l. 8738 (O'Faolain, Sean, *The Vanishing Hero: Studies of the Hero in…)

**l. 8741 — Ogden, C. K., and I. A. Richards, *The Meaning of Meaning*. New York: Harcourt, Brace & World, Inc., 1956 (30)**

**l. 8744 — Ohmann, Richard, "Prolegomena to the Analysis of Prose Style," in *Essays on Language and Literature*, ed. Seymour Chatman and Samuel R. Levin. Boston: Houghton Mifflin Co., 1967 (5, 7, 8)**

**l. 8747 — Orwell, George, *Animal Farm*. New York: New American Library, Inc. (Signet Books), 1954 (1946) (42, 89, 102, 106)**
  - l. 8748 — ——, "Boys' Weeklies," *Modern Literary Criticism: Theory and Practice*, ed. Walter Sutton and Richard Foster. New York: The Odyssey Press, 1963 (183) → attaches to l. 8747 (Orwell, George, *Animal Farm*. New York: New American Librar…)
  - l. 8749 — ——, *Shooting an Elephant and Other Essays*. New York: Harcourt, Brace & World, Inc., 1950 (1945) (204) → attaches to l. 8747 (Orwell, George, *Animal Farm*. New York: New American Librar…)

**l. 8751 — Osborne, John, *Look Back in Anger*. New York: Bantam Books, Inc., 1967 (1957) (128)**

**l. 8753 — Owen, Henry, "Foreign Policy Premises," *Foreign Affairs*, July 1968 (226-227)**

**l. 8755 — Ozick, Cynthia, *Trust*. New York: New American Library, Inc., 1966 (243)**

**l. 8757 — Parker, Dorothy, *Here Lies: The Collected Stories of Dorothy Parker*. New York: The Viking Press, 1939 (1930) (19)**

**l. 8760 — Parsons, Talcott, *Sociological Theory and Modern Society*. New York: The Free Press, 1967 (54)**

**l. 8762 — Paton, Alan, *Cry, the Beloved Country*. New York: Charles Scribner's Sons, 1948 (112)**
  - l. 8763 — ——, *Too Late the Phalarope*. New York: Charles Scribner's Sons, 1953 (23, 50, 71) → attaches to l. 8762 (Paton, Alan, *Cry, the Beloved Country*. New York: Charles S…)

**l. 8765 — Pattee, Fred Lewis, *The Feminine Fifties*. New York: D. Appleton-Century Co., 1940 (121)**

**l. 8768 — Payne, Robert, *The Christian Centuries*. New York: W. W. Norton & Co., Inc., 1966 (243)**

**l. 8770 — Pepper, Clement S., "Electronics Put to Sea," *Radio Electronics*, August 1966 (169)**

**l. 8773 — Peterson, Lloyd R., "Short-Term Memory," *Scientific American*, July 1966 (165)**

**l. 8775 — Peterson, Roger Tory, *How to Know the Birds*. New York: New American Library, Inc. (Signet Books), 1963 (1949) (44)**

**l. 8779 — Plumb, Barbara, "Ceiling Unlimited," *The New York Times Magazine*, June 2, 1968 (60)**

**l. 8782 — Porter, Katherine Anne, *Flowering Judas and Other Stories*. New York: Random House (Modern Library), 1953 (1930) (45, 154)**
  - l. 8783 — ——, *Leaning Tower and Other Stories*. New York: Harcourt, Brace & World, Inc., 1944 (1934) (151) → attaches to l. 8782 (Porter, Katherine Anne, *Flowering Judas and Other Stories*.…)
  - l. 8784 — ——, *Pale Horse, Pale Rider*. New York: New American Library, Inc. (Signet Books), 1962 (1936) (58) → attaches to l. 8782 (Porter, Katherine Anne, *Flowering Judas and Other Stories*.…)

**l. 8787 — Pounds, Norman J. G., "Fissures in the Eastern European Bloc," *The Annals of the American Academy of Political and Social Science*, July 1967 (201)**

**l. 8789 — Power, Eileen, *Medieval People*, rev. ed. New York: Barnes and Noble, 1964 (1963) (209, 216)**

**l. 8791 — Powers, J. F., *Morte d'Urban*. New York: Pocket Books, Inc., 1963 (1956) (21, 74, 151, 161)**

**l. 8793 — Pratt, William, *The Fugitive Poets: Modern Southern Poetry in Perspective*. New York: E. P. Dutton & Co., 1965 (79, 229)**

**l. 8796 — Prelutsky, Burt, "At Home with Mae West," *West Magazine, Los Angeles Times*, July 14, 1968 (223)**

**l. 8798 — Priestley, J. B., *It's an Old Country*. Boston: Little, Brown & Co., 1967 (134)**
  - l. 8799 — ——, *The Shapes of Sleep*. Garden City, N. Y.: Doubleday & Co., Inc., 1962 (103) → attaches to l. 8798 (Priestley, J. B., *It's an Old Country*. Boston: Little, Bro…)

**l. 8801 — *Progressive Architecture*, "Airline Designs for Passengers," March 1966 (79)**

**l. 8803 — Provost, Gary, *100 Ways to Improve Your Writing* (1985)**

**l. 8804 — Pryce-Jones, Alan, "A Late Transplant," *Harper's*, August 1966 (91)**

**l. 8806 — Pullum, Geoffrey K., "Fear and Loathing of the English Passive," *Language and Communication*, 2014. DOI: 10.1016/j.langcom.2013.08.009**

**l. 8807 — Rahv, Philip, *The Myth and the Powerhouse*. New York: Farrar, Straus & Giroux, Inc., 1965 (182)**

**l. 8809 — Randall, Mercedes M., *Improper Bostonian: Emily Greene Balch*. New York: Twayne Publishers, 1964 (77)**

**l. 8811 — Ransom, John Crowe, ed., *The Kenyon Critics*. Cleveland: World Publishing Co., 1951 (75)**

**l. 8813 — Raphael, Frederic, *Two for the Road*. New York: Holt, Rinehart and Winston, Inc., 1967 (148)**

**l. 8815 — Read, Herbert, *English Prose Style*. New York: Pantheon Books, 1952 (1928) (61)**

**l. 8817 — Rexroth, Kenneth, "Classics Revisited—IV: *Beowulf*," *Saturday Review*, April 10, 1965 (140)**

**l. 8820 — Ridley, M. R., *Keats's Craftsmanship: A Study in Poetic Development*. Lincoln: University of Nebraska Press, 1933 (123)**

**l. 8822 — Rodwin, Lloyd, "Ciudad Guayana: A New City," *Scientific American*, September 1965 (228)**

**l. 8825 — Rosenthal, M. L., ed., *Selected Poems and Two Plays of William Butler Yeats*. New York: Macmillan Co., 1962 (1931) (97, 182)**

**l. 8827 — Rosenzweig, Saul, "The Ghost of Henry James," *Modern Criticism: Theory and Practice*, ed. Walter Sutton and Richard Foster. New York: Odyssey Press, 1963 (139)**

**l. 8830 — Roy, Ralph Lord, *Communism and the Churches*. New York: Harcourt, Brace & World, Inc., 1960 (72)**

**l. 8832 — Royce, Joseph R., *The Encapsulated Man*. Princeton, N. J.: Van Nostrand Co., 1964 (211)**

**l. 8834 — Russell, Bertrand, *Why I Am Not a Christian*. New York: Simon & Schuster, 1957 (138, 155, 184)**

**l. 8836 — Salinger, J. D., *Franny and Zooey*. New York: Bantam Books, Inc., 1961 (44, 50, 108, 191)**
  - l. 8837 — ——, *Nine Stories*. New York: New American Library, Inc. (Signet Books), 1954 (1948) (128) → attaches to l. 8836 (Salinger, J. D., *Franny and Zooey*. New York: Bantam Books,…)

**l. 8839 — Sampson, Ronald, "What Is a University?" *The Nation*, May 5, 1969 (54–55)**

**l. 8841 — Samuelson, Paul A., "On Memories," *Newsweek*, June 2, 1969 (49)**

**l. 8843 — Sanderson, Ivan, *Follow the Whale*. Boston: Little, Brown & Co., 1956 (83)**

**l. 8845 — Sapir, Edward, *Language: An Introduction to the Study of Speech*. New York: Harcourt, Brace & World, Inc., 1921 (vii, 14)**

**l. 8847 — Saroyan, William, *The Whole Voyald and Other Stories*. Boston: Little, Brown & Co., 1956 (89)**

**l. 8849 — Sartre, Jean Paul, *What Is Literature?* New York: Philosophical Library, Inc., 1949 (178)**

**l. 8851 — Schechner, Richard, "TDR Comment," *Tulane Drama Review*, Fall 1966 (180)**

**l. 8854 — Schwartz, Ruth, "Table Talk," *Prevention, the Magazine for Better Health*, April 1968 (221)**

**l. 8856 — *Sears, Roebuck & Company Catalog*, Spring through Summer 1969 (66)**

**l. 8858 — Seright, Orin D., "On Defining the Appositive," *College Composition and Communication*, May 1966 (160)**

**l. 8860 — Sewell, Elizabeth, *The Human Metaphor*. Notre Dame, Ind.: University of Notre Dame Press, 1964 (105, 157)**

**l. 8862 — Shakespeare, William, *The Tempest*. New York: New American Library, Inc. (Signet Classics), 1964 (1623) (92)**

**l. 8864 — Shapiro, Irwin I., "Radar Observation of the Planets," *Scientific American*, July 1968 (199)**

**l. 8866 — Shapiro, Karl, *In Defense of Ignorance*. New York: Random House, 1960 (1952) (180)**

**l. 8868 — Shayon, Robert Lewis, "Commercials in Black and White," *Saturday Review*, October 5, 1968 (168)**

**l. 8872 — Shute, Nevil, *Pastoral*. Cleveland: World Publishing Co., 1945 (39)**

**l. 8874 — Sillitoe, Alan, *The General*. London: W. H. Allen & Co., Ltd., 1960 (53)**

**l. 8876 — Simpson, George Gaylord, *The Meaning of Evolution*. New Haven, Conn.: Yale University Press, 1952 (1949) (61)**

**l. 8878 — Sitwell, Edith, *Taken Care Of: An Autobiography of Edith Sitwell*. New York: Atheneum Publishers, 1965 (48, 58)**

**l. 8880 — Smith, Bradford, *A Dangerous Freedom*. Philadelphia: J. B. Lippincott Co., 1954 (208)**

**l. 8883 — Snow, C. P., *The Search*. New York: New American Library, Inc. (Signet Books), 1960 (1958) (135, 240)**
  - l. 8884 — ——, *Variety of Men*. New York: Charles Scribner's Sons, 1967 (62, 84) → attaches to l. 8883 (Snow, C. P., *The Search*. New York: New American Library, I…)

**l. 8886 — Spark, Muriel, *Memento Mori*. Philadelphia: J. B. Lippincott Co., 1959 (1958) (155)**
  - l. 8887 — ——, *The Prime of Miss Jean Brodie*. New York: Delta Books, 1964 (1961) (109, 151, 157) → attaches to l. 8886 (Spark, Muriel, *Memento Mori*. Philadelphia: J. B. Lippincot…)

**l. 8890 — Spender, Stephen, "September Journal," *The Partisan Reader*, ed. William Phillips and Philip Rahv. New York: Dial Press, Inc. 1946 (104)**

**l. 8892 — Spooner, John D., *The Pheasant-lined Vest of Charlie Freedman: A Novel of Wall-street*. Boston: Little, Brown & Co., 1967 (118)**

**l. 8894 — Stein, Gertrude, *Lectures in America*. Boston: Beacon Press, 1957 (1935) (99)**
  - l. 8895 — ——, *Selected Writings of Gertrude Stein*, ed. Carl Van Vechten. New York: Random House, 1946 (111) → attaches to l. 8894 (Stein, Gertrude, *Lectures in America*. Boston: Beacon Press…)

**l. 8897 — Steinbeck, John, *The Moon Is Down*. New York: The Viking Press, 1942 (91, 112, 121, 191)**
  - l. 8898 — ——, *The Pearl*. New York: The Viking Press, 1947 (1945) (114) → attaches to l. 8897 (Steinbeck, John, *The Moon Is Down*. New York: The Viking Pr…)
  - l. 8899 — ——, *Sweet Thursday*. New York: Bantam Books, Inc., 1963 (1954) (18, 207) → attaches to l. 8897 (Steinbeck, John, *The Moon Is Down*. New York: The Viking Pr…)
  - l. 8900 — ——, *Travels with Charley*. New York: Bantam Books, Inc., 1963 (1962) (172) → attaches to l. 8897 (Steinbeck, John, *The Moon Is Down*. New York: The Viking Pr…)
  - l. 8901 — ——, *The Winter of Our Discontent*. New York: The Viking Press, 1961 (72, 89, 92, 102, 165) → attaches to l. 8897 (Steinbeck, John, *The Moon Is Down*. New York: The Viking Pr…)

**l. 8903 — Steiner, George, *Anno Domini*. New York: Atheneum Publishers, 1964 (22)**
  - l. 8904 — ——, *The Death of Tragedy*. New York: Alfred A. Knopf, Inc., 1968 (1961) (183, 215) → attaches to l. 8903 (Steiner, George, *Anno Domini*. New York: Atheneum Publisher…)
  - l. 8905 — ——, *Language and Silence*. New York: Atheneum Publishers, 1967 (77) → attaches to l. 8903 (Steiner, George, *Anno Domini*. New York: Atheneum Publisher…)

**l. 8907 — Stern, Richard, *Honey and Wax: Pleasures and Powers of Narrative*. Chicago: University of Chicago Press, 1966 (51)**

**l. 8909 — Stevenson, Robert Louis, "The Strange Case of Dr. Jekyll and Mr. Hyde," in *Fables and Other Stories*. New York: Charles Scribner's Sons, 1925 (1896) (175)**

**l. 8911 — Stewart, Janice S., *The Folk Arts of Norway*. Madison, Wis.: University of Wisconsin Press, 1953 (170)**

**l. 8913 — Stone, Wilfred, *The Cave and the Mountains: A Study of E. M. Forster*. Stanford, Calif.: Stanford University Press, 1966 (218)**

**l. 8915 — Street, John, "Here's Flowers for You," *The Countryman*, Summer 1966 (173)**

**l. 8917 — Strunk, William, Jr., *The Elements of Style***

**l. 8918 — Styron, William, *The Confessions of Nat Turner*. New York: Random House, 1967 (1966) (102)**
  - l. 8919 — ——, *Lie Down in Darkness*. Indianapolis: Bobbs-Merrill Co., 1951 (23, 90, 237, 249) → attaches to l. 8918 (Styron, William, *The Confessions of Nat Turner*. New York: …)

**l. 8921 — Thomas, Audrey Callahan, *Ten Green Bottles*. Indianapolis: Bobbs-Merrill Co., 1967 (76, 119, 208)**

**l. 8923 — Thomas, Dylan, *Adventures in the Skin Trade and Other Stories*. New York: New Directions, 1955 (81, 128)**
  - l. 8924 — ——, *The Beach of Falesá*. New York: Ballantine Books, Inc., 1968 (1963) (172) → attaches to l. 8923 (Thomas, Dylan, *Adventures in the Skin Trade and Other Stori…)
  - l. 8925 — ——, *A Prospect of the Sea*. London: J. M. Dent & Sons, 1955 (17, 138) → attaches to l. 8923 (Thomas, Dylan, *Adventures in the Skin Trade and Other Stori…)

**l. 8927 — Thomas, Norman, *Great Dissenters*. New York: W. W. Norton & Co., Inc., 1961 (117)**

**l. 8929 — Thomson, David, *England in the Nineteenth Century*. Baltimore, Md.: Penguin Books, 1963 (1950) (218)**
  - l. 8931 — ——, "Newspaperman," *The New Yorker*, January 5, 1952 (164) → attaches to l. 8929 (Thomson, David, *England in the Nineteenth Century*. Baltimo…) ⚠ ORPHAN (see above)
  - l. 8932 — ——, *The Wonderful O*. New York: Simon & Schuster, 1957 (148, 237) → attaches to l. 8929 (Thomson, David, *England in the Nineteenth Century*. Baltimo…) ⚠ ORPHAN (see above)

**l. 8934 — Tillich, Paul, *The Courage to Be*. New Haven, Conn.: Yale University Press, 1967 (1952) (180)**
  - l. 8935 — ——, *On the Boundary*. New York: Charles Scribner's Sons, 1966 (194) → attaches to l. 8934 (Tillich, Paul, *The Courage to Be*. New Haven, Conn.: Yale U…)

**l. 8937 — *Time*, ". . . And Now a Word About Commercials," July 12, 1968 (222)**
  - l. 8938 — ——, "Cinema," August 2, 1968 (118) → attaches to l. 8937 (*Time*, ". . . And Now a Word About Commercials," July 12, 1…)
  - l. 8939 — ——, "Nixon's First Six Months," July 18, 1969 (71) → attaches to l. 8937 (*Time*, ". . . And Now a Word About Commercials," July 12, 1…)
  - l. 8940 — ——, September 2, 1966 (139) → attaches to l. 8937 (*Time*, ". . . And Now a Word About Commercials," July 12, 1…)
  - l. 8941 — ——, February 3, 1967 (240) → attaches to l. 8937 (*Time*, ". . . And Now a Word About Commercials," July 12, 1…)

**l. 8943 — Tindall, William York, "The Duty of Marlow," in *Conrad's "Heart of Darkness" and the Critics*, ed. Bruce Harkness. San Francisco: Wadsworth Publishing Co., Inc., 1960 (184)**

**l. 8945 — Todd, Carl David, "The Poor Man's Digital Voltmeter," *Radio-Electronics*, August 1966 (168)**

**l. 8947 — Tolkien, J. R. R., *The Hobbit*. New York: Ballantine Books, Inc., 1966 (1937) (26, 131, 163)**

**l. 8949 — Toynbee, Philip, *Prothalamium*. Garden City, N. Y.: Doubleday & Co., Inc., 1947 (84, 138)**

**l. 8951 — Trilling, Diana, *Claremont Essays*. New York: Harcourt, Brace & World, Inc., 1964 (1943) (146, 180)**

**l. 8953 — Trilling, Lionel, *The Middle of the Journey*. New York: The Viking Press, 1947 (136)**

**l. 8955 — Turner, Arlin, "Introduction," *The Blithedale Romance* by Nathaniel Hawthorne. New York: W. W. Norton & Co., Inc., 1958 (230)**

**l. 8957 — Tutt, Ralph, "Family Plots," *Sewanee Review*, Summer 1966 (88)**

**l. 8959 — Tuve, Rosamund, *Allegorical Imagery*. Princeton, N. J.: Princeton University Press, 1965 (177)**

**l. 8961 — Tyler, Parker, *The Films of Greta Garbo*. New York: The Citadel Press, 1963 (182)**

**l. 8965 — U. S. Selective Service System Form 223, "Order to Report for Armed Forces Physical Examination" (200)**

**l. 8967 — Untermeyer, Louis, *Lives of the Poets*. New York: Simon & Schuster, 1963 (1959) (165, 166, 169)**

**l. 8969 — Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, Inc., 1965 (18, 94, 150, 218)**
  - l. 8970 — ——, *The Centaur*. Greenwich, Conn.: Fawcett Publications, Inc., 1964 (1962) (45, 152) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)
  - l. 8971 — ——, *Couples*. New York: Alfred A. Knopf, Inc., 1968 (242) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)
  - l. 8972 — ——, *Of the Farm*. New York: Alfred A. Knopf, Inc., 1965 (74) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)
  - l. 8973 — ——, *Olinger Stories*. New York: Vintage Books, Inc., 1964 (1954) (22, 72, 249) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)
  - l. 8974 — ——, *The Poorhouse Fair*. Greenwich, Conn.: Fawcett Publications, Inc., 1958 (73) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)
  - l. 8975 — ——, *Rabbit, Run*. Greenwich, Conn.: Fawcett Publications, Inc., 1967 (1960) (93, 138, 154, 239, 250) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)
  - l. 8976 — ——, *The Same Door*. New York: Alfred A. Knopf, Inc., 1959 (118) → attaches to l. 8969 (Updike, John, *Assorted Prose*. New York: Alfred A. Knopf, I…)

**l. 8978 — Usher, Abbott Payson, "Foreword," *History of the Gear-Cutting Machine: A Historical Study in Geometry and Machines* by Robert S. Woodbury. Cambridge, Mass.: Technology Press, M. I. T., 1958 (95)**

**l. 8980 — Van Deusen, Glyndon G., *William Henry Seward*. New York: Oxford University Press, 1967 (229)**

**l. 8982 — Van Doren, Mark, *Collected Stories*, Vols. 1 & 3, New York: Hill & Wang, Inc., 1962 & 1968 (21, 82, 135)**

**l. 8984 — Van Ghent, Dorothy, *The English Novel: Form and Function*. New York: Harper & Row, Publishers, Inc., 1967 (1963) (177, 184, 203, 240)**

**l. 8986 — Vidal, Gore, *Washington, D. C.* Boston: Little, Brown & Co., 1967 (35)**

**l. 8989 — Waggoner, Hyatt H., "Art and Belief," *Hawthorne Centenary Essays*, ed. Roy Harvey Pearce. Columbus: Ohio State University Press, 1964 (230)**

**l. 8991 — Wagoner, David, *The Escape Artist*. New York: Farrar, Straus & Giroux, Inc., 1965 (103)**

**l. 8993 — Wain, John, *Death of the Hind Legs and Other Stories*. New York: The Viking Press, 1966 (1963) (21, 71)**
  - l. 8994 — ——, *A Travelling Woman*. New York: St. Martins Press, Inc., 1959 (47, 83) → attaches to l. 8993 (Wain, John, *Death of the Hind Legs and Other Stories*. New …)

**l. 8997 — Wallant, Edward Lewis, *The Pawnbroker*. New York: Harcourt, Brace & World, Inc., 1961 (210)**

**l. 8999 — Walser, Richard, *Thomas Wolfe*. New York: Barnes & Noble, 1961 (216)**

**l. 9001 — Warren, Austin, *Richard Crashaw, A Study in Baroque Sensibility*. Ann Arbor: University of Michigan Press, 1957 (1939) (22)**

**l. 9003 — Warren, Robert Penn, *All the King's Men*. New York: Bantam Books, Inc., 1959 (93)**
  - l. 9004 — ——, *The Cave*. New York: Random House, 1959 (156) → attaches to l. 9003 (Warren, Robert Penn, *All the King's Men*. New York: Bantam …)
  - l. 9005 — ——, *Flood*. New York: Random House, 1964 (21, 25, 134, 137) → attaches to l. 9003 (Warren, Robert Penn, *All the King's Men*. New York: Bantam …)
  - l. 9006 — ——, "Pure and Impure Poetry," *Selected Essays*. New York: Random House, 1958 (1935) (51) → attaches to l. 9003 (Warren, Robert Penn, *All the King's Men*. New York: Bantam …)
  - l. 9007 — ——, *Wilderness*. New York: Random House, 1961 (205) → attaches to l. 9003 (Warren, Robert Penn, *All the King's Men*. New York: Bantam …)
  - l. 9009 — ———, *World Enough and Time*. New York: Random House, 1950 (109) → attaches to l. 9003 (Warren, Robert Penn, *All the King's Men*. New York: Bantam …)

**l. 9012 — Watkins, W. B. C., *Perilous Balance*. Princeton, N. J.: Princeton University Press, 1939 (140)**

**l. 9015 — Waugh, Evelyn, *The End of the Battle*. Boston: Little, Brown & Co., 1961 (101, 103)**
  - l. 9016 — ——, *A Little Learning: An Autobiography*. Boston: Little, Brown & Co., 1964 (20, 26, 62, 72, 130) → attaches to l. 9015 (Waugh, Evelyn, *The End of the Battle*. Boston: Little, Brow…)
  - l. 9017 — ——, *The Loved One*. New York: Dell Publishing Co., Inc., 1958 (1948) (83, 192) → attaches to l. 9015 (Waugh, Evelyn, *The End of the Battle*. Boston: Little, Brow…)

**l. 9019 — *The Way Things Work, An Illustrated Encyclopedia of Technology*. New York: Simon & Schuster, 1967 (43)**

**l. 9021 — Wells, Evelyn Kendrick, *The Ballad Tree*. New York: Ronald Press Co., 1950 (164)**

**l. 9024 — West, Rebecca, *The Birds Fall Down*. New York: The Viking Press, 1966 (37)**

**l. 9026 — Whall, Hugh D., "A House Is Not a Hot Rod," *Sports Illustrated*, July 28, 1969 (170)**

**l. 9028 — Wharton, Edith, *The Age of Innocence*. New York: Grosset & Dunlap, Inc., 1920 (109)**

**l. 9031 — White, E. B., *The Points of My Compass*. New York: Harper & Row, Publishers, Inc., 1962 (1954) (22)**
  - l. 9032 — ——, *The Second Tree from the Corner*. New York: Harper & Brothers, Publishers, 1956 (194) → attaches to l. 9031 (White, E. B., *The Points of My Compass*. New York: Harper &…)

**l. 9034 — White, T. H., *Mistress Masham's Repose*. New York: G. P. Putnam's Sons, 1946 (27, 138)**
  - l. 9035 — ——, *The Once and Future King*. New York: Dell Publishing Co., Inc., 1960 (1939) (172, 173) → attaches to l. 9034 (White, T. H., *Mistress Masham's Repose*. New York: G. P. Pu…)

**l. 9037 — Whitehall, Harold, *Structural Essentials of English*. New York: Harcourt, Brace & World, Inc., 1951 (88-90)**

**l. 9039 — Wiener, Norbert, *The Human Use of Human Beings: Cybernetics and Society*, 2d ed. Garden City, N. Y.: Doubleday & Co., Inc., 1954 (158)**
  - l. 9041 — ——, *The Eighth Day*. New York: Harper & Row, Publishers, Inc., 1967 (203, 232) → attaches to l. 9039 (Wiener, Norbert, *The Human Use of Human Beings: Cybernetics…) ⚠ ORPHAN (see above)

**l. 9043 — Wiley, Marcia, "Special Report: New England Yachting: The Vineyard," *Yachting*, July 1966 (170)**

**l. 9045 — Williams, Kathleen, *Spenser's World of Glass*. Berkeley: University of California Press, 1966 (102, 192)**

**l. 9047 — Williams, Tennessee, *The Roman Spring of Mrs. Stone*. New York: New Directions, 1950 (20)**

**l. 9049 — Williams, William Appleman, *The Contours of American History*. Chicago: Quadrangle Press, 1966 (1961) (223)**

**l. 9051 — Williams, William Carlos, *Selected Essays*. New York: Random House, 1954 (108)**

**l. 9053 — Wilson, Angus, *A Bit Off the Map and Other Stories*. New York: The Viking Press, 1957 (94)**
  - l. 9054 — ——, "The Heroes and Heroines of Dickens," *Dickens and the Twentieth Century*, ed. John Gross and Gabriel Pearson. Toronto: University of Toronto Press, 1962 (61) → attaches to l. 9053 (Wilson, Angus, *A Bit Off the Map and Other Stories*. New Yo…)
  - l. 9056 — ———, *The Middle Age of Mrs. Eliot*. New York: The Viking Press, 1959 (101) → attaches to l. 9053 (Wilson, Angus, *A Bit Off the Map and Other Stories*. New Yo…)
  - l. 9057 — ——, *No Laughing Matter*. New York: The Viking Press, 1967 (39, 134) → attaches to l. 9053 (Wilson, Angus, *A Bit Off the Map and Other Stories*. New Yo…)
  - l. 9058 — ——, *The Wild Garden or Speaking of Writing*. Berkeley, Calif.: University of California Press, 1963 (80) → attaches to l. 9053 (Wilson, Angus, *A Bit Off the Map and Other Stories*. New Yo…)

**l. 9060 — Wilson, Edmund, *Memoirs of Hecate County*. New York: L. C. Page & Co., 1959 (19, 135)**
  - l. 9061 — ——, *O Canada: An American's Notes on Canadian Culture*. New York: Farrar, Straus & Giroux, Inc., 1965 (205, 209–210) → attaches to l. 9060 (Wilson, Edmund, *Memoirs of Hecate County*. New York: L. C. …)
  - l. 9062 — ——, *Patriotic Gore: Studies in the Literature of the American Civil War*. New York: Oxford University Press, 1962 (51, 75) → attaches to l. 9060 (Wilson, Edmund, *Memoirs of Hecate County*. New York: L. C. …)

**l. 9065 — Wilson, Wilbor O., "Poultry Production," *Scientific American*, July 1966 (160)**
  - l. 9067 — ——, *The Prose Style of Samuel Johnson*. New Haven, Conn.: Yale University Press, 1941 (5) → attaches to l. 9065 (Wilson, Wilbor O., "Poultry Production," *Scientific America…) ⚠ ORPHAN (see above)
  - l. 9068 — ——, *The Verbal Icon: Studies in the Meaning of Poetry*. Lexington, Ky.: University of Kentucky Press, 1954 (235) → attaches to l. 9065 (Wilson, Wilbor O., "Poultry Production," *Scientific America…) ⚠ ORPHAN (see above)

**l. 9070 — Wolfe, Thomas, *Look Homeward Angel*. New York: Charles Scribner's Sons, 1969 (1929) (156, 225–226 237, 250)**
  - l. 9071 — ——, *You Can't Go Home Again*. New York: Harper & Brothers, Publishers, 1940 (92, 105) → attaches to l. 9070 (Wolfe, Thomas, *Look Homeward Angel*. New York: Charles Scri…)

**l. 9073 — Wolfe, Tom, *The Kandy-Kolored Tangerine-Flake Streamline Baby*. New York: Farrar, Straus & Giroux, Inc., 1966 (1963) (238, 248)**

**l. 9075 — Woodcock, George, *The Crystal Spirit: A Study of George Orwell*. Boston: Little, Brown & Co., 1966 (193)**

**l. 9077 — Woodhouse, C. M., "Introduction," *Animal Farm* by George Orwell. New York: New American Library, Inc. (Signet Books), 1946 (82)**

**l. 9079 — Woodman, Jim, *Air Travel Bargains*. New York: Simon & Schuster, Inc., 1968 (67)**

**l. 9081 — Woollcott, Alexander, *Long, Long Ago*. New York: The Viking Press, 1943 (196)**

**l. 9083 — Woolf, Leonard, *Downhill All the Way: An Autobiography of the Years 1919–1939*. London: Hogarth Press, 1967 (118)**

**l. 9085 — Woolf, Virginia, *Mrs. Dalloway*. New York: Harcourt, Brace & World, Inc., 1953 (1925) (84)**
  - l. 9086 — ——, *To the Lighthouse*. New York: Harcourt, Brace & World, Inc., 1955 (1927) (185, 239, 243) → attaches to l. 9085 (Woolf, Virginia, *Mrs. Dalloway*. New York: Harcourt, Brace …)

**l. 9088 — Wright, Frank Lloyd, *Frank Lloyd Wright: Writings and Buildings*, ed. E. Kaufmann and B. Raeburn. New York: Meridian Books, 1960 (144, 183)**

**l. 9090 — Wright, Richard, *Savage Holiday*. New York: Avon Library, 1954 (120, 244)**

**l. 9093 — Wylie, Philip, *The Answer*. New York: Holt, Rinehart and Winston, Inc., 1956 (19, 71)**

**l. 9097 — Zinsser, William K., *The City Dwellers*. New York: Harper & Row, Publishers, Inc., 1962 (1959) (60)**