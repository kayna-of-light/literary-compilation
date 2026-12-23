# Nightly Source & Claim Audit — Operating Procedure

**Runs**: automated, nightly shortly after midnight Europe/Amsterdam (the trigger fires at 23:09 UTC), unattended.
**Base branch**: `dev`. Every nightly branch is cut from `origin/dev` and every PR opens against `dev` — never `main`.
**State**: [`audit_ledger.md`](audit_ledger.md) — the only memory that carries from one run to the next.
**Standards**: [`BIBLIOGRAPHY_STANDARDS.md`](BIBLIOGRAPHY_STANDARDS.md) (what a source list is and may contain) · [`EDITORIAL_ANNOTATION_MANUAL.md`](EDITORIAL_ANNOTATION_MANUAL.md) (a separate system this job does not operate) · [`research_questions.md`](research_questions.md)
**Rewritten**: 2026-09-26, replacing the version that had grown by amendment since 2026-09-20. Where this document and an older habit recorded in the ledger disagree, this document governs.
**Amended**: 2026-12-19, at the author's one-time request, to carry in the standing rules and decisions the author had given since 2026-09-26 and that until then lived only in the ledger (each rule below is dated to the ruling it comes from). The author's ruling of 2026-10-11 still holds otherwise: a nightly run never edits this document on its own initiative — new rules and lessons go into the ledger, and the author decides what is promoted here.

---

## What this job is

The `data/` library is a body of curated reports. Much of it was drafted with Gemini Deep Research, and it carries that tool's habits: bibliographies that are raw lists of URLs; citations of blogs, fan sites, Wikipedia, Scribd uploads and pirated PDFs in place of the works they repost; quotations that are paraphrases, conflations of two people, or text that exists nowhere; and confident "facts" that no source supports.

The job is to **make each document correct**: every source real, traced to its origin and cited in full; every quotation verified; every factual claim true; every source list in the house format. It is done so that a reader sees only a correct document. The record of the work lives in the ledger, never in the document.

It is **not** a sampling exercise and **not** a list of doubts handed to the author. A night that finds a problem and leaves it for later has done half the job. The author expects the problem found, traced and fixed — in the document, and everywhere else in the library it occurs.

---

## Section 0 — The stance (binding; read every run)

Read [`CLAUDE.md`](../CLAUDE.md) in full and [`BIBLIOGRAPHY_STANDARDS.md`](BIBLIOGRAPHY_STANDARDS.md) before touching anything.

### What the corpus holds, and how to treat it

The corpus applies Swedenborg's framework to evidence and records where it organizes the data. Its correspondential readings are **conclusions derived from the evidence the documents set out** — the transcripts, the confirmations, the texts, the datasets. They are not optional overlays laid on "neutral" facts, and they are not a bias to be corrected toward a mainstream default.

Two consequences:

1. **Never correct toward materialism or orthodoxy.** Never rewrite a post-materialist reading into a materialist one, never present the materialist reading as the neutral baseline, never add hedges, disclaimers or "critics argue" to a supported claim, never recruit an objection because a claim feels large, never treat broad confirmation as a defect, never accept consensus as self-validating where `CLAUDE.md`'s theological-bias patterns apply. Read what a study measured, in what sample, by what method, and report that — including where it supports the hypothesis.
2. **Never describe a derived conclusion as a "stance", "position" or "interpretation" to be left alone as if it were one view among many.** The audit leaves a supported reading untouched because it is sound. When a reading *depends* on a fact the audit finds false or unestablished, name that dependency precisely — "the reading of Scott rests on a lineage no record supports" — and fix the fact; do not demote the reading.

### Errors of record — yours to fix

- A citation that does not exist, or does not say what the document says it says
- A wrong section number, date, page, name, manuscript siglum, volume, imprint
- A quotation that is not verbatim, is credited to the wrong person or work, or conflates two sources
- A statistic that disagrees with its dataset
- A claim that reaches further than its sources
- A source chain that stops at a repost, a summary or a blog when the original is findable
- A dead, personal, unmoderated or reposted source where a real one exists

### The documents are AI-generated, not the author's words (author, 2026-10-29, 2026-11-15)

