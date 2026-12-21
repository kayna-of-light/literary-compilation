# Registration: the quality of the beings against their form

**Registered 2026-12-21, before any case is coded.** This file is committed alone. Nothing in it may be changed after coding begins. Deviations go in a dated section at the end, with the reason.

## 1. What is being tested, and where the prediction is in the text
Source: Swedenborg, *Earths in the Universe* (EU), read in full (store/source_016.md). The predictions are the text's own; the project's extensions are not tested here.

| # | Proposition | EU sections |
|---|---|---|
| P-a | A being's quality is known by its influx and sphere, its effect on the one it is with, not by its appearance | §§50, 64, 73, 78 |
| P-b | Pain and fear alone do not mark an evil being; the end served and the relation to the Lord do | §§72–74, 154; §§172–174; §§7, 121 |
| P-c | Beings that claim divinity, or the Lord's sanction for themselves, belong to the love of self and seek dominion | §§70, 94, 174 and n. ddd |
| P-d | Form follows the receiver's memory and state; spirits appear as clouds, globes, dwarfs or as men of the receiver's own world | §§19, 111, 149, 160 |
| P-e | Presence is likeness of state | §§64, 127, 135 |

## 2. Data
- **Corpus A, abduction reports**: every case in Thomas E. Bullard, *UFO Abductions: The Measure of a Mystery*, vol. 2, *Catalogue of Cases* (Fund for UFO Research, 1987), entries 1–270, with lettered sub-cases counted as separate cases as Bullard counts them. Cases in which no being is described are recorded as such and left out of H1–H3. No sampling.
- **Corpus B, NDE accounts (consistency check only, H4)**: the 20 records selected by the rule of notebook 11 (`structured-data-analysis`, branch `claude/gracious-meitner-64ywed`), whose `other_being_detail` uses alien, extraterrestrial, ET, UFO, spaceship, spacecraft or star-being vocabulary. The narrative passage about the being is coded, not the extraction fields.

## 3. Unit and codes
- **Unit**: the case. The coded being is the principal being, the one that conducts the main interaction with the witness. Other kinds of being in the same case are listed (at most two more) with their own codes, but enter only the within-case description, not the tests.
- **Coders**: coder A codes all of corpus A and B. Coder B, independent, codes a random 25% of corpus A (seed 20261221) for agreement. Both are general-purpose subagents given only the codebook below and the case texts. Neither sees this file, the hypotheses or the other's codes. The registrant, who knows the hypotheses, does not code quality.
- **Masking**: the quality codes (END, CONDUCT, PAIN, STANCE, AFTER) are made from case texts in which appearance words are replaced by `[BEING]` / `[LOOK]`, by a script applying this list (case-insensitive, word forms included): humanoid, human-like, human-looking, normal-looking, gray, grey, gray-skinned, Nordic, blond, blonde, hairless, bald, large head, big head, large eyes, big eyes, slanted, wraparound, slit mouth, tall, short, small, little, tiny, dwarf, giant, midget, robot, robotic, monster, reptil-, insect-, mantis, lizard, hairy, furry, feet tall, foot tall, inches tall, ft. tall, angel-like, angelic in appearance. FORM is coded separately from the unmasked text. Masking is imperfect (genre and setting stay visible); the limitation is reported, not corrected after the fact.

