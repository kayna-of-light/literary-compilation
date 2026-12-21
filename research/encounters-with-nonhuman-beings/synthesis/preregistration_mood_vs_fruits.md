# Registration 3: the witness's mood during the encounter against what it leaves behind

**Registered 2026-12-21, before Bullard's motif codes have been extracted or tabulated for any case.** Committed alone; changes after that go in a dated Deviations section.

## 1. The question
Two results disagree on the grey humanoid. In Bullard's 1987 catalogue, coded blind from what the beings do, it is a user in 73 of 77 cases (017). FREE experiencers rate greys mainly positive more than twice as often as mainly negative (019). An experiencer's overall rating mixes two things: how the encounter felt at the time, and what it left behind. This test separates them.

## 2. Where the prediction is in the text (*Earths in the Universe*, EU)
- **A pleasant state during contact is not given as a mark of quality.** Angelic spirits make the face "cheerful and smiling" by influx (§73); a spirit in self-persuasion "used all his power to persuade them that the Lord was with him", and the others "no longer hindered him" (§94). Both produce a favourable impression at the time.
- **The marks the text gives are the end served and the governance under which a being acts**: chastisers cause pain and fear, yet serve amendment under angels (§§72–74); dominion from love of the neighbour against dominion from love of self, which "wants to have dominion over all others" (§174).
- **Inference, not a statement of the text**: the end served shows in what the encounter leaves in the person afterwards. EU does not state this in so many words. It is the registrant's reading of §§72–74 (amendment as the purpose of the chastisement) and §174, and it is labelled as such.

## 3. Data and codes
- **Unit**: cases of Bullard 1987 vol. 2 in which coder A (`assets/quality_codes_A.jsonl`, committed 0e7142c) coded `being_present` true and END ∈ {help, use, control}. END is the blind coding of what the being does, from masked text with Bullard's codes stripped.
- **Bullard's own motif codes**, printed in the margins of each case (motif key, vol. 2 pp. C-iii, C-xvii–xviii), extracted from the OCR text of that case's segment by script (`scripts/mood_vs_fruits.py`, written after this file):
  - **MOOD+** (control of mood, during the encounter): E300 pacification ("witness calm, euphoric, relaxed"), E301 friendly effect ("senses kindness or feels as if he has known beings a long time"), E302 rapture ("sense of joy, beauty").
  - **AFTER+** (lasting positive): A120 refreshed, A125 chronic illness cured, A130 new intellectual abilities or interests, A131 new spiritual abilities and interests, A133 positive new personality ("more aware and outgoing, more caring").
  - **AFTER−** (lasting negative): A110–A119 (psychological consequences: anxiety, alarm, feeling unclean, secrecy, nightmares, sleep problems, amnesia, possession), A138 negative personality traits, A139 illness because of the encounter.
- OCR variants are normalised (l or I → 1, O → 0, spaces inside a code removed). Codes are counted present or absent per case. A code that OCR places in the next case's segment is misassigned at random with respect to END, which weakens associations rather than creating them.

## 4. Hypotheses and verdict rules
Holm correction over the two tests of H8. One-sided tests in the stated direction.

**H7: the mood during the encounter does not mark the end served.** d = share MOOD+ in help cases minus share MOOD+ in use/control cases.
- Hit: the upper bound of the 90% CI of d is below 0.15 (help cases are not more pacified by more than 15 points).
- Miss: MOOD+ is higher in help cases, one-sided Fisher p < .05, and d ≥ 0.15.
- Underdetermined: otherwise.

**H8: what the encounter leaves behind tracks the end served.**
- (a) AFTER+ is more frequent in help than in use/control cases (OR > 1, Holm-adjusted one-sided Fisher p < .05).
- (b) AFTER− is more frequent in use/control than in help cases (OR > 1, Holm-adjusted one-sided Fisher p < .05).
- Hit: (a) and (b). Miss: either OR ≤ 1. Underdetermined: otherwise.

**Descriptive, no verdict**: among cases with a humanoid principal being (FORM from `assets/form_codes.jsonl`) and END use/control, the shares with MOOD+, AFTER+ and AFTER−. This is the direct look at the greys.

## 5. What this cannot show
- Bullard's codes are his reading of the published reports; aftereffects are recorded only where reports mention them.
- The aftereffect inference in §2 is the registrant's, not the text's. A Hit on H8 supports the inference as a reading of the data; it does not show that EU says it.
- Mood and aftereffects are both reported by the witness; END is coded from the same summaries. The measures are independent in who coded them, not in source.

## Deviations
(none)
