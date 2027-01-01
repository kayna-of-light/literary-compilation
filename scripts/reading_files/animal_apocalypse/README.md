# Build scripts: the Animal Apocalypse reading file

These scripts build `research/animal-apocalypse-in-correspondence/reading.yaml`. The method is in `.claude/skills/correspondential-reading-workflow/SKILL.md`, which rests on `.claude/skills/correspondence/SKILL.md`.

The reading file is generated. Do not edit it by hand: change the data or the scripts here, rebuild, check, and copy the result.

## Layout

| Folder | What it holds |
|---|---|
| `paths.py` | `ROOT` (this folder) and `WORK` (downloads and generated files, not committed; `./work` by default, or the folder in `READING_WORK`) |
| `sources/` | `LIT1340EnochE.xml`, the TEI file of 1 Enoch from Beta maṣāḥǝft (CC BY-SA 4.0; editions 2 and 1, the latter Dillmann 1851), and `charles_apot_ch83-90.txt`, Charles's translation of chapters 83–90 from *The Apocrypha and Pseudepigrapha of the Old Testament* (1913), the public-domain CCEL electronic text |
| `ethiopic/` | `ext.py` and `v.py` read the TEI file (edition 2 by verse, Dillmann by chapter); `dump_dillmann.py` writes Dillmann's chapters to `WORK/geez/` |
| `build/` | `parts.py` and `fix_parts.py` cut Charles into the 23 parts and restore the manuscript order (`parts.json`, `parts2.json`); `dill.py` divides Dillmann into verses by word alignment (`dill.json`); `aram.py` holds the preserved Aramaic letters; `build_yaml.py` builds the file; `prepare_agent_inputs.py` writes the agents' input files |
| `swedenborg/` | `swed.py` (index of *Arcana Coelestia*, *Apocalypse Explained*, *Heaven and Hell*), `build_corpus.py` (index of the other theological works and the *Spiritual Diary*), `allidx.py` (lookup by work and section) |
| `images/` | `p1.py`–`p4.py`: the image lists per part, with the chosen statements and rule statements of Swedenborg; `core.py`: the older resolver; `check.py`: every image term occurs in its verses; `verify2.py`: every quotation is verbatim in its section |
| `pre_reading/` | `PROMPT.txt` given to the 23 pre-reading agents, and their readings, unedited (`out_XX.md`) |
| `critical_notes/` | `notes.py`: the compiler's critical notes on the pre-readings |
| `full_reading/` | `PROMPT.txt` given to the agent that wrote the full critical reading. Its output served only as an independent second view for the final reading and is not kept |
| `final_reading/` | the final reading per part (`part_XX.md`) and `qcheck.py`, which checks every quotation of Swedenborg in it against his text |

## What is not committed, and where it comes from

Put these in `WORK` (the folder names are the ones the scripts expect):

- `WORK/ae/`: the Swedenborg Foundation Standard Edition PDFs of *Arcana Coelestia* (12 volumes) and *Apocalypse Explained* (6 volumes), converted with `pdftotext` to `ac01.txt` … `ac12.txt`, `ae01.txt` … `ae04.txt`, `aex05.txt`, `aex06.txt`. The PDFs are at `https://swedenborg.com/wp-content/uploads/2013/03/swedenborg_foundation_<name>.pdf`. They are under copyright and are not committed.
- `WORK/hh/hh.txt`: *Heaven and Hell*, used only by `swed.py` for the older index. The quotations of *Heaven and Hell* in the file come from the Standard Edition in `WORK/sw/`.
- `WORK/sw/`: the other Standard Edition PDFs, converted to text, under the names listed in `swedenborg/build_corpus.py` (`FILES`); *Divine Love*, *Divine Wisdom* and *Concerning the Lord and the Holy Spirit* are read from `WORK/ae/aex06.txt`.
- `WORK/sw/ia/`: the *Spiritual Diary* (Bush, Smithson and Buss), Internet Archive OCR texts `worksswedenborg31swed`–`34swed` saved as `w31.txt`–`w34.txt` and `in.ernet.dli.2015.62049` saved as `62049.txt`; and the *Summary Exposition of the Prophets and Psalms* (1896), `worksswedenborg35swed`, saved as `w35.txt`.
- Milik's edition of the Aramaic fragments (1976) is under copyright and is not needed to build: `build/aram.py` holds only the letters preserved on the fragments, read from his transcriptions.

## Build

```bash
cd scripts/reading_files/animal_apocalypse
python ethiopic/dump_dillmann.py      # Dillmann's chapters -> WORK/geez/
python build/dill.py                  # Dillmann by verse -> build/dill.json
python build/parts.py && python build/fix_parts.py   # Charles by part -> build/parts2.json
python swedenborg/swed.py             # -> WORK/swed.pkl (once)
python swedenborg/build_corpus.py     # -> WORK/sw/corpus_sf.pkl (once)
python build/build_yaml.py            # -> WORK/reading.yaml
python images/check.py                # image terms occur in their verses
python images/verify2.py              # Swedenborg quotations verbatim, labels checked
python final_reading/qcheck.py        # Swedenborg quotations in the final reading
cp work/reading.yaml ../../../research/animal-apocalypse-in-correspondence/reading.yaml
```

`build/dill.json` and `build/parts2.json` are committed, so the first three steps are only needed when the sources change.

The agents' input files: `python build/prepare_agent_inputs.py pre` (one part file each, without the reading fields, plus the source text of the whole vision) and `python build/prepare_agent_inputs.py full` (the whole file without the final reading, split by part).

## Checks on the committed state

The scripts here rebuild the committed `reading.yaml` byte for byte from the committed data and the files in `WORK`. `images/check.py`: 403 images, no problems. `images/verify2.py`: 349 checks verbatim, 0 failures, 345 distinct quotations. `final_reading/qcheck.py`: every quotation of Swedenborg in the final reading found; the six remaining flags are quotations of the vision itself, which the script also catches.

In the corpus index, *Arcana Coelestia* §§6–31 and *Apocalypse Explained* §§1–20 were merged under one number (AC 31, AE 20), because the Genesis 1 and Revelation 1 verse lines that open those volumes carry the same numbers. `swedenborg/allidx.py` now replaces those headings by the real section headings, and `images/core.py` takes those sections from it. The statement on heaven and earth, earlier labelled AC 31, is now cited by its real section, AC 16.
