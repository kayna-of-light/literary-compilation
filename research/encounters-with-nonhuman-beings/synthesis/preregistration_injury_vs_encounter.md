# Registration 5: is the bodily injury part of the encounter, or beside it?

**Registered 2026-12-22, before any cross-tabulation of the codes below.** Committed before the analysis is run; later changes go in a dated Deviations section.

## 1. The question
Reports of abduction often end with bodily harm: burning eyes, burned skin, thirst, nausea, loss of balance. Three readings make different predictions about it.
- **Literal**: the beings or their craft caused it. Harm should follow what happened on board, above all the examination.
- **Story**: it is an elaboration. Every kind of aftereffect should rise together with how elaborate the report is.
- **Two events** (the author's proposal, 2026-12-22): something physical happened to the body, the person did not recognise it, and a genuine change of state took place at the same time. Harm of the exposure kind should follow signs that something physical was acting at the place, and not how deep the encounter went. What the encounter leaves should be found in the person's inner life.

## 2. Where the prediction comes from
- The encounter is met "as to the spirit", the body "remaining in its own place" (*Earths in the Universe* §§125, 127). A person who enters that state "does not know otherwise than that he is in the same body that he had in the world" (*Heaven and Hell* §461), so a report of bodily presence does not locate the body.
- Bullard states the material without testing it: the physical effects "remain largely irreducible" to psychology (vol. 1, p. 163); the same effects follow close encounters that contain no abduction (pp. 161–162); the personality changes "may then have nothing directly to do with the abduction itself" (p. 165); cures "appear to result from deliberate intervention whereas the harmful effects could be accidental" (p. 150).
- The library's law of the body (*The Surface That Withholds Nothing* §1) allows an interior change to show in the body. The prediction is therefore about exposure-type injury only, not about healing.

## 3. Data
Bullard's own 1987 motif codes, read from the margins of vol. 2 by `scripts/bullard_cases.py`. Unit: the 251 cases with a being present (coder A's `being_present`, committed 0e7142c). Cases without a being are excluded because Bullard admitted many of them (cases 1–31) on the strength of their aftereffects (vol. 2, p. C-1): counting them would build the result in.

| Variable | Codes |
|---|---|
| EXPOSURE (outcome) | any of A100 eyes, A101 thirst, A102 balance or weakness, A103 headache, A104 nausea or illness, A106 burns or blisters |
| INNER (outcome) | any of A110–A113 anxiety, alarm, feeling unclean; A115 nightmares; A130, A131, A133 new interests or better personality; A135, A136 psychic abilities; A138 worse personality |
| OUTER (predictor) | something other than the witness was acted on during the event: any of E400–E409 engine, electrics, radio, watches, meters; E500–E505 animals |
| DEEP (predictor) | at least two of: examination (any X200–X270); message beyond reassurance (any M110–M149); otherworld or theophany (any W or T) |

A300–A316 (watch, car, animals afterwards) are left out of OUTER because they are recorded in the same aftermath section as the outcomes.

## 4. Tests and verdict rules
Logistic models, each with OUTER, DEEP and log segment length.
- **I1**: EXPOSURE rises with OUTER. **I2**: INNER rises with DEEP. One-sided, Holm-corrected over the two. Hit: OR > 1 and adjusted p < .05. Miss: OR ≤ 1. Otherwise underdetermined.
- **I3, the main test (double dissociation)**: D = [b(EXPOSURE, OUTER) − b(INNER, OUTER)] − [b(EXPOSURE, DEEP) − b(INNER, DEEP)], in log-odds. Hit: the lower bound of the 95% bootstrap interval (4,000 resamples of cases) is above 0. Miss: D ≤ 0. Otherwise underdetermined.
- The literal reading predicts EXPOSURE rising with DEEP; the story reading predicts D near 0.

**Descriptive, no verdict**: EXPOSURE against the examination alone; EXPOSURE against the end served (help, use or control); procedure-type marks (A105, A107–A109) against the examination. Healing against the end served is not tested: "heals" is part of the definition of help, so the test would be circular.

## 5. What was known before registering
The registrant knew the totals of each code, the text of about forty cases, and Bullard's chapter VIII. No table of one variable against another had been computed.

## 6. What this cannot show
- Codes record what a report mentions. Length is controlled; an investigator's interest in physical traces is not.
- A link between injury and disturbed engines shows that the two are reported together. It does not identify a cause, and it does not name an agent.

## Deviations
- 2026-12-22, after the first run: the segment of case 270, the last in the catalogue, had run on into the book's index. Corrected in `scripts/bullard_cases.py` and all dependent scripts re-run. No verdict changed.

## Result (2026-12-22, re-run after the correction above; `scripts/injury_vs_encounter.py`)
| Test | Result | Verdict |
|---|---|---|
| I1, exposure injury with outer effects | OR 1.07 (0.51–2.24) | Underdetermined |
| I2, inner aftermath with a deep encounter | OR 1.29 (0.66–2.53) | Underdetermined |
| I3, double dissociation | D = −0.14 (−1.36 to 1.06) | **Miss** |

Injury is more frequent where there is an examination (39 of 113 against 19 of 138), but the longer reports carry both, and with length controlled the link is not established (OR 1.64, 0.81–3.33, p = .17). The first run had given 2.09, p = .037; that figure came from the faulty segment and is withdrawn. The catalogue shows neither that the injury belongs to the encounter nor that it stands beside it.