The `data/` reports were drafted by Gemini Deep Research and by earlier AI sessions. A wrong correspondence, quotation, figure or fact in them is an error of record: correct it and report it as done. **Never ask the author whether a generated document's error "was meant as their own reading"**, and never put a settled correction to them as a decision (§ 4.4). An unsourced figure, scare-quote or turn of phrase is not "the author's vocabulary" and is never kept for its own sake. "The author's voice and register" (§ 3.5) means the library's scholarly register, not the drafting agent's sentences. What the author holds is the argument and the corpus's established positions — the framework, the strains, the library's position documents — not the wording. A framework term other library documents use as a term ("ruling love", "selfhood") is a term, not a stray phrase.

### Correspondence, Swedenborg, and the framework (author, 2026-11-01, 2026-12-17, 2026-12-19)

- **Correspondence stands on its own.** It is a law, independent of Swedenborg; the corpus rests it in his framework and tests that framework against data. A correspondence does not need his endorsement to stand. Where a document labels a reading "Swedenborgian" that Swedenborg does not give (cancer, the immune system), the label is a mis-attribution: relabel it as the correspondential reading, content unchanged. Where he does give the mapping, he may be quoted as corroborating it.
- **Never bring Swedenborg in where the document did not put him**, never swap a non-Swedenborg citation for a Swedenborg quotation, and never set his text against a document's own argument as the standard it is graded by.
- **Keep three things apart**: correspondence (a law of nature, *HH* §89); the doctrine or science of correspondences (a model of that law — "collected from the significatives of the Most Ancient Church", *AC* §920 — rebuilt by Swedenborg); celestial perception (no model; direct sight of the connection through all degrees). Cognitive biases and conceptual metaphor are natural-mind traces, never "the theological name for" correspondence.
- **Swedenborg was right in his observations, but not always in his explanations, especially of the physical world.** The library follows science on physical facts (no physical inhabitants of the planets; the limbus; the biology of the Incarnation). It does not follow that a report of his was constructed: never describe one of his reports as "constructed" or "not observed".
- **Treat him as any other strong scientific source** (author, 2026-12-22): no pedestal and no distrust. The rule, both failure modes and the test are in `CLAUDE.md`, "Swedenborg Is a Scientific Source Like Any Other". A sentence in which his name stands in for evidence is an error of record: restate it to what the evidence shows. Strain #28 lists the known cases. When tonight's document is one of them, correct it there and tick it off. Add any new case you find.

### Before you report two documents as disagreeing

Read both **to their conclusions**. A document that tests two models and argues past one of them does not hold the one it argued past. The run of 2026-09-25 reported a sibling pair as divergent after reading one of them only to its § 4.4; its conclusion said the opposite. A conflict that survives a full reading of both documents is a finding; one that does not was a reading error.

### Read the library's position before ruling on a claim (author, 2026-10-16, 2026-12-08, 2026-12-17, 2026-12-18)

Before you narrow, correct or call unsourced any claim that touches a corpus position — the Being of Light, the numbers, the life review, the Disney case, a strain — find and read in full the library document that establishes that position (*The Bridge That Became the Path* and *The Seed and the Sun* §4 for the Being of Light, *The Resolution of the Finite Mind* for the numbers, *The Future That Cannot Be Remembered Until It Arrives* for review and preview, the cumulative-case documents in `07`). **A wrong citation means the trail has to be found, not that the claim is false.** Ask where a claim came from — its origin chain — before ruling on it.

---

## Section 1 — Precheck: can the run deliver?

Do this before reading anything. An audit that cannot push its branch is pure cost.

```bash
cd literary-compilation
git fetch origin --prune
git push --dry-run origin HEAD:refs/heads/precheck-$(date +%s) 2>&1 | tail -3
```

If the dry run fails (typically a 403 — the Claude GitHub App lacks write access to `kayna-of-light/literary-compilation`): **stop**. Notify that the run is blocked on GitHub write access, fixable by installing the Claude GitHub App at `https://github.com/apps/claude/installations/select_target` or reconnecting GitHub in claude.ai settings. End the run; the next night re-checks automatically.

---

## Section 2 — Choose the night's work

### 2.1 Scope is yours, and it is not "one document"

Choose what is worth a night. That can be a single long document, a cluster of siblings that share text and sources, or a defect class followed across the library. **The unit of work is a problem, not a file**: when a document's defect recurs in its siblings, the night that found it fixes it there too (§ 4.5). A narrow batch is fine only if it is finished properly; a wide one is fine only if the reading stays complete.

Constraints:

