# Source 007 — The project's NDE archive: `earth_alienation`, mission and home (exploratory)

**Data**: the coded NDE dataset (`structured-data-analysis`, `nd.load_frame()`, N = 6,751). **Field**: `earth_alienation` (Q3.5.2, "Sense of not belonging on Earth or being a 'stranger'?"). **Script**: `scripts/earth_alienation.py`, run 2026-12-21. **Status**: exploratory, not registered, not yet in a `structured-data-analysis` notebook; the field's inter-coder reliability has not been measured. Not citable in `data/` until reproduced there.

## Result
- Coded yes or implied in 471 of 6,751 accounts (7.0%, 95% CI 6.4–7.6). (An earlier "30.9% of the 1,526 accounts where the point is stated" is withdrawn: the `no` code behind that denominator does not reproduce; see Reliability below.)
- With **mission commissioning**: 12.3% of commissioned accounts (182/1,480) vs 5.5% of the rest (289/5,271); crude OR 2.42, length-adjusted OR 1.62 (95% CI 1.31–1.99), p < 10⁻⁵.
- With **the spiritual realm identified as home**: 23.0% (266/1,158) vs 3.7% (205/5,593); crude OR 7.84, length-adjusted OR 6.02 (4.90–7.40), p < 10⁻⁶⁵.

## Reading
- The three elements of the Star Seed self-report — not belonging on Earth, a home elsewhere, a mission — cluster in spontaneous NDE accounts. This is the prediction the volunteer-path reading makes (*A Hybrid Model* §3.2; *The Seed and the Sun* §7), found in the data rather than read into it.
- Limits: same-source coding (home and not-belonging may be coded from the same sentences, which inflates the home association); not a pre-registered test; reliability unknown. To become a finding: register it, put it in a notebook, and second-code `earth_alienation` on a random sample.

## Registered test (2026-12-21)
Notebook 11 (`structured-data-analysis`, branch `claude/gracious-meitner-64ywed`), plan committed before analysis: H2 **Hit** — home adj OR 6.02 (4.91–7.38), mission adj OR 1.66 (1.35–2.04), Holm p < 10⁻⁵. Pre-specified checks: stated-only comparison, home 11.39 (8.57–15.13), mission 2.10 (1.62–2.71) — **not to be quoted**, it rests on the `no` code (Reliability below); explicit commissioning only, 1.35 (1.04–1.76), p = .023. Still a reproduction on the data where E2 was first seen; the counting test is P-new (accounts after 2026-12-21).

## Reliability (2026-12-21, notebook 12)
Blind second coding of `earth_alienation` (`structured-data-analysis` notebook 12, branch `claude/gracious-meitner-64ywed`; set C in `projects/nde/validation/`). 30 accounts, 10 from each GPT-5.2 stratum (yes/implied, `no`, `not_mentioned`), drawn with seed 20261221; read in full from the narrative text alone; codes committed (`assets/earth_alienation_blind_second_codes.tsv`, commit `fcdd08a`) before the key was opened.

- **Presence (yes ∪ implied vs the rest)** — the variable of H2's main estimates: 28/30 agree, κ 0.85 in the sample (reliable band). The two disagreements are both on the edge of `implied` and were flagged borderline before unblinding: "I felt like I belonged there" with anger at returning (GPT implied, second coder absent); "I still have difficulty being back in my body … Life has lost its former meaning" (GPT not_mentioned, second coder implied).
- **Three levels** (yes / implied / absent): 26/30, κ 0.73. Two accounts GPT coded `implied` read as explicit: "perhaps I should call here 'unheavenly' … heaven is the normal, correct place to be"; "I felt this whole earthly life was like a pure plague and harassment".
- **`no` vs `not_mentioned` does not reproduce**: all 10 accounts GPT coded `no` are silent on belonging (four categories: 16/30, κ 0.35). Every "where stated" figure is therefore withdrawn; the all-records figures do not depend on it.
- **Population weighting** (positives are over-sampled): agreement 0.92 (bootstrap 0.75–1.00), κ 0.56 (0.22–1.00). The width comes from the `not_mentioned` stratum (77% of records, one disagreement in 10). The second coder's implied prevalence, 14.0% (4.9–30.2) against GPT's 7.0%, suggests GPT may under-code presence in silent-looking long accounts, but 10 accounts cannot settle it. A larger draw from `not_mentioned` is the next step before a prevalence is quoted.

**Standing**: the association (home adj OR 6.02, mission 1.66, explicit commissioning 1.35) rests on a reproducible variable. Same-source coding remains the main limit for the home association.
