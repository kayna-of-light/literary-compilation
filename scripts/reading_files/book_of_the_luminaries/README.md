# Build scripts: the Book of the Luminaries reading file

These scripts build `research/book-of-the-luminaries-in-correspondence/reading.yaml` (1 Enoch 72–82). The method is in `.claude/skills/correspondential-reading-workflow/SKILL.md`, which rests on `.claude/skills/correspondence/SKILL.md`.

The reading file is generated. Do not edit it by hand: change the data or the scripts here, rebuild, check, and copy the result.

## Layout

| File or folder | What it holds |
|---|---|
| `paths.py` | `ROOT` (this folder), `WORK` (generated files, not committed; `./work` by default, or the folder in `READING_WORK`), `ETH_XML` (the Beta maṣāḥǝft TEI file of 1 Enoch, shared with the Animal Apocalypse scripts in `../animal_apocalypse/sources/`, CC BY-SA 4.0) |
| `sources/charles_apot_ch72-82.txt` | Charles's translation of chapters 72–82 (APOT vol. 2, 1913), the public-domain CCEL electronic text with its HTML tags removed |
| `ethiopic/ext.py` | reads edition 2 by verse and Dillmann 1851 (edition 1) by chapter from the TEI file |
| `build/dill.py` | divides Dillmann into the verses of edition 2 by word alignment, checks that the verses rejoin to his chapter text exactly, and writes `build/dill.json` |
| `build/charles.py` | removes the margin verse numbers and scan errors from Charles and cuts him into the 20 parts (`build/parts.json`) |
| `build/aram.py` | the letters preserved on the Qumran fragments (4QEnastr^b, 4QEnastr^c by verse; 4QEnastr^d after 82:20), read from the page images of Milik 1976, and the list of fragments per part |
| `build/greek.py` | the letters preserved on P.Oxy. XVII 2069 fr. 3, read from the page image of Hunt 1927, and the list of Greek witnesses per part |
| `build/notes.py` | the notes per part and on the whole text (stage 3): what researchers wrote, with source and page, and the comparisons of the witnesses; a note listing Charles's square brackets is made from `build/parts.json` |
| `images/parts.py` | the images and elements of each part (stage 4): the Ethiopic term, its gloss, the keys of Swedenborg's statements and of the rules that apply, and Aramaic or Greek forms; verses are found by `images/imglist.py` unless given |
| `images/statements.py` | Swedenborg's statements (`STAT`) and rule statements (`RULES`), each cut word for word from its section by `images/sw.py` |
| `images/sw.py` | looks up a work and section in the Swedenborg corpus index built by the Animal Apocalypse scripts (`scripts/reading_files/animal_apocalypse/swedenborg/allidx.py`) |
| `images/imglist.py` | assembles the image lists and checks terms, verses and keys |
| `images/check.py`, `images/verify.py` | check the built file: every term in its verses; every quotation verbatim in its section, with no later section heading before it |
| `build/prepare_agent_inputs.py` | writes the input files for the reading agents into `WORK/pre_reading/` (one file per part, and `text.yaml` with the whole text) or `WORK/full_reading/in/` |
| `pre_reading/PROMPT.txt`, `pre_reading/out_XX.md` | the instructions given to the 20 pre-reading agents (stage 5), and their readings, which `build/build_yaml.py` puts unedited into `pre_reading.text` |
| `critical_notes/notes.py` | the compiler's critical notes on each pre-reading (stage 6), as (ref, note), which `build/build_yaml.py` puts into `pre_reading.notes`; notes beginning "Checked:" report a search of both Ethiopic editions or a check on Dillmann's printed page |
| `full_reading/PROMPT.txt` | the instructions given to the one agent that wrote the full critical reading of the whole book (stage 7); its output was a working aid for the compiler and is not kept |
| `final_reading/part_XX.md` | the final reading of each part (stage 8), written by the compiler, which `build/build_yaml.py` puts into the `reading` field |
| `build/build_yaml.py` | builds the file into `WORK/reading.yaml` and checks it |

## Not committed

The Swedenborg corpus (Standard Edition PDFs converted to text, and the index files `swed.pkl` and `sw/corpus_sf.pkl`) is not committed. It is the one built by the Animal Apocalypse scripts; see `scripts/reading_files/animal_apocalypse/README.md`. `paths.py` points to its folder (`SW_WORK`; set `SWEDENBORG_WORK` to use another).

Milik's edition of the Aramaic fragments (1976) is under copyright and is not needed to build: `build/aram.py` holds only the letters preserved on the fragments. The page images were read from the Internet Archive PDF `MILIKEnochInAramaicQumranCave4`. Hunt 1927 (Internet Archive `oxyrhynchuspapyrunse_81`) and Dillmann 1851 (Internet Archive `bub_gb_DigVAAAAQAAJ`) were read from their scans.

## Build

```bash
cd scripts/reading_files/book_of_the_luminaries
python build/dill.py          # Dillmann by verse -> build/dill.json
python build/charles.py       # Charles by part -> build/parts.json (prints every number removed)
python build/build_yaml.py    # -> work/reading.yaml, with checks
python images/check.py        # image terms occur in their verses
python images/verify.py       # Swedenborg quotations verbatim, labels checked
python build/prepare_agent_inputs.py pre   # inputs for the pre-reading agents
python build/prepare_agent_inputs.py full  # inputs for the full-reading agent
cp work/reading.yaml ../../../research/book-of-the-luminaries-in-correspondence/reading.yaml
```

`build/dill.json` and `build/parts.json` are committed, so the first two steps are only needed when the sources change.

## Checks

`build/dill.py`: every chapter of Dillmann rejoins exactly from its verses; it lists the verses that do not end in a full stop (none). `build/build_yaml.py`: 20 parts, 154 verses, every verse of edition 2 present once and unchanged, every Aramaic line placed. It also checks that every source id named in a note is in the source list. The notes were further checked by script: every Ge'ez word quoted in a note occurs in the verse in one of the two editions (or, where the note names a page of Dillmann's print, was read there), and every quotation of a researcher was compared with the text of the source; the differences found were OCR noise in the scans, which were then read by eye. `images/check.py`: 718 images, no problems. `images/verify.py`: 249 distinct quotations, all verbatim, no heading flags; 76 images have no statement. The final reading (stage 8) was checked by script: every quotation of Swedenborg followed by a citation was compared with the text of that section (473, all word for word; the 38 citations without a quotation are paraphrases, each compared by hand with its section); every Ge'ez word occurs in one of the two editions or in an image term (except two dictionary forms of words that do); every Aramaic letter group occurs in the Aramaic of the file.

In the corpus index, *Arcana Coelestia* §§6–31 and *Apocalypse Explained* §§1–20 are merged under one number (AC 31, AE 20), because the Genesis 1 and Revelation 1 verse lines that open those volumes carry the same numbers. The shared index (`scripts/reading_files/animal_apocalypse/swedenborg/allidx.py`) now replaces those headings by the real section headings found in the merged text, so that every number resolves to its own section, in lookups and in search results. Four statements that had been labelled AC 31 or AE 20 are now cited by their real sections: AC 16 (heaven and earth), AC 22 (morning), AE 9 (three) and AE 10 (to testify). Its claims that a word stands "only" in given verses, or first in a verse, were searched in both editions by root.