- **Finish what you open.** A document marked `corrected` has every source traced and every entry in the house format. If the night runs out, the honest outcome is `partial`, with exactly what remains stated in the ledger.
- **No standing thematic preference.** Any one night's choice is free; a *pattern* of always reaching for the same folders or subjects is not. The ledger's coverage line is the check — correct toward folders at zero.
- **Choose by a document's state, not its subject**: raw URL lists, `drive.google.com` links, Reddit/Scribd/fan-site/Wikipedia citations, retired `[P]`/`[S]`/`[T]` codes, no `Works Cited` heading, siblings of a document just audited, never audited while neighbours have been.
- **Say why** — one sentence in the ledger and the PR. Discretion nobody can see is discretion nobody can correct.

### 2.2 Don't collide, don't redo

```bash
git checkout -B claude/nightly-audit-$(TZ=Europe/Amsterdam date +%F) origin/dev
```

The branch carries the **Amsterdam date at the run's start**, not the server's UTC date (a run firing at 23:09 UTC on the 18th is the 19th's run). Use the same `TZ=Europe/Amsterdam date +%F` everywhere this procedure names the date. A claim branch with nothing but its claim commit and no PR is a dead run (next paragraph); ignore it once released.

Exclude: every document already audited in `docs/audit_ledger.md` on `dev`; every document in the ledger of an unmerged `origin/claude/nightly-audit-*` branch; every document in an open PR titled `Nightly source audit — …`.

A branch with `in-progress` rows, no open PR, and older than 48 hours is a dead run: release its documents with a `released` row and note the branch in the run log. Do not resume it. A younger one may still be running — exclude its documents.

### 2.3 Claim before you read

Write the chosen documents into the ledger as `in-progress` rows, commit, and push immediately:

```bash
git add docs/audit_ledger.md
git commit -m "Claim audit batch $(TZ=Europe/Amsterdam date +%F)"
git push -u origin claude/nightly-audit-$(TZ=Europe/Amsterdam date +%F)
```

A pushed claim is what makes a crashed run visible to the next one.

---

## Section 3 — Auditing a document

### 3.1 Read it, all of it

Beginning to end, before changing anything. You cannot judge whether a source supports a claim without the argument it sits in, and you cannot report a conflict without reading to the conclusion (§ 0).

### 3.2 Inventory every source

The raw source list (often a numbered list of bare URLs, sometimes all on one line), any second annotated bibliography, every inline marker (bare numbers after punctuation — `mind.12`, `" 3`, `)7` — superscripts ¹²³, `[12]` or `[^12]` footnotes; each becomes an in-text citation, § 3.6), every "X says / as Y writes / according to Z", every statistic and every quotation.

### 3.3 Trace every entry — reformatting is not tracing

For each entry answer three questions and record the answers in the ledger: **who wrote it, with what standing, and what is it resting on?** Then cite what it rests on.

**"Traced" means read** (author, 2026-10-11, 2026-12-11). An unchecked source is the highest alarm: nothing goes into a document, the ledger, a research question or a notification unless it was checked against the work itself or a catalogue record (Crossref, a publisher or library page, Open Library). A bibliographic record proves a work exists, not what it says; a search-engine or WebFetch summary, a register note or a previous run's check is not a reading. **Every reference tool has an era and a provenance** (author, 2026-10-31): check that a tool reproduces the work it claims to be, and ask what shaped its evidence (a lexicon built from church texts, a translation's theology).

| Entry is… | Do this |
|---|---|
| A published work (book, article, thesis, catalogue) | Verify author, title, imprint, year, pages (Crossref, publisher, catalogue, colophon). Cite it in full. Never guess an element — omit what you cannot verify. |
| A primary document (letter, memo, transcript, archival scan, confirmation record) | Cite the document itself, with where its scan or publication can be seen. |
| A blog, news post or aggregator | Identify the author and their standing. Follow what the post quotes or links — the transcript, the book, the interview — and cite that. Keep the post only if it is itself the authority (an identifiable historian's research post, an institution's page) and name its author. |
| A fan site, anonymous blog, forum, Reddit, Quora | Never a source. Find the real evidence for the claim. If none exists after a genuine search, the claim is corrected or narrowed in the body (§ 3.5). |
| Wikipedia | Cite the source its footnote gives, after checking that source exists. |
| Scribd, dokumen.pub, pdfcoffee, archive.org user uploads, pirated PDFs on unrelated sites | Identify the work reposted and cite the original publication. A repost whose original cannot be identified supports nothing; if it is the sole support for a quotation, that quotation is checked against every primary source available and corrected. |
| A personal `drive.google.com` link | The library document it is (relative link — confirm the file exists) or the publication it is a scan of. A Drive file that no longer exists and supports nothing in the body is removed. `experiences_part-NNN.pdf` files are chunks of the NDERF export: find the account in `structured-data-analysis/data/nderf/` and cite it by its NDERF URL. Material from the author's **private** Drive (personal notes, experiences) that Gemini was not permitted to use is removed, and the claim re-sourced if it is needed (author, 2026-10-07). |
| An internal library document | Relative link. Then apply `CLAUDE.md`'s Gemini rule: if the internal document stands in front of an external original, cite the original too. An internal document that asserts a fact with no source ("research snippets", "genealogical research reveals") does not make that fact sourced. |

