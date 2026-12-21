# Source 017 — Registered test: quality of the beings against their form (results)

**Registration**: `synthesis/preregistration_quality_vs_form.md` (committed f8d49e1 before coding; deviations 063f200 before any code was read). **Codes**: `assets/quality_codes_A.jsonl`, `quality_codes_B.jsonl`, `form_codes.jsonl`, `quality_codes_N.jsonl` (committed 0e7142c before analysis). **Analysis**: `scripts/quality_vs_form.py`, run 2026-12-21; every number below is printed by it.

## Data and coding
- Corpus A: Bullard 1987 vol. 2, all entries 1–270 → 314 cases coded (lettered sub-cases separate; two cases are printed "058" in the original and are kept apart). A being is described in **251**.
- Quality was coded blind by independent coders from text with appearance words masked and Bullard's motif codes stripped; FORM and RECALL by separate coders from the unmasked text. The registrant coded nothing.
- **Agreement** (coder A vs coder B, 71 cases from the 68 sampled entries; 55 with a being): END κ 0.92 (94.5%), CONDUCT κ 0.70, PAIN κ 0.95, STANCE κ 1.00, AFTER κ 1.00, being present κ 1.00. STANCE and AFTER agree perfectly partly because most cases have nothing to code ("none", "none reported").

## Descriptives (corpus A, being present, n = 251)
- FORM: humanoid 135, human 54, non-humanoid 13, light/formless 13, not described 35.
- END: use 101, mixed 27, help 22, control 7, unclear 94.
- CONDUCT: technique 51, indifferent 33, considerate 16, cruel 6, not described 145.
- PAIN reported 61; AFTER negative 66, mixed 24, positive 14, none reported 147.
- STANCE: **coded in 9 of 251 cases** (reverent 5, self-exalting 2, hostile 2).
- RECALL: conscious 106, hypnosis 65, both 52, unknown 27. The share of `use` is higher under hypnosis (37/65) than in conscious recall (33/106), where more cases are `unclear` (53/106).

## Registered verdicts
| | Test | Result | Verdict |
|---|---|---|---|
| H1 | Self-exalting/hostile beings serve use/control; reverent beings serve help (EU §§70, 94, 174) | Self-exalting/hostile: use/control 3, help 1. Reverent: use/control 0, help 3. OR 16.3 (Haldane), one-sided Fisher p = .114, Holm p = .229. Fewer than 5 cases in each stance group | **Underdetermined** |
| H2 | The witness's later state tracks the end served, not pain (EU §§50, 72–74) | n = 21; only one `help` case has a stated aftereffect. OR_end 1.67 (p = 1.0); OR_no-pain 22.2 (two-sided p = .143) | **Underdetermined** |
| H3 | Form does not fix quality (EU §§19, 111, 149, 160) | Humanoid: use/control 73, help 4 (95% one end). Human: use/control 17, help 9. Light/formless: help 4 of 4. Non-humanoid: 4 vs 2. V = 0.385 over the two types with ≥ 10 cases | **Miss** (a form type ≥ 10 cases is ≥ 90% one end) |
| H4 | Consistency check: more `help` in NDE alien-form beings than in abduction beings (EU §135) | NDE 4/6 coded ends (19 accounts with the being; END unclear in 11) vs abduction 22/130; difference 0.50 [0.12, 0.88] | Consistent; not a test |

## What the result says
- **H3 is a registered Miss and stands.** In Bullard's catalogue the form of the principal being goes with what it does: the standard humanoid is almost always a user (73 of 77 cases with a clear end); human-looking beings help in about a third of cases (9 of 26), several of them in the contactee section (223–225); beings of light or without form help in all 4.
- **The derivation of H3 was one-sided, and that is the lesson for the next registration, not a reason to rescore.** Registered P-d took from *Earths in the Universe* only that form follows the receiver's memory and state (§§19, 111, 149, 160). The same text says, as often, that a spirit's appearance corresponds to its own state: the self-styled saints' faces "shine as from fire" of self-love yet are cold (§70); a chastising spirit appears as "a dark cloud, in which were wandering stars [which] signify falsities" (§72); spirits who urge evil appear as "a flying fire" (§77); angels of Jupiter wear "resplendent blue … because they are in that variety of good of love to which this colour corresponds" (§83); a hell's "monstrous faces" (§137); a dusky cloud "changed into a beautiful blue" when its spirits become angels (§149). That is the doctrine of correspondence applied to appearance, and it predicts what H3 found: form tracks quality. Read after the fact, the result is **consistency** with that proposition, not confirmation; it needs its own registration on new data (e.g. Bullard's post-1985 material or other catalogues), stated with both propositions and what would separate them.
- **H1 and H2 cannot be decided from this catalogue.** Bullard's summaries rarely record what a being says about the divine (9 of 251) or a later state of the witness (80 positive or negative). The 9 stance cases point the way P-c predicts (no reverent being coded as use/control), but 9 cases cannot carry a verdict. Note the Andreasson cases (192d, f, g): beings coded `reverent` whose ends are mixed (eye removed and an implant placed, with pain relieved by a hand on the forehead) — the same pattern 015 recorded.
- **Quality differs inside single encounters** in 11 cases: a principal being coded use or mixed with a secondary being coded help (109, 146, 148, 163, 172, 176, 178, 179, 188b, 192g), consistent with P-a.
- **Bullard's own observation fits H3's result through the reporting**: humans concentrate in his less reliable cases, and non-hypnotic witnesses see the beings as less humanoid and less friendly (014). The registration named this as a possible link; the data do not separate it from a correspondence of form and quality.

## Limits
- Codes rest on Bullard's summaries, not the witnesses' words; corpus A ends in 1985.
- Masking does not hide the genre; "human" was not masked (registration deviation 4).
- NDE corpus B: the coder found no alien being in N07 and coded END `unclear` in 11 of 19; H4 rests on 6 accounts.

## Addendum (post hoc, not registered): does recall mode carry the form–quality link?
Prompted by Bullard 1989 (018): hypnosis concentrates the humanoid type. FORM × END by RECALL, from the same codes (`scripts/quality_vs_form.py` inputs; computed 2026-12-21):
- Conscious recall only: humanoid use/control 20, help 2; human use/control 9, help 6 (Fisher OR 6.7, p = .042, two-sided). Light/formless help 1.
- Hypnosis only: humanoid use/control 29, help 2; human use/control 3, help 0.
- Humanoid share of described beings: conscious 45 of 106; hypnosis 47 of 65.
- **Reading**: hypnosis raises the share of humanoids, as Bullard found, but the humanoid–user association is the same in conscious recall. Recall mode does not explain the H3 result away. Post hoc; consistency only.

## Addendum 2 (post hoc, not registered): the contactee section
*From Planets to Constellations* §1.3 (*HH* §249) sets solicited contact apart. Bullard's contactee section (223–227) is solicited contact; four of its five cases are human-looking beings coded `help`. Without it: humanoid use/control 73, help 3; human use/control 17, help 6 (26%); light/formless help 4. The form–quality link holds without the contactees but is weaker for human-looking beings (help 35% → 26%).
