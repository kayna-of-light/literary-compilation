# Registration 10: when was the harm noticed, and when did the story of its cause appear?

**Registered 2026-12-22, before the case texts are coded for either.** Later changes go in a dated Deviations section.

## 1. The question
Test 5 missed: exposure injury rises with the examination. A look at the same data afterwards showed the link only where hypnosis was used (injured with and without examination: 19% and 17% in conscious recall, 40% and 12% with hypnosis). The author's reading is that something happened to the body, and that how it happened was told later. Two times must be kept apart: when the harm was noticed, and when the account of its cause appeared.

## 2. Data and codes
All Bullard cases with a being present and an injury code: the 58 with exposure injury (A100–A104, A106; the main set) and those with only marks or wounds (A105, A107–A109; reported beside them). Motif codes stripped. New coders see only `scripts/injury_timing_prompt.md`. For each harm: when it was noticed; by what route its cause was first told; what the cause was said to be. A second coder, a different model, codes a random 30.

## 3. Tests and verdict rules (main set, by case)
A case counts as *cause known from the start* if that holds for any one of its harms, which is the strict direction for the prediction.
- **J1, the main test**: among cases whose harm was found on the body or felt after the event, the cause was known from the start in fewer than half. Hit: the 95% Wilson interval lies wholly below 50%. Miss: 50% or more.
- **J2**: where hypnosis was used and the cause is given as the beings, their light or their craft, the cause was first told under hypnosis in more than half. Hit: interval wholly above 50%. Miss: 50% or less.
- **J3**: a cause of that kind is given more often where hypnosis was used than in conscious recall. One-sided Fisher p < .05. Miss: equal or less often.
- **J4, check only**: the harm was noticed without hypnosis. The registrant has read the 35 hypnosis cases and expects most to be so.
Agreement: a code with κ < 0.60 carries no verdict.

## 4. What this cannot show
Timing does not tell a recovered memory from a constructed one. Both arrive late. It shows how often the cause was known at the time and how often hypnosis supplied it. A summary may also omit what the witness knew.

## Deviations
(none)

## Result (2026-12-22; `scripts/injury_timing_test.py`)
**No verdict on J1, J2 or J3.** The coders agreed on when harm was noticed (κ 0.89), but not well enough on whether its cause was known from the start (κ 0.38) or on what the cause was (κ 0.53). The figures, for the record: cause known from the start in 15 of 52 cases (29%, 18–42%); first told under hypnosis in 11 of 22; beings, light or craft given as the cause in 22 of 35 cases with hypnosis and 11 of 19 in conscious recall (p = .47). The last two do not point toward hypnosis supplying the cause.
J4 (check): in 30 of 35 cases with hypnosis the harm was noticed on the body or felt afterwards.

**The fault is in the rule.** A case counted as "known from the start" if that held for any harm, including sensations that existed only inside the experience, such as paralysis. Most of the seven split cases turn on such sensations.

**Exploratory, after the result** (`scripts/injury_recall_and_route_posthoc.py`): of 94 harms found on the body or felt afterwards, 69 (73%) have no cause told at all; in the double-coded cases the two coders give 82% and 85%. By case, no cause is told for any such harm in 10 of 18 conscious and 20 of 30 hypnosis cases; it was first told under hypnosis in 6 of 30. A summary may leave out what the witness knew.