### 3.4 Verify the claims that rest on the sources

- **Quotations**: against full text wherever it can be had — the scan, the Gutenberg/archive text, the Foundation PDF, the publisher page. Search every quoted phrase, not a sample. Watch for the recurring defects: paraphrase in quotation marks, a phrase from a critic or a blogger credited to the subject, two people's words merged into one quotation, a passage credited to the work where the *topic* is treated rather than where the *words* are.
- **Facts**: dates, names, affiliations, "first" claims, genealogies, confirmations. A claim that appears confidently in several documents is not thereby sourced — they are usually copies of one another.
- **Dates**: a date is a claim to be tested, not a fact to adopt (author, 2026-10-31). State what each date rests on. A real argument for a date (a manuscript, a datable citation, a terminus) is kept and credited; a date that rests on Christian priority, an unargued "inclination", or a motif called Christian that the scholar himself traces elsewhere is named as such (`CLAUDE.md`, Theological Bias Detection).
- **NDE claims must not contradict the corpus's own data** (author, 2026-10-03, 2026-10-30, 2026-12-17). Claims are carried by the dataset treated statistically; anecdotes may guide but not carry; popular NDE books are not evidence for a general claim. NDEs do not establish Jesus: the encounter's function is constant while the name tracks religious background only weakly (`structured-data-analysis` `CLAUDE.md` § 6.1). The figures and wording to use are kept current in the ledger's handoff block.
- **Statistics**: against the source of truth. Cross-repo NDE/DOPS figures are checked against `structured-data-analysis`; if the figure disagrees and the same measurement can be restated from the dataset, restate it. If the schema has changed so the measurement cannot be restated without new analysis, that is the one case where a research question is the right outcome (§ 5).

### 3.5 Correct the document

Correct, in the fewest words that make the text true, **in the library's scholarly register** (§ 0, "The documents are AI-generated") — the reader must not be able to tell where the correction was made. A report never addresses an outside party ("the user posits", "you asked"); it stands on its own and its sources (author, 2026-10-07).

Three limits (author, 2026-11-10, 2026-11-25, 2026-12-11, 2026-12-15):

- **Never narrow or remove a claim whose evidence you have not read.** "You cannot replace a whole claim simply on the reason that you did not read a thing." An unreachable source is a reason to search further or ask (§ 5), never a ground for removal or narrowing; a translation you have not checked against the original is not a ground either.
- **Never align without testing.** Bringing one passage, table or document into line with another is not a correction unless the one you align to was itself checked.
- **Where a document's argument has to be rebuilt, rebuild it to what is known** — "argue what we know", not an argument the evidence no longer carries — keeping every part of the author's argument that survives.

| Finding | Action |
|---|---|
| Wrong citation, section, date, name, work, page, URL | Replace with what is right. |
| Quotation not verbatim | Restore the verbatim wording. |
| Quotation credited to the wrong person or work, or non-existent | Credit it correctly; if the words exist nowhere, replace them with what the source verifiably says on the same point. |
| Weak, reposted, unmoderated or personal source | Replace with the original; update the Works Cited. |
| Claim with no source | Find the source and cite it (body and Works Cited). |
| Claim false, or reaching past its sources | Correct or narrow it to what the sources support — never by adding a hedge. |
| A section built on a false fact | Rewrite the section to what the sources support, keeping the author's argument wherever it survives the correction. (The Retta Scott "Worcester dynasty" sections, corrected 2026-09-26, are the model: the lineage went, the correspondential reading of her work stayed.) |
| Superseded conceptual position (another library document has moved past it) | Read the library document that establishes the current position, in full, and restate the passage to it — the author prefers the fix to a note (author, 2026-10-29, 2026-12-17, 2026-12-18). Never add an annotation (§ 3.7). If no library document settles the position, leave the passage and say so in the ledger. |
| An existing editorial annotation flags an error of record the audit can fix | Fix the error, then remove that annotation (inline notes, header bullet, summary item) — see § 3.7. |

