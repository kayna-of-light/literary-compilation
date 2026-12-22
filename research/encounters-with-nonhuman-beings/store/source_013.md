# Source 013 — What the alien-form beings do: coded functions (exploratory result, then registered test: Miss)

**Data**: the 30 NDE accounts of source 006/010 in which beings or places appear in "alien" form inside the experience, matched to their coded records (`nd.load_frame()`). **Script**: `scripts/alien_form_functions.py`, run 2026-12-21. **Status**: exploratory; the 30 were selected by one reader; not registered; not yet in a `structured-data-analysis` notebook.

## Result
| Function | Alien-form accounts (n = 30) | All other records | Crude OR | Length-adjusted OR (95% CI) |
|---|---|---|---|---|
| Guidance received | 23 (77%) | 51.3% | 3.12 | 1.76 (0.74–4.19), p = 0.20 |
| Teaching | 13 (43%) | 11.6% | 5.82 | 2.41 (1.11–5.23), p = 0.026 |
| Telepathic communication | 19 (63%) | 26.8% | 4.72 | 2.16 (0.98–4.72), p = 0.055 |

- 14 of the 30 also contain a light being (`has_light_being`). The coder filed the alien-form beings mostly under "other" in `being_identifications`.
- Overall valence: mixed 18, incredibly pleasant 10, pleasant 1, neutral 1.
- The accounts are long (mean 2,975 words vs 1,147), which is why the crude ratios shrink after adjustment.

## Reading
- Inside NDEs, accounts with beings in alien form carry the functional signature of encounters with a divine figure or presence: more teaching and more telepathy than the archive at large, of the same size as the Being-of-Light contrast (teaching adj OR 1.96, telepathy 1.53; *The Being of Light* §3.4). Constant state, variable form, at the level of function.
- Limits that decide how far this goes: functions are coded **per account, not per being** (*The Being of Light* §4.5 names this schema limit), so the teaching may come from another being in the same account — and 14 of 30 also have a light being; n = 30; one reader chose the accounts. To test it properly: register the prediction, have a second reader select the alien-form encounters blind to the coded functions, and code functions per being.

## Registered test (2026-12-21): the exploratory result does not hold
`structured-data-analysis/projects/nde/notebooks/11_encounter_form_and_earth_alienation.ipynb` (branch `claude/gracious-meitner-64ywed`; plan committed before analysis, commit "Register notebook 11 …").
- Selection by a rule no reader applies: the extraction model's own `other_being_detail` uses alien / extraterrestrial / ET / UFO / spaceship / spacecraft / star-being vocabulary — **20 records** (12 of them among the 30 above).
- Comparison group: records with any being that do not meet the rule (n = 3,761) — the right comparison, since any being encounter raises teaching and telepathy.
- Teaching 3/20 (15.0%) vs 18.9%: adjusted OR 0.56 (0.16–2.02), Holm p = .38. Telepathy 6/20 (30.0%) vs 41.2%: adjusted OR 0.46 (0.17–1.25), Holm p = .26. **Registered verdict: Miss.**
- Re-checked: the reader-selected 30 against the same comparison group give teaching adj OR 1.60 (0.74–3.46, p = .23), telepathy 1.31 (0.60–2.86, p = .49). The exploratory "signature" came from comparing with *all* records, not from the beings.

## What stands
- No evidence that alien-form beings carry a *stronger* teaching/telepathy signature than other beings, and none that they carry a weaker one: the intervals are wide (n = 20). They function, as far as these codes can tell, like the other beings met. The claim "same signature as the Being of Light" is withdrawn.

> **Corrected 2026-12-22.** The thirty were read whole for `synthesis/reading_surroundings_findings.md`. In 24 a being, place or craft called alien (or grey, star being) is inside the experience; 2 are doubtful (Beverly B 2945, Suzanne B 239); 4 do not fit (the anonymous freeway account, Ron A 916, Claudine 8798, Sam K 9347). "About 30" should read "about two dozen".