**FORM** (unmasked; Bullard's own typology, vol. 1 p. 238): `humanoid` / `human` / `non_humanoid` / `light_or_formless` / `not_described`.

**END**, what the being does with the witness, as the text shows it:
- `help`: heals, protects, rescues, teaches or warns for the witness's or others' good, guides
- `use`: examines, samples, breeds, tests, gathers information for its own purposes
- `control`: seeks to possess, dominate, compel obedience or worship of itself, or deceives in order to rule
- `mixed`: both help and use/control are shown by the same being
- `unclear`

**CONDUCT** toward the witness's distress: `considerate` (soothes and also stops, avoids or asks before causing distress) / `technique` (reassures but proceeds regardless) / `indifferent` / `cruel` (inflicts or enjoys suffering beyond the procedure) / `not_described`.

**PAIN**: does the witness report pain or injury caused by the being? `yes` / `no` / `not_described`.

**STANCE** toward the divine, from what the being says or does: `reverent` (speaks of God, the Creator or love as above itself, or defers to a higher power) / `self_exalting` (claims godhood, eternal or absolute superiority, or asks for worship of itself) / `hostile` (mocks or opposes worship, faith, church or Bible) / `none`.

**AFTER**, the witness's later state as reported: `positive` (peace, love, spiritual opening, a call to help others) / `negative` (fear, trauma, depression, illness) / `mixed` / `none_reported`.

**RECALL**: `hypnosis` / `conscious` / `both` / `unknown`.

## 4. Hypotheses, tests and verdict rules
The family is H1–H3, with one-sided tests in the stated direction and Holm correction. A verdict is **Hit**, **Miss** or **Underdetermined** as defined. If coder agreement (Cohen's κ, coder A vs B on the overlap) on a code a hypothesis uses is below 0.40, that hypothesis is **Underdetermined** whatever the estimate.

**H1 (P-c): self-exalting or hostile beings serve use or control; reverent beings serve help.**
Cases with STANCE ≠ `none` and END ∈ {help, use, control}. 2×2: STANCE (self_exalting or hostile vs reverent) × END (use or control vs help). Fisher's exact test.
- Hit: OR > 1 and Holm-adjusted one-sided p < .05.
- Miss: OR ≤ 1.
- Underdetermined: otherwise, or if either STANCE group has fewer than 5 cases.

**H2 (P-a, P-b): the witness's later state tracks the end served, not pain.**
Cases with AFTER ∈ {positive, negative} (mixed excluded), END ∈ {help, use, control} and PAIN ∈ {yes, no}. OR_end = odds of a positive AFTER for help vs use/control. OR_nopain = odds of a positive AFTER for no pain vs pain. Fisher's exact test for each.
- Hit: OR_end > 1 with Holm-adjusted one-sided p < .05, and OR_end > OR_nopain.
- Miss: OR_end ≤ 1; or OR_nopain significant (two-sided p < .05) and larger than OR_end.
- Underdetermined: otherwise.

**H3 (P-d): form does not fix quality.**
Cases with FORM ∈ {humanoid, human, non_humanoid, light_or_formless} and END ∈ {help, use, control}.
- (a) In every form type with at least 10 cases, both help and use/control occur.
- (b) Cramér's V for FORM × END (help vs use/control), over form types with at least 10 cases, is below 0.30.
- Hit: (a) and (b).
- Miss: a form type with at least 10 cases is 90% or more one end; or V ≥ 0.50.
- Underdetermined: otherwise.
- *Note, so that H3 cannot be read as more than it is*: a moderate association between form and end (V 0.30–0.50) is Underdetermined, not a Miss. Bullard already reports that human-type beings concentrate in his less reliable cases and that non-hypnotic witnesses see the beings as less friendly (vol. 1, pp. 311–313, 322), so form and quality may be linked through the reporting.

**H4 (P-e; consistency check, not a test).** The registrant has read the corpus B accounts (source 010), so a result here is consistency, not confirmation (data repository CLAUDE.md §3). Prediction: the share of `help` among the coded beings is higher in corpus B than in corpus A. The basis is presence by likeness of state (EU §135) with the account of angels attending the dying (*Heaven and Hell* §§449–450, as cited in the library's *The Ontological Transition*; not yet checked against the text). Reported as a difference in proportions with a 95% CI, with no verdict.

## 5. Descriptives reported whatever the outcome
- Counts of each code in corpus A and B.
- END by RECALL (hypnosis vs conscious).
- κ for each code on the overlap.
- Cases where the principal and a secondary being differ in END: the within-case contrast (P-a) that 015 found in 192g, 179 and 200.

## 6. What this cannot show
- The codes rest on Bullard's summaries, not on the witnesses' own words, and on one coder for most cases.
- The beings' quality is coded from reports. Agreement with P-a to P-e shows that the reports are organised as the text predicts, not that the beings are what the text says they are (same-source caveat).
- Corpus A ends in 1985 and is mostly North American and European.

## 7. Files
- Codebook and prompts for the coders: `scripts/quality_coding_prompt.md` (written after this file, and restricted to section 3 of it).
- Masking: `scripts/mask_form_words.py`.
- Case texts: `assets/bullard_vol2_cases/` (not committed; derived from the AFU scan).
- Codes: `assets/quality_codes_A.jsonl`, `assets/quality_codes_B.jsonl`, committed before analysis.
- Analysis: `scripts/quality_vs_form.py`; results in `store/source_017.md`.

## Deviations
Recorded 2026-12-21, after the coders were started and before any code was seen. These settle how section 3 was carried out; none changes a hypothesis, test or verdict rule.
1. **Coder B's sample** was drawn at the level of Bullard's entries: 68 of entries 1–270 (25%), with `random.Random(20261221).sample`, and every case under each sampled entry. The registration did not say entries or cases.
2. **FORM and RECALL** were coded by three further independent coders from the unmasked text, not by coder A. Coder A codes only the quality codes, from masked text. FORM and quality are therefore coded blind to each other.
3. **Bullard's marginal motif codes** (E…, B…, X… etc., which include his own codes for the beings' appearance and behaviour) were stripped from both the masked and the unmasked text before coding.
4. **"Human"** is not on the masking list (the list was registered as written), so descriptions such as "attractive human men with golden skin and hair" stay partly visible in the masked text. Reported as a masking limitation.
5. **Corpus B** coders received the whole masked narratives, with the principal being defined as the being the account calls alien, extraterrestrial, ET, a UFO occupant or a star being. The registration had said "the narrative passage about the being"; giving the whole account removes the registrant's hand from choosing the passage.
6. The catalogue was split into five parts at entry boundaries (entries 1–96, 97–142, 143–179, 180–196, 197–270), each coded by one instance of coder A.