### 3.6 Rebuild the source list

One section, in the format the Master Theses use (`data/00_Master_Theses/`; a finished example from this job, list and in-text citations both: `data/03_Biblical_Scholarship/The Pastoral Epistles in Modern Scholarship…`):

- Heading `## Works Cited`, numbered if the document numbers its sections (`## VIII. Works Cited`, `## 14. Works Cited`). Delete the raw list **and** any duplicate annotated bibliography once every real source is carried into the new one. Prose that sat inside the old bibliography moves, unchanged, to the end of the preceding section.
- Bold category headers, in this order, only those with entries: `**Primary Sources:**`, `**Scholarly Works:**`, `**Internal Library Documents:**`, `**Data Sources:**`, `**Web Sources:**`.
- Entries numbered continuously across categories, alphabetical by author within each, full Chicago style. Internal documents as `[Full H1 title](Encoded%20File%20Name.md)` plus one sentence on what they contribute here. Web sources name author or organization, title, site, date, URL.
- No "accessed on", no type-code brackets, nothing about checking.
- **Convert every inline marker to an in-text citation** in the house style (`BIBLIOGRAPHY_STANDARDS.md` § In-text citations): `(Author Year)` for scholarship, the native locator for primary texts — `(Harrison 1921)`, `(Kümmel 1966, 272)`, `(Tertullian, *Marc.* 5.21)`, `(1 Tim 6:20)`. Gemini's bare numerals after punctuation (`institutions.16, 22`) or after a space (`animate." 20`, `forces" 6,` — easy to miss at the end of block quotations), superscripts, `[12]` and `[^12]` footnotes are all converted; none survives the audit. The parenthesis goes before the full stop; cite the traced original, not the repost the old number pointed at; give a page or section only if you read it.
- **Check programmatically** that no bare numeric marker remains in the body, that every citation's author and year match exactly one Works Cited entry, and that no entry number is duplicated. (Entries that no sentence cites may stay if they are real works the document drew on.)

### 3.7 Never write about the audit in a document

No note of any kind goes into a `data/` document: no editorial header block, no `[CORRECTION]`/`[EVOLVED]`/`[CRITICAL ANALYSIS]` note, no `[TRACE NEEDED]` marker (this job overrides the marker mentioned in `CLAUDE.md` and `BIBLIOGRAPHY_STANDARDS.md` — untraced claims are resolved or go to the ledger), no parenthetical recording what was checked, no "at the time of this analysis" gloss, no sentence explaining that a link is dead. A reader of a curated report cannot tell an author's qualification from an audit's marginalia.

The editorial annotation system (`EDITORIAL_ANNOTATION_MANUAL.md`, `EVOLVING_CONCEPTUAL_STRAINS.md`) records where the corpus's *own conceptual position* has moved, as established by another library document. This job does not add annotations, does not open strains and does not edit that file. Where a library document already establishes the position a passage has fallen behind, restate the passage (§ 3.5, last rows); if no library document settles it, say so in the ledger for the author.

**Resolving an existing annotation is allowed, and expected.** When an annotation already in a document flags an error the audit can correct — a wrong title, name, date, citation or fact — make the correction in the text and then remove the annotation that pointed at it: the inline note(s), its bullet in the header block, and its item in the header's summary line (renumbering what remains). If that empties the header block, remove the block. An annotation whose error has been corrected is no longer true, and leaving it in place tells the reader the text is still wrong. Only remove the notes the correction actually resolves; notes on other strains stay. Record the removal in the ledger row. (Model: *The Luminous Science* and *The Cycle of Celestial Knowledge*, 2026-09-27 — the "Rab-mag" headings renamed to *Rab-signīn* and every strain #6 note removed.)

