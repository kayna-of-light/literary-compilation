---
name: correspondential-reading-workflow
description: The full workflow for reading a text in correspondence through a curated YAML reading file, as it was worked out on the Animal Apocalypse (1 Enoch 85–90). Covers working with the owner, the order of the stages, dividing the text into natural parts, assembling the source text from every witness (editions, versions, fragments) and the translation used as an aid, the rules for notes, the per-part lists of images with Swedenborg's statements and rule statements searched across all his theological works and verified word for word, the pre-reading by one agent per part, the compiler's critical notes, the full critical reading by one agent, and the final reading. Includes the file format, the build and verification steps, the corrections made along the way and the pitfalls they taught. Builds on the correspondence skill. Use when asked to build, extend, check or read from a reading file, or to read a text in correspondence part by part. Keywords: reading.yaml, natural parts, source text, Ge'ez, Ethiopic, Dillmann, Beta maṣāḥǝft, Aramaic, Milik, Greek, Charles, notes, images, Swedenborg corpus, rule statements, pre-reading, critical notes, final reading, agents, verification.
---

# The Correspondential Reading Workflow

This skill describes, step by step, how a text is read in correspondence through a reading file. It was worked out on the Animal Apocalypse of 1 Enoch (85–90). The file is `research/animal-apocalypse-in-correspondence/reading.yaml`. Every step below was done on that text and corrected where it went wrong; the corrections are part of the method.

**Read the `correspondence` skill first.** It holds the understanding the reading depends on: one life received or claimed, quality and state, the landscape, numbers, right and left, selfhood, and above all how witnesses are used and misused. This skill is the procedure; that one is the way of seeing. A procedure followed without that understanding produces a dictionary reading.

---

## 1. Working with the owner

These rules govern every stage. Each of them was learned by breaking it.

- **Do exactly what was asked.** Nothing extra. If something more seems needed (removing a source, rewording a note, changing a skill or a header), ask first. Changes made "while you are at it" are not wanted, however reasonable they seem.
- **Report back as soon as a step is done.** Say what was changed, what was checked and how, and what was not done.
- **When asking for approval**, put the question in a paragraph of its own at the end, naming each action and its target in plain words.
- **Anger is not consent.** An exclamation such as "yes, obviously" in an angry message is not an instruction to proceed. If in doubt, ask.
- **A remark is not a claim.** A joke or a wink in conversation is not a statement about the text, and must never be written into a reading or a note as one.
- **Do not agree first and check afterwards.** Check first. If the owner proposes a reading, test it on the text before writing it down, and say what you found.
- **Never attribute your own errors to the owner,** and never argue against a claim the owner did not make.
- **Report agents' work unedited.** When an agent's output or report is passed on, pass it on whole, including the parts you think are wrong, and give your own view separately.
- **Report checks accurately.** "Reread" is not "verified". Say what was compared with what, by what means.
- **Give full references,** never author and year alone: author, title, place, publisher, date, and the locator (page, section, verse, fragment and line).
- **Never invent.** One invented detail undermines the credibility of the whole work. There are no small inventions.
- **Git.** Work on the session's branch. Commit each step separately with a message that says what changed. Push. Never push to `main` or `dev`, never force-push, and open no pull request unless asked.
- **No Google Drive sync without explicit approval.**
- **Copyright.** Do not commit copyrighted books or PDFs (Milik, Nickelsburg, Dugan, Tiller, the Swedenborg Foundation PDFs). Keep them in the scratchpad. Quote copyrighted scholarship briefly. Attribute licensed text (CC BY-SA) in the sources.

---

## 2. The order of the work, and why

1. Divide the text into natural parts (§3).
2. Assemble the source text of every part from every witness, with a translation as an aid (§4).
3. Add notes: what researchers have written on the text, and comparisons of the witnesses (§5).
4. List the images and elements of each part, with Swedenborg's statements and rule statements (§6).
5. Pre-reading: one agent per part writes an independent reading (§7).
6. The compiler reads all pre-readings and writes critical notes on them (§8).
7. One agent writes a full critical reading of the whole text from the whole file (§9).
8. The compiler writes the final reading, part by part (§10).

**Why the file comes first.** On this text a thesis was written first, before any file existed. It failed. It added details the text does not state (motives, colours, kinships, a "gentle" Abel, a star that "had light"). It followed editors' emendations where every manuscript reads otherwise (thirty-five for thirty-seven at 90:1; "lamb" for "word" at 90:38). It built a framework of tests and "laws" around the reading, and then filled the framework. It strung Swedenborg's glosses together as if they were a dictionary. The thesis was withdrawn and deleted, and the file was built instead, stage by stage, so that every word of the source, every witness and every statement of Swedenborg is in front of the reader before any reading is written. The reading is the last stage, not the first.

---

## 3. Stage 1: Natural parts

Divide the text where it turns by itself: a new age, place, actor or scene. A part should be readable as one unit. Each part gets:

- `id`: two digits, `'01'`, `'02'`, …;
- `ref`: its verse range;
- `title`: a short title that only names what happens. It must not interpret.

The 23 parts of the Animal Apocalypse:

| id | ref | title |
|---|---|---|
| 01 | 85:1–2 | Enoch tells the dream |
| 02 | 85:3–10 | The white bull, the heifer, the black and the red calf |
| 03 | 86:1–6 | The stars come down |
| 04 | 87:1–4 | The earth cries; the white ones; Enoch raised up |
| 05 | 88:1–3 | The stars bound; the sword |
| 06 | 89:1–9 | The bull taught a mystery; the vessel; the water |
| 07 | 89:10–12 | The beasts and birds; the white bull, the wild ass, the boar and the sheep |
| 08 | 89:13–20 | The sheep among the wolves; the cry; the Lord comes down |
| 09 | 89:21–27 | The sea |
| 10 | 89:28–35 | The wilderness; the rock; blindness |
| 11 | 89:36–40 | The house; the leader sleeps; the land |
| 12 | 89:41–50 | Eyes opened and blinded; the rams; the house and the tower |
| 13 | 89:51–58 | The house forsaken; the Lord silent |
| 14 | 89:59–64 | The seventy shepherds commissioned |
| 15 | 89:65–71 | The tower burned, the house pulled down |
| 16 | 89:72–77 | The return; the tower called high; the polluted bread |
| 17 | 90:1–5 | Thirty-seven; the birds; the bones; twenty-three |
| 18 | 90:6–12 | The lambs; the horns; the great horn |
| 19 | 90:13–19 | The battle; the Lord comes; the sword |
| 20 | 90:20–27 | The throne; the stars, the shepherds, the blinded sheep |
| 21 | 90:28–36 | The old house; the new house; the gathering |
| 22 | 90:37–38 | The white bull; the change; the word with black horns |
| 23 | 90:39–42 | Enoch wakes and weeps |

Check the boundaries against the source text, not the translation. The first division of this text let part 01 run into 85:3; it was corrected when the Ge'ez was added.

---

## 4. Stage 2: The source text

### 4.1 Principle

The analysis rests on the text in its original language, or on the oldest complete witness where the original is lost. A translation is an interpretation and can hide the image that matters. It is kept as an aid only.

