# Registration 9: does the examination read the body from the bottom up?

**Registered 2026-12-22, before the case texts are coded for body parts.** Later changes go in a dated Deviations section.

## 1. The key, fixed before the data
The body is one connected order from top to bottom, and life goes out from what is highest in it to what is lowest. The key is not taken from these reports.
- The Kephalaia lays the body along the cosmos from head to feet, and the *Apocryphon of John* builds it part by part from the head down (*Perfect in All Its Limbs*; *The Body That Waited for Breath*, `data/08_Correspondential_Texts/`).
- Swedenborg, 1758: the head down to the neck is highest, the breast down to the loins and knees is middle, the feet are lowest, "and also the arms down to the fingers. For the arms and hands belong to the lowest parts of man, although at the sides" (*Heaven and Hell* §65). What is thought and willed begins in the brain and is inscribed on the whole body, where it terminates "as in [its] outmosts"; the angels who search a person after death look into the face, "and their search extends through the whole body, beginning with the fingers of each hand" (§463).

**What is inferred and not stated**: that the search, begun at the outermost, goes on upward. The text says where it begins and that it goes through the whole.

## 2. The prediction and its rival
- **Upward**: the examination begins with lower or outermost parts and proceeds toward the head.
- **Rival**: if the reports are built from memories of ordinary medical examinations, the order should run downward, because the ordinary routine goes from head to toe.

## 3. Data and codes
The 122 Bullard cases in which a blind coder found an examination (`assets/examination_codes_1.jsonl`), motif codes and bibliography stripped. New coders see only `scripts/examination_order_prompt.md` and list, in the order of events, each part of the person the examiners attend to. A second coder, a different model, codes a random 40.

Height, fixed here: arms, hands, legs, feet = 1; navel, belly, loins, genitals, reproduction = 2; chest, back, shoulders = 3; head, face, eyes, ears, nose, mouth, neck, brain = 4; mind (thoughts, memories, feelings, questions, tests of response) = 5. Attention to the whole body at once has no height and is left out of the order.

Each case scores the share of its pairs of different heights, by first occurrence, in which the lower part comes first.

## 4. Tests and verdict rules
- **O1, the main test, body parts only** (heights 1–4). Hit: mean above one half, one-sided signed-rank p < .05. Miss: mean at or below one half. Otherwise underdetermined.
- **O2, with the mind added** (heights 1–5). Same rule. **Not blind to the registrant**: Bullard already reports that reproductive, neurological and behavioural examination follow each other in that order (vol. 1, pp. 82, 89–90).
- If the mean is below one half with one-sided p < .05 downward, the rival is supported, and that is reported as such.
- Sensitivity, no verdict: arms and hands left out; conscious recall only; the Hill case left out.
Agreement: if the two coders agree on the order of fewer than 80% of the pairs both report, or κ for the presence of the parts is below 0.60, there is no verdict.

## 5. What was known before registering
The registrant has read the examination in the Hill case (136), which begins about the head, goes down to shoulders, feet and hands, and reaches the navel late. It counts against O1. Bullard's order of examination *types* was known; the order of body parts was not.

## 6. What this cannot show
A summary may group parts for the reader's convenience. An upward order would be what the key leads one to expect; it would not show that the key is the reason for it.

## Deviations
(none)

## Result (2026-12-22; `scripts/examination_order_test.py`)
Agreement: κ 0.94 on the parts, 59 of 59 shared pairs in the same order (second coder a different model, 40 cases).

| Test | Cases with an order | Mean share upward | Up / down / even | Verdict |
|---|---|---|---|---|
| O1, body parts only | 36 | 0.49 | 16 / 17 / 3 | **Miss** |
| O2, with the mind | 50 | 0.53 | 27 / 19 / 4 | Underdetermined |

- The parts of the body are examined in no fixed direction. The rival, head to toe, is not supported either (one-sided p = .46).
- What misses is the inference named in §1, that the search climbs from the outermost part to the mind. The sources state the order of the body and that the search goes through the whole of it; they do not state a direction, and this result does not bear on them.
- Bullard's order of examination *types* (reproductive, neurological, behavioural) does not carry over into an order of body parts, and adding the mind gives only a weak lean.
- Descriptive: the body as a whole is attended to in 72 of the 122 cases, more than any single part; the mind in 36, the head or brain in 30, arms and hands in 24.