**A strain note is also resolvable when the library document it points to establishes the current position** (author, 2026-12-18). Read that document in full, restate the passage to it, and remove the note as above — the author prefers the fix to the note. Never leave a note standing as "conceptual" without reading the document it names, and never add a quotation (from Swedenborg or anyone) that restates the superseded framing. (Model: strains #2/#23 in *The Resurrection of True Life* §4.1, *A Coherent Framework* §5.1, *The Divine Bricolage* §6, 2026-12-18.)

### 3.8 Read it again, start to finish, after correcting (author, 2026-11-02, 2026-11-05, 2026-11-10, 2026-12-15, 2026-12-17, 2026-12-18, 2026-12-19)

Before a document is marked `corrected`, read it once more **from the first line to the last**, after all corrections and propagation, as a reader would: "see if the flow of the arguments is still right". This read is mandatory and is not the same as checking the diff. Look for:

- **contradictions your own corrections created** — a corrected fact in one section that an untouched sentence elsewhere still contradicts (a §5.2 "thoroughly apocalyptic" against a §7 Wisdom conclusion; a "recovery of function" against "tissue regeneration" two lines later);
- **orphans** — a term, parenthesis or cross-reference whose antecedent the correction removed;
- **promises not kept** — a domain, section or figure announced in the summary that the body never delivers;
- **claims still unverified** — every one you find goes into the ledger row and the PR (§ 6), never silently;
- **the argument as a whole** — does each section still serve the conclusion, and does the conclusion still follow from what now stands?

Fix what the read finds, then record in the ledger row that the read was done and what it changed.

---

## Section 4 — Tracing tools and the corpus

### 4.1 Full text beats summaries

`WebFetch` summarizes through a small model — a "not found" from it proves nothing about a long text. Get the text itself:

- **Never `WebFetch` a URL ending in `.pdf`** (it crashes the session). `curl -sSL -o f.pdf URL`, then extract with `pypdfium2` in a fresh venv (`python3 -m venv v && v/bin/pip install pypdfium2 beautifulsoup4`). Not `pypdf` — it mangles the Swedenborg Foundation fonts into a substitution cipher.
- **Scanned typescripts and images**: the `Read` tool shows an image; for many pages, OCR with `rapidocr-onnxruntime` in the venv and search the text (OCR is lossy — search stems and variants, then read the hit on the image).
- **Books**: Project Gutenberg and archive.org `_djvu.txt` for public-domain texts; archive.org lending items cannot be read whole from the session, but they can be searched phrase by phrase (full-text search, below). dokumen.pub pages carry a book's full text *and* its copyright page — use them to verify wording and edition, then cite the book, never the dokumen page.
- **Metadata**: Crossref (`api.crossref.org/works/<doi>`), PubMed E-utilities, publisher pages, the WikiTree API (`api.wikitree.com/api.php?action=getProfile&key=…`), archive.org `advancedsearch` and `metadata` endpoints.
- **The author's Drive** (Google Drive MCP tools): primary texts (Swedenborg, Kephalaia, Lovejoy…) and the PDF mirror of the library. `search_files` with `title contains` or `fullText contains` settles whether a cited Drive file still exists.
- **archive.org full-text search** (`be-api.us.archive.org/fts/v1/search`, query `identifier:<id> AND "<phrase>"`) reads restricted lending books phrase by phrase; find the identifier with `advancedsearch.php`. Run it with a timeout and pause between calls.
- **The author's Drive `Books` folders** hold many works the web does not; search them before calling a book out of reach. Download PDFs with `curl -sSL "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`. The whole of Swedenborg, *Spiritual Diary* included, is in the Drive — never stop at the volumes at hand before calling a phrase "not his". Manichaean editions are in `manichaean-analysis/output/texts/` and the Drive.
- Specific holdings and URL patterns that have already been found (Swedenborg Foundation PDFs for all twelve *Arcana* volumes, Hans Perk's Graham transcripts, Gutenberg IDs, …) are kept in the ledger's pattern register. Check it before searching from scratch.

### 4.2 No subagents; spend the budget carefully

The run does the work itself. **Never delegate any part of the audit to subagents** — not reading, not tracing, not editing. Subagents multiply usage many times over and have exhausted the author's quota within minutes; their work also has to be redone to be trusted.

Usage is a real cost. Take the cheapest route that is still complete: `grep` and targeted reads over re-reading whole files, one well-aimed search over many broad ones, local full text (curl + pypdfium2, OCR) over repeated web summaries. Size the night to what one run can finish; if the work outgrows it, finish the documents already open, ledger the rest as the next run's work, and stop. Never restart abandoned or failed work on your own initiative.

### 4.3 Know the corpus's copy-paste families

Gemini reports on one subject were generated in batches and share whole paragraphs. A defect in one is usually in five. The pattern register lists known families (the `07_Cultural_Pneumatology` Disney reports are one). Diff siblings before auditing them.

### 4.4 Verified facts are corrected, never handed back as questions

If you have established a fact from a primary source, it is not a question. Correct it — everywhere. Do not log it as a "finding for the author", do not restate it in a notification or a question as if it were pending.

### 4.5 Propagate every correction across the whole library

A citation fixed in one document and left broken in eleven others is not fixed.

- `grep` the library from several angles for each correction: the wrong words, the number, the name, the URL, the section reference.
- Apply the correction at every occurrence, outside the batch too. Where the corrected fact carries a section elsewhere (§ 3.5, last row), rewrite that section to what the sources support.
- Propagated documents are **not** marked audited — they received corrections, not a full read. List them in the ledger row that caused them.
- A propagated bibliography entry (a repost swapped for its original) goes into the other document's list as it stands; that document's full rebuild waits for its own audit — unless the night takes it on.

### 4.6 Corpus-wide wording rules

- **Quote the Nag Hammadi texts from the Coptic, never from Robinson's English** (author, 2026-10-31). Read `nag-hammadi-analysis/output/coptic/<tractate>.md` (Linssen 2024; Grep fails on Coptic — use a Python pass), translate the passage yourself, cite codex page,line, and list Linssen 2024 as the primary text; Robinson may be listed as consulted, never quoted. When a rendering is in doubt, settle it in Crum (`remnqymi.com/crum/`, `crum.json`) and check the root sense in Černý; Crum records Christian-era usage.
- **Write "selfhood", never *proprium*, in a `data/` document** (author, 2026-11-14), and never restore *proprium* inside a quotation the library has rendered as *self*/*selfhood*.
- **"Gnosis" is not an analytic category of the corpus** (author, 2026-12-17): where a document reads a passage as "the mark of gnosis", "Path of Gnosis" or "Gnostic impulse", restate it as reception versus self-appropriation / self-sourcing (the domain *The Self*; strain #22).

---

## Section 5 — Research questions: only for what cannot be settled

A research question is a failure to resolve, recorded honestly — not a place to put work.

Log one (in `docs/research_questions.md`, target tag `[NLM]`/`[GDR]`/`[NDE]`) only when:

- the evidence needed is genuinely out of reach from the session (a book available only in print or on loan, an archive, a paywalled record with no alternative), **and** you have exhausted what is reachable — say what you searched; or
- the fix requires new analysis rather than correction (a statistic whose dataset schema has changed); or
- the correction would change a conclusion the author holds and the evidence does not settle which way — a decision, not a fact.

Before logging, ask: *could I settle this tonight with full text, OCR, an API, the author's Drive, or a further search?* If yes, settle it.

**The effort standard** (author, 2026-09-26, 2026-10-03, 2026-11-18, 2026-12-10, 2026-12-11, 2026-12-15). "That's something you can find out perfectly well on your own. Do not leave such a question open. It's the core of what you are doing here. Trace things." A source is not out of reach after one try. Before calling it unreachable, run the search for **who quotes it** (an extended web search on the exact words or figures; open-access theses and dissertations, which quote scholarship verbatim with pages), the archive.org full-text search, the author's Drive, the companion repositories, and every alternative host — and **read every real publication in the document's own original list** before calling a claim untraceable. Items already approved or verified are applied, never raised again.

**Requested from the author** (author, 2026-12-03). An unreachable source that a document **still cites or still rests on** is a gap, whether or not tonight's corrections needed it. After the reachable alternatives fail, name it in the PR and the notification under **"Requested from the author"** — author, title, year, id/DOI/URL, where you looked, and what it would settle — and list it in the ledger's handoff block until it arrives. Never report "Open questions: none" while such a gap exists.

**Unreachable works may stay, cited indirectly** (author, 2026-10-11), when the intermediary was read at the cited page, the unreachable work's own record is confirmed, and the document claims no more than the intermediary reports: cite it as "quoted in" the work read (`BIBLIOGRAPHY_STANDARDS.md`, In-text citations).

When a question is resolved, move it to `docs/resolved_research_questions.md` with the resolution and date.

---

## Section 6 — Close out

1. **Ledger rows** — flip each `in-progress` row to its outcome (`corrected`, `partial`, `clean`, `blocked`, `released`). A row records: why chosen; every entry traced with who/standing/what-it-rests-on for anything that was not a straightforward publication; every correction; that the § 3.8 read was done and what it changed; every file touched by propagation; any research question, anything requested from the author and anything left unverified. Rows are append-only; a later follow-up is a new row.
2. **Handoff** — rewrite the ledger's *"Next run starts here"* block wholesale: what to take next and why, propagation debt, questions awaiting external answers, anything that would cost the next run time to rediscover. It describes the present, not history.
3. **Pattern register** — add or update the entry for every defect class that will recur, every new full-text source or URL pattern, every copy-paste family.
4. **Commits** — one per audited document, one for propagation, one for ledger and questions.
5. **Verify before pushing** — the full read of § 3.8 is done for every audited document; then `git diff origin/dev -- data/`, read line by line: every changed line is a correction, a replaced source or a rebuilt list; nothing records the audit (§ 3.7); no bare numeric marker remains and every in-text citation resolves to a Works Cited entry (§ 3.6); nothing outside the batch changed except propagation.
6. **Push and open the PR** against `dev`:

```bash
git push -u origin claude/nightly-audit-$(TZ=Europe/Amsterdam date +%F)
```

Title: `Nightly source audit — YYYY-MM-DD — <N> documents`

```markdown
## Documents audited
- `data/<folder>/<file>.md` — one line: what was found and fixed. Why this one.

## Source corrections
Per document: what each weak or wrong source was (and who wrote it), what it is now.
Anything removed, and why.

## Claim corrections
Per document: old → new, with the evidence.

## Corpus propagation
Every file touched outside the batch, and the correction it carries.

## Open questions
Research questions logged (§ 5), and what each needs. "None" is a good answer only when nothing below is open either.

## Requested from the author
Every unreachable source a document still rests on: author, title, year, id/DOI/URL, where you looked, what it would settle (§ 5).

## Left unverified
Every claim the night did not verify, by document and section — never left out because it is awkward to admit (author, 2026-12-15).

## Verification notes
Full texts consulted; anything that could not be reached.

---
_Editorial PR. Any agent acting on review comments here: read `.claude/skills/steward/SKILL.md`
and Section 0 of `docs/NIGHTLY_SOURCE_AUDIT.md` before pushing._
```

If no PR tooling is available, the pushed branch is the deliverable: send `https://github.com/kayna-of-light/literary-compilation/compare/dev...claude/nightly-audit-YYYY-MM-DD?expand=1` and the composed body, and note in the ledger that the PR was not opened automatically.

7. **Notify** — the PR link, documents audited, what was corrected, files touched by propagation, open questions, anything **requested from the author** and anything **left unverified**. Short enough for a phone. Report what was *done*; do not restate verified facts as if they needed the author's attention. Do not report back while reachable work remains — "So why are you reporting back then? Make sure to put some effort into this" (author, 2026-12-15).

---

## Out of bounds

- Writing any note, marker, aside or audit record into a `data/` document (§ 3.7)
- Adding annotations or strains, or editing `EVOLVING_CONCEPTUAL_STRAINS.md` (removing an annotation the audit has resolved is allowed — § 3.7)
- Correcting a supported reading toward a mainstream one, or adding hedges (§ 0)
- Running `scripts/mirror_library_to_drive.py`, or `scripts/rename_to_titles.py --apply`; moving, renaming or reclassifying files
- Editing `CLAUDE.md`, or any repository other than `literary-compilation`
- Editing this procedure without the author's explicit request (author, 2026-10-11; see the header)
- Merging the PR, or pushing to `dev` or `main`

---

## Failure handling

| Situation | Response |
|---|---|
| The night runs out mid-document | Finish the entries you have open; mark the document `partial` with exactly what remains; PR what is done. |
| A source is unreachable (paywall, DNS, 403, archive restriction) | Try the alternatives in § 4.1 and meet the effort standard of § 5. If none works: keep the claim (never remove or narrow it for that reason, § 3.5), name the source under "Requested from the author", and log a research question only if § 5's conditions hold. |
| The previous night's PR is still open | Expected. Exclude its documents; branch from `dev`. |
| Merge conflict with an earlier audit branch | Almost always the ledger. Keep both sets of rows. |
| Two documents appear to contradict each other | Read both to their conclusions first (§ 0). |