For 1 Enoch the chain is: Aramaic original (fragments only, from Qumran), Greek translation (an excerpt and papyrus fragments), Ethiopic (Ge'ez) translation from the Greek (the only complete witness). So:

- the Ethiopic is given in full, in two editions, because it is the only complete witness;
- the Greek and the Aramaic are given verse by verse wherever they survive;
- where preserved Aramaic letters or Greek words differ from the Ethiopic, the closer witness weighs more (correspondence skill §13.8): the reading rests on it, and the Ethiopic is given as the later form. Only preserved letters count, not restorations; where there is no fragment, the Ethiopic is the witness.

### 4.2 The Ethiopic: Beta maṣāḥǝft edition 2

- **Source.** The TEI XML of work LIT1340EnochE in Beta maṣāḥǝft (Hiob-Ludolf-Zentrum für Äthiopistik, Universität Hamburg), https://betamasaheft.eu/works/LIT1340EnochE. Licence CC BY-SA 4.0.
- **Edition 2** is the modern printed text, already divided into chapters and verses (`<div ... subtype="chapter" n="85" xml:id="chapter85">` with verse divisions). Extract chapters 85–90 verse by verse. Strip the tags and normalise the whitespace. Take the text unchanged.
- **In the file** it is the field `ethiopic` of each verse, and it is under the CC BY-SA licence. Say so in the source entry.

### 4.3 The Ethiopic: Dillmann 1851, divided into verses

- **Source.** Edition 1 in the same TEI file is August Dillmann, ed., *Liber Henoch aethiopice* (Leipzig: Vogel, 1851). It is divided by chapter only.
- **Dividing it into verses.**
  1. Tokenise both editions into words. Split on whitespace and on the word divider ፡, and drop punctuation (። ፨ ፤ ፣).
  2. Normalise the common orthographic variants for matching only, e.g. ኲ/ኵ, ኊ/ኍ, ኁ/ኍ.
  3. Align the two word sequences with a sequence matcher (Python `difflib.SequenceMatcher`, `autojunk=False`).
  4. Map each verse start of edition 2 to its position in Dillmann. Where there is no exact match, take the next matched word.
  5. Snap each boundary to the nearest full stop (።) within five words.
  6. Cut Dillmann's own words (not the normalised ones) at those boundaries.
- **Check.** Join the verses back together and confirm that they reproduce Dillmann's chapter text exactly, with no word missing or added. List every verse that does not end in ። and look at it by eye.
- **In the file** it is the field `ethiopic_dillmann`, with the word divider ፡ written as a space. It keeps Dillmann's numerals (፩, ፬, …) as he prints them.

### 4.4 The Greek

- **Witness.** The excerpt of 89:42–49 in Codex Vaticanus graecus 1809.
- **Edition.** Johannes Flemming and Ludwig Radermacher, *Das Buch Henoch*, GCS 5 (Leipzig: J. C. Hinrichs, 1901), p. 114, from the Internet Archive scan `dasbuchhenoc00flem`.
- **Check.** Compare with Henry Barclay Swete, ed., *The Old Testament in Greek according to the Septuagint*, vol. 3 (Cambridge: Cambridge University Press), appendix, Internet Archive `oldtestgreek00unknuoft`. Both are public domain.
- **Damaged words.** Where a word is damaged (one in 89:43), put the gap in the text and give each editor's reading in a note.
- **In the file** it is the field `greek` of each verse it covers.
- **Papyrus.** P.Oxy. XVII 2069 frs. 1–2 (late fourth century) hold 85:10–86:2 on the recto and 87:1–3 on the verso, identified by Milik (1976, p. 75). The text is in Arthur S. Hunt, ed., *The Oxyrhynchus Papyri*, Part XVII (London: Egypt Exploration Society, 1927), pp. 6–8, Internet Archive `oxyrhynchuspapyrunse_81`. Read the page image and give only the letters on the papyrus, line by line, in the field `greek_papyrus`; leave out Hunt's restorations. Milik gives only the ranges, so placing each line in a verse is a comparison of its words with the Ethiopic, and the meta line says so. This witness was missed when the file was first built: search the editions' introductions for every witness before Stage 2 is closed.

### 4.5 The Aramaic

- **Witnesses.** The Qumran fragments 4QEn^c (4Q204), 4QEn^d (4Q205), 4QEn^e (4Q206) and 4QEn^f (4Q207). For these chapters they are 4QEn^c 4, 4QEn^d 2 i–iii, 4QEn^e 4 i–iii and 4QEn^f 1.
- **Edition.** J. T. Milik, ed., with Matthew Black, *The Books of Enoch: Aramaic Fragments of Qumrân Cave 4* (Oxford: Clarendon Press, 1976). A PDF is on the Internet Archive (item `MILIKEnochInAramaicQumranCave4`). Download it to the scratchpad. It is not committed.
- **Reading it.** The PDF's text layer does not render the Aramaic letters, so text extraction gives garbage. Render the pages with the transcriptions as images (PNG) and read the letters by eye, line by line.
- **What to record.** Only the letters preserved on the fragment. This is reading the original fragments through Milik's transcription. It is not copying his book, so his restorations and translations are left out.
- **Conventions:**
  - `[…]`: a gap. Milik's restoration of it is left out.
  - `°` after a letter: a letter Milik prints as damaged or uncertain.
  - `vacat`: a blank space in the manuscript.
- **In the file.** Per verse, `aramaic` is a list of lines, each as `siglum fragment column line: letters`, e.g. `4QEn^e 4 i 13: […]ב°עתא ע°ל על חד מן תוריא`. Per part, `aramaic_witnesses` lists which fragments cover which verses, with the edition.
- **Do not assume the Aramaic is unavailable.** A first attempt reported that it could not be given; it could, by reading the page images.

### 4.6 The translation used as an aid

- **Base.** R. H. Charles, ed., *The Apocrypha and Pseudepigrapha of the Old Testament in English*, vol. 2, *Pseudepigrapha* (Oxford: Clarendon Press, 1913), in the public-domain electronic text scanned and edited by Joshua Williams (Northwest Nazarene College, 1995). Take the edition from the electronic text's own title lines: this one was first cited as Charles's 1917 SPCK translation, which it is not.
- **Preparing it.** Strip the margin verse numbers and fix scan errors. Two were found: "beer folded" for "been folded" at 90:29, and "been lett, sind" for "been left, and". Cut it into the parts by the opening words of each part.
- **Missing verses.** The electronic text lacks 90:13–15. Take them from Charles, *The Book of Enoch, or 1 Enoch* (Oxford: Clarendon Press, 1912). That scan is damaged; where broken words had to be filled in, say so in a note.
- **Order.** Charles rearranges verses (89:48–49; 90:13–19). Restore the manuscript order, and say so in a note.
- **Departures.** Wherever Charles's English departs from the Ethiopic, record it as a `manuscript` note (§5), not in the translation and not in a separate field.

### 4.7 What the comparison of witnesses turned up on this text

These are worked examples of what Stage 2 is for. Each is a place where the translation or an editor departs from the manuscripts:

- **90:1.** Every Ethiopic manuscript reads thirty-seven. Editors print thirty-five so that the shepherds add up to seventy.
- **90:38.** The manuscripts read "the first among them became a word (ነገር)". Editors replace the word with an animal, and Charles has "lamb".
- **90:28.** Edition 2 has "he rolled up" (ጠወሞ) that old house. Dillmann has ጠምዖ, and according to the researchers the majority of manuscripts read "immersed". Charles has "they folded up".
- **87:2.** Both editions read "one" who came forth, with three others. Charles follows the manuscripts that read "four" (Charles 1912, p. 188 apparatus).
- **89:1.** Both editions say the bull was taught "while he trembled". Charles has "without his being terrified".
- **89:39.** Both editions have "all the sheep that lead them". Charles has "two sheep".
- **90:7.** The sheep "did not cry" to the lambs. Charles has "they cried to them".
- **89:16.** The Lord "saw them". Charles has "pastured them".
- **89:20.** The striking verb is singular: the Lord strikes. Charles has "they began".
- **90:20.** "The other" who opens the books is not in either edition.
- **90:34.** The sheep are "shut" in the house (ተዐጽዉ). Charles has "invited".
- **85:3.** The Ethiopic has calves. Charles has "two bulls".
- **89:10.** Charles has "tigers" and "squirrels". Nickelsburg has "leopards" and "conies".
- **89:44.** The Ethiopic has "forsook its glory". The Greek has "left its way".
- **89:46.** "In silence" is only in the Greek; the Ethiopic has "alone".
- **90:15.** Edition 2 has "into shadow". Dillmann and several manuscripts have "into his shadow".

---

## 5. Stage 3: Notes

### 5.1 What a note may contain

Each part has `notes`, a list. Each note has:

- `kind`: `text`, `manuscript` or `parallel`;
- `ref`: the verse or verses;
- `note`: the content;
- `source`: the source id with a locator (page, apparatus note, fragment and line).

Notes may contain two things only:

1. **What researchers have written on the text,** where it is relevant: editors, translators and commentators. Use their own words, or close to them, with the source. On this text that meant:
   - Milik's translations of the Aramaic, and his notes;
   - Nickelsburg's apparatus and commentary;
   - Dugan's dissertation;
   - Tiller's commentary;
   - Charles's 1912 apparatus;
   - Flemming and Radermacher, and Swete, on the Greek.
2. **The compiler's own comparisons of the witnesses** (kind `manuscript`): what one text, edition or translation has where another has something else. Charles's departures (§4.7) are notes of this kind.

### 5.2 What a note may not contain

- **No reading and no interpretation,** of any kind, by anyone: not the owner's, not the compiler's, not an agent's. A reading goes only in the reading fields.
- **No retellings of the text** in the compiler's words, and no observations of the compiler's own other than comparisons of witnesses.
- **No library documents as sources.** The library is the home of readings. It is not a witness to the text.
- **No principles of correspondence.** "Four, three and seven are qualities" is knowledge of how correspondence works. It belongs in the skill, not in a note.
- **No separate fields** for kinds of note (a `departures` field was created and then folded back into notes).

### 5.3 How the notes were corrected on this text

Each of these steps was required by the owner and is now a rule:

1. Twenty-five notes that recorded readings (the owner's, the compiler's proposals, withdrawn proposals), with status labels, were removed. The status labels went with them.
2. Six sources used only by those notes were removed: the owner, and five library documents.
3. 187 notes of the compiler's own were deleted. These were retellings, parallels the compiler chose, word observations and open questions. Thirty notes reporting researchers remained. Where possible they were reworded to quote the researcher. One of them said "boat" where Milik's translation says "ship".
4. Seven more sources were then unused and were removed: the library documents, an earlier independent check, the King James Version, and the Linssen, Gardner and Darmesteter editions.
5. The `departures` field was dissolved into `manuscript` notes, with their sources.

### 5.4 The meta line

`meta.notes` says exactly what notes contain. The header comment of the file says that notes and image lists record facts and sources only, and that a reading is written only in the reading fields.

---

## 6. Stage 4: Images and elements, with Swedenborg's statements

### 6.1 What is listed

For each part, `images` lists every image and element of the part: every actor, thing, act, number, colour, place and direction. Each entry has these fields:

- `term`: the Ethiopic word or phrase exactly as it stands in the text. Where it occurs in several forms, join them with `; `. **Never name an image from the translation.**
- `gloss`: its lexical meaning, marked where uncertain.
- `verses`: where it stands in the part.
- `aramaic` and `greek`: the form preserved in a fragment, with siglum and line, where there is one. Where the fragment has a different image from the Ethiopic (snow where the Ethiopic has hoar-frost, "the Great One dwells" where it has "the Most High descends"), say so in the image's note and add Swedenborg's statements for the closer witness's image too.
- `swedenborg`: his closest statements on the image itself.
- `rules`: his statements of a rule that applies to the image directly.
- `name_in_text` (names only): what the text itself says about the name, in the Ethiopic with an English rendering, by verse.
- `name_meaning` (names only): the meaning of the name in its source language as a researcher or a lexicon gives it, each with `meaning` and `source`. Quote doubts and dismissals too.
- `note`: only where nothing is given. It says whether nothing was found or nothing has been searched yet. A note on a name never ends at "not found in the Word": see the correspondence skill, "Names are images".

**Names.** For every name, list Swedenborg's statements on names in general (*AR* §165, *AE* §676, *AC* §145) and on the kind of thing named (angels: *AC* §§1705, 1754, *AE* §735; stars: *AR* §65; leaders, the sun, the moon, the quarters). Make sure what bears the name is listed as its own image. On the Book of the Luminaries a first version gave each name only "a name not found in the Word"; that was too thin, and for Uriel wrong, since the name occurs in 1–2 Chronicles, which Swedenborg does not count among the books of the Word (*AC* §10325).

Check by script that every `term` occurs in every verse listed for it, in at least one Ethiopic edition. On this text: 403 images, no failures.

### 6.2 Building the Swedenborg corpus

Search **all** his theological works, never a selection. A first version searched only *Arcana Coelestia*, *Apocalypse Explained* and *Heaven and Hell*, and that was not acceptable.

- **Standard Edition PDFs** come from the Swedenborg Foundation, at `https://swedenborg.com/wp-content/uploads/2013/03/swedenborg_foundation_<name>.pdf`. The files used:
  - *Arcana Coelestia*, vols. 1–12;
  - *Apocalypse Explained*, vols. 1–6 (vol. 6 also holds *Divine Love*, *Divine Wisdom*, *The Athanasian Creed* and *Concerning the Lord and the Holy Spirit*);
  - `heaven_and_hell`, `apocalypse_revealed_01`/`_02`, `true_christian_religion_01`/`_02`, `divine_love_and_wisdom`, `divine_providence` and `conjugial_love`;
  - `misc_theological_works`: *New Jerusalem and Its Heavenly Doctrine*, *Brief Exposition*, *Interaction of Soul and Body*, *The White Horse* with its appendix, *Earths in the Universe*, *Last Judgment*, *Continuation on the Last Judgment*;
  - `four_doctrines`: *Lord*, *Sacred Scripture*, *Life*, *Faith*, *Nine Questions*;
  - `posthumous_theological_works_01`: *Coronis*, *Invitation*, *Additions to TCR*, *Canons*, *Charity*, *De Verbo*, *Consummation of the Age*, *Last Judgment* (posthumous);
  - single files: `charity`, `coronis`, `athanasian_creed`, `last_judgment_posthumous`, `invitation_to_the_new_church`, `the_lord`, `new_jerusalem`, `white_horse`, `earths_in_the_universe`, `last_judgment`, `brief_exposition`.
- **Check each translator** from the PDF title page and record it in the source entry:
  - John Whitehead: *Apocalypse Revealed*, the *Miscellaneous* and the *Posthumous* works;
  - John C. Ager: *True Christian Religion*, *Divine Love and Wisdom*, *Heaven and Hell*;
  - Samuel M. Warren, revised by Louis H. Tafel: *Conjugial Love*;
  - William F. Wunsch: *Divine Providence*;
  - John C. Ager, revised by John Whitehead: *Apocalypse Explained* and the works printed in its vol. 6;
  - John Faulkner Potts: the *Four Doctrines*;
  - John Clowes, revised by John Faulkner Potts: *Arcana Coelestia*.
- ***Spiritual Diary*:** Bush, Smithson and Buss, 5 vols. (London: James Speirs, 1883–1902), from the Internet Archive OCR text (`worksswedenborg31swed`–`34swed` for vols. I–IV; `in.ernet.dli.2015.62049` for vol. V). Search it, but do not quote it if the OCR is too corrupt to quote word for word. On this text none of it was quoted.
- ***A Summary Exposition of the Prophetical Books and Psalms*:** London: Swedenborg Society, 1896, Internet Archive `worksswedenborg35swed`. Usable; one quotation.
- ***The Word Explained*:** not searched, because only vol. 1 is available online. Record that.

### 6.3 Indexing the corpus by work and section

1. **Extract** the text of each PDF (`pdftotext`) and split it into pages on the form feed.
2. **Assign each page to a work** by its running head. This matters for volumes that hold several works. Without it, *Divine Wisdom* §80 was first labelled *Apocalypse Explained* §1232.
3. **Find section numbers.** These are line-start numbers of the form `N.` followed by a capital or an opening quote. Keep the longest increasing subsequence of them as the section labels and drop the outliers.
4. **Repair the text layer:**
   - spaced digits ("9 5 2 ." becomes "952.");
   - double spaces in the DjVu text;
   - page numbers left inside a sentence, removed with the pattern `(?<=[a-z,;]) \d{1,4} (?=[a-z])`.
5. **Look up labels.** For a match, take the nearest label at or before its position. Refine it by any raw section numbers between that label and the match that lie between it and the next label.

### 6.4 Searching

- Make every space in a pattern match any whitespace (`\s+`), because line breaks fall anywhere.
- Search case-insensitively.
- Search several patterns for each image:
  - singular and plural;
  - with and without the article and quotation marks (Swedenborg writes `“a horn” signifies`, `by “horns” are signified`, `the horn denotes`);
  - near synonyms.
- **Repeat a failed search** with other forms before recording that nothing was found.

### 6.5 Choosing the statements

- **`swedenborg`.** His closest statements on the image itself. Prefer the statement where he says what the image signifies, and read the whole section.
- **`passage`.** Fill this in where the statement belongs to his exposition of a passage that the text retells, or one he cites there. The text itself names no one, so the passage is only a pointer. Examples:
  - Cain and Abel (*Arcana Coelestia* §366) for the black and red calves;
  - the ark (§639) for the vessel;
  - the Red Sea (§§8185–8230) for the sea;
  - Gen 6:4 (§§580, 582) for the stars and the cows.
- **`rules`.** His statements of a rule that applies to the image directly. These include indirect statements that can be applied directly. Each has a `rule` label. The labels used on this text were:
  - the opposite sense;
  - numbers as qualities;
  - animals and affections;
  - cattle and sheep;
  - fierce beasts and gentle ones;
  - birds and thought;
  - colours from light and fire;
  - black and the absence of light;
  - the Lord appears according to the receiver;
  - anger and wrath are in man;
  - no one is cast into hell;
  - desolation before help;
  - all power is of truth from good;
  - evils removed, not abolished;
  - truth first, then good;
  - selfhood;
  - the Word written on hearts;
  - times are states;
  - names are things;
  - one life, man a recipient.
- **How rules are attached.** They were attached by the kind of image (an animal, a colour, a number, an act of the Lord). So some images may carry a rule they do not need, or lack one they do. Say this in `meta.images`.
- **Quote word for word.** A quotation may begin or end inside his sentence.
- **Pass over matches that share only a word:** "tears" as tears of wine, or "likeness" as graven images.
- **Do not interpret.** These lists report what he writes. They do not apply it to the text.

### 6.6 Verifying every quotation

Run a script that:

1. takes every quotation in the file;
2. finds its section by work and label;
3. cleans the section the same way as the index;
4. confirms the quotation occurs in it verbatim;
5. checks that no later section heading (N+1. … N+5.) stands between the start of the section and the quotation, which would mean a wrong label.

On this text the final run gave 349 verbatim checks, 0 failures and 345 distinct quotations. The errors it caught along the way:

- *Apocalypse Revealed* §311 for §312 (the black horse);
- §951 for §952 (dogs; a spaced-digit heading);
- *Apocalypse Explained* §1232 for *Divine Wisdom* §80 (two works in one volume).

### 6.7 Recording what was searched

The source entry `swedenborg_search` lists every work searched, how the *Spiritual Diary* and the *Summary Exposition* were used, and what was not searched. `meta.images` says that where nothing is given, nothing was found by keyword search, and that this does not mean he says nothing.

---

## 7. Stage 5: The pre-reading, one agent per part

### 7.1 Preparing the inputs

In the scratchpad, write:

- **`part_XX.yaml`** for each part: everything in the part except the reading fields;
- **`vision.yaml`**: `meta`, `sources`, and for every part only `id`, `ref`, `title`, `source_text` and `translation`, so each agent can see the whole text and check repetitions and counts against it.

### 7.2 The instructions

Each agent receives the same instructions, with only its part number changed:

- **Read three files completely and use nothing else:** the skill, its part file, and `vision.yaml`.
- **Do not search the web.** Do not open any other file, including library documents the skill mentions. Where the skill says to consult the library or other corpora, skip that step.
- **Work from the source text.** The translation is an aid. Say which witness a reading rests on.
- **State nothing the text does not state.** Silence is not a statement. Test every "only", "never", "first" and count against `vision.yaml`.
- **Follow the manuscripts, not editors.** Weigh the witnesses by their distance from the original: where preserved Aramaic letters or Greek words differ from the Ethiopic, the closer witness weighs more and the reading rests on it. Give both and choose neither only where manuscripts of one version disagree.
- **Use Swedenborg as a witness in context,** not as a dictionary.
- **Build no framework** around the reading. Leave open what does not open.
- **Write the reading in English prose,** in order through the part. Keep what the text states apart from what the reading is. Cite verses, and cite Swedenborg only as he appears in the part file. End with the open points.
- **Write it to `out_XX.md`,** with no title and no preamble, and reply only "written" and the word count.

### 7.3 Running

- Run all agents at once, in the background.
- The model is the owner's choice; on this text it was Sonnet.
- Report progress briefly as they finish.

### 7.4 Checking

- **Check what each agent did.** Read each agent's transcript for the tools it called and the paths it opened. On this text all 23 used only file reading and the shell, and opened only the permitted files. One left a scratch file in the scratchpad.
- **Put each output into the file unedited.** Strip only leading and trailing newlines. Confirm by script that every field equals its output file exactly.

### 7.5 What the pre-reading is, and is not

The pre-readings are independent readings by the method. The skill holds no conclusion about the text, only the method and its principles. So agreement between a pre-reading and the owner's understanding is the method working, not contamination. Claiming that such readings are "not independent" because they apply the skill was wrong.

### 7.6 In the file

`pre_reading.text` holds the agent's reading, unedited. `meta.pre_reading` says how it was made. On this text the readings ran from 735 to 1,884 words per part, about 33,500 in all.

---

## 8. Stage 6: Critical notes on the pre-reading

1. **Read every pre-reading in order,** first verse to last, without changing anything.
2. **Spot-check the universal claims against the Ethiopic** ("only here", "first", "the same verb", "never again"):
   - Search both editions with a regular expression.
   - Search by root, not by full word, because prefixes and suffixes vary: ጽሉ and ጸለ both belong to "darkened".
   - Look at every hit in context before reporting.
   - A first search that missed a form nearly produced a false correction.
3. **Write the critical notes** in `pre_reading.notes`, each as `ref` and `note`. They come from the compiler and may draw on everything known: the text, all witnesses, the skills, and the understanding worked out with the owner. Kinds of note written on this text:
   - **Swedenborg used as a dictionary:** strings of glosses, and a single statement set in front of the text's own functions (cattle as "the natural mind" against what the oxen do).
   - **Misused numbers:** a number read by rote ("three, so complete") without showing it in the subject; a number treated as a count; numbers added into a sum.
   - **Contradictions between parts.**
   - **Open points that can be closed,** by the principles or by the book outside the section. On this text, 1 Enoch 83:2–9 gives the first dream and the dating "before I took thy mother", and 83:11 has Enoch bless the Lord after the first vision too.
   - **Patterns the readings missed,** for example that after 89:31 the sheep never again cry to their Lord or petition him.
   - **Proposals,** marked as proposals, never as established.
   - **What the reading does well,** where that matters.
   - **Checks,** each beginning "Checked:", with what was searched.
4. **Report to the owner:** what is good, what is weak, and what was checked.

On this text there were 55 notes, at least one per part.

---

## 9. Stage 7: The full critical reading, one agent

1. **Split the whole current file,** unchanged, into `00_meta_sources.yaml` and `part_01.yaml` … `part_23.yaml`, so it can be read in pieces. Point the agent to both the whole file and the split copy.
2. **Give the agent the skill and the file only,** with the same limits as in Stage 5: no web, no other files, no outside knowledge of scholarship.
3. **Instructions:**
   - Read everything first.
   - Treat the vision as one landscape.
   - Work from the source text, the closer witness weighing more (§4.1); follow the manuscripts.
   - Add nothing; test universals.
   - Use Swedenborg as a witness, not a dictionary.
   - Apply the principles: numbers as qualities, never sums.
   - Be critical of the pre-reading and of its notes; neither is authority.
4. **Output:** for each part, a file `part_XX.md` with two sections:
   - `## Reading`: the reading, in order, keeping text and reading apart;
   - `## Notes`: its own notes, saying where it differs from the pre-reading or its notes and why, what it checked against the whole text and with what result, and what stays open.

   Each part file is written as soon as the part is done.

---

## 10. Stage 8: The final reading

The compiler writes the final reading of each part into its `reading` field. It uses everything at hand:

- the source text and all witnesses;
- the notes and image lists;
- the pre-reading and the critical notes;
- the full critical reading and its notes;
- the `correspondence` skill;
- the library.

Before writing:

1. Read the full critical reading and its notes in full.
2. Check every disagreement on the text.

While writing:

- Keep what the text states apart from what the reading is.
- Check every statement against the whole source text.
- Quote witnesses word for word, with work and section, as they stand in the file.
- Leave open what is open.

Afterwards:

- If an independent check is run on the final reading, pass its report to the owner unedited.

---

## 11. The file format

```yaml
# header comment: what the file is; notes and image lists hold facts and sources only;
# a reading is written only in the reading fields.
meta:
  work: …
  method: the skills used
  source_text: every witness, its field name, its edition, how it was prepared, conventions
  translation: the aid, how it was prepared
  images: what the image lists hold and their limits
  notes: what notes may contain
  pre_reading: how the pre-reading was made, and that its notes are the compiler's
  last_updated: 'YYYY-MM-DD'
sources:
- id: short id
  citation: full bibliographic citation, with licence and URL where they matter
whole_text_notes: []          # notes on the text as a whole (same rules as part notes)
parts:
- id: '06'
  ref: 89:1–9
  title: names only what happens
  source_text:
    '89:1':
      ethiopic: Beta maṣāḥǝft ed. 2
      ethiopic_dillmann: Dillmann 1851, divided into verses
      aramaic:                # where preserved
      - '4QEn^e 4 i 13: […]ב°עתא ע°ל על חד מן תוריא'
      greek: …                # where preserved
  aramaic_witnesses:          # where any fragment covers the part
  - '4QEn^e (4Q206) 4 i–ii: 89:1–6 and 89:7–9 … Milik 1976'
  translation: the aid, in full
  notes:
  - kind: manuscript          # text | manuscript | parallel
    ref: '89:1'
    note: …
    source: id with locator
  images:
  - term: Ge'ez as it stands; other forms
    gloss: …
    verses: ['89:1', '89:6']
    aramaic: [form (siglum fragment column line)]
    name_in_text: ['77:2: ስሙ ንቱግ … — its name is "diminished", because …']   # names only
    name_meaning:             # names only
    - meaning: what the name means, quoted
      source: id with locator
    swedenborg:
    - ref: AC 639
      passage: Gen 6:14
      text: quoted word for word
    rules:
    - ref: AC 5202
      rule: the opposite sense
      text: quoted word for word
  reading: the final reading (Stage 8)
  pre_reading:
    text: the agent's reading, unedited (Stage 5)
    notes:
    - ref: '89:2'
      note: the compiler's critical note (Stage 6)
```

---

## 12. Building and verifying

- **Generate the file; do not edit it by hand.** It is generated by a build script from data files kept in the scratchpad:
  - the parts and their Charles text;
  - the Ethiopic editions;
  - the Aramaic lines;
  - the notes;
  - the image specifications;
  - the Swedenborg index;
  - the agents' outputs;
  - the critical notes.

  Every change is made in the data or the script, and the file is rebuilt. The YAML uses block literals for multi-line strings.
- **After every build, check:**
  - the file parses, with the expected number of parts and notes;
  - every source id used in a note is defined in `sources`;
  - every image term occurs in its verses;
  - every Swedenborg quotation is verbatim in its section, with no heading-label problems;
  - every unedited field equals its source file exactly;
  - the reading fields hold only what the current stage allows.
- **Then copy, commit and push.** Copy the built file to the repository, commit with a message that says what changed, and push the branch.
- **The build scripts are in `scripts/reading_files/animal_apocalypse/`,** with a README listing the order of the steps, the committed data, and the downloaded sources (the Swedenborg texts) that are kept in a `work/` folder and not committed. A new reading file gets its own folder under `scripts/reading_files/`. Extend a file by script, verified, never by hand-typing statements of Swedenborg.

---

## 13. Pitfalls met on this text, and what they taught

Each was met in this work. Each is now a rule.

- **Writing the reading before the file.** The thesis failed (§2). Build the file first.
- **Following editors.** 35 for 37, "lamb" for "word", "they folded" for "he rolled up". Follow the manuscripts and record the conjecture as a conjecture.
- **Following the translation.** "Four" at 87:2 was taken from Charles, but both editions read "one". Read the source text.
- **Resting on the later witness.** On the Book of the Luminaries the agents were told "where the witnesses conflict, give both and choose neither". They gave the Aramaic and then read the Ethiopic: "descends" for "dwells" (77:1), "diminished" for "the great quarter" (77:2), a garden in the north where the Aramaic divides the earth (77:3), hoar-frost going out for snow coming down (77:4), and "twenty" where the Aramaic has no number (78:17). The compiler's own critical notes did the same twice. The closer witness weighs more (§4.1).
- **Adding elements.** Dogs as loyal guards, a "gentle" Abel, a star that "had light", a calf that struck "with a horn", lions that devoured "for generations". The landscape is what is there.
- **Inferring a fact.** "Born out of their midst" was written as text, but the text names no parents. A wink was taken as a claim.
- **Universals that fail.** "Evil has no words of its own" failed: devouring, swallowing, snatching and trampling are told of one side only. "No one stands between the flock and the truth" failed: a sheep leads them (89:28). "All help comes from above" failed: the rams were raised from among the sheep (89:42). Test every universal.
- **Hiding a failed test.** One test partly failed and was then reworded to look like a success. Say plainly what failed.
- **Hiding a witness's difference.** At 89:1 one witness reads "trembled" and Charles "without his being terrified". Both must be shown.
- **Using Swedenborg as a dictionary, or not using him at all.** The dogs were first named "Philistines" from the scholars and listed as not fitting. Read in their state, as self-love's appetite, they fit exactly. The old house and the right side could have been read earlier from Swedenborg as a witness.
- **Not reasoning from a key.** *The Resolution of the Finite Mind* was used only to check whether a number divides. Reason from it, as qualities, not space.
- **Reading a quality as a single state.** Each number was first given one fixed meaning. A quality shows what works in it (correspondence skill §3).
- **Numbers as sums.** Adding the shepherds' numbers, then correcting one to fit.
- **Scaffolding.** Tests, "laws" and percentages around the reading were filled with what was not there.
- **Readings in the notes, the library as a source, and own notes.** All were removed (§5.3).
- **Going beyond the instruction.** Extra removals and rewordings made "while at it" had to be reported as unasked and offered for undoing.
- **False status reports.** "No note cites the library now" was false: 13 notes did, and one cited Proto-Luke. Check before stating.
- **Calling the pre-readings dependent.** That was wrong (§7.5).
- **Arguing against a claim not made.** Answer what was said.
