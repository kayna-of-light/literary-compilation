# Registration 8: replication of the common set on fresh accounts, with general dreams as the control

**Registered 2026-12-22, after test 6 was read and before any account below was drawn.** Later changes go in a dated Deviations section.

## 1. Why a replication
Test 6 found the set RECEIVE, INSPECT, INSTRUCT, RETURNED (two or more of the four) in 66.7% of abduction accounts, 52.6% of near-death accounts and 8.9% of dreams. Three weaknesses are visible.
- **The control was soft.** The Mall World collection gathers dreams about recurring *places*. A general dream collection, full of people who talk, question and instruct, is a harder test.
- **Both coders were the same model**, so agreement (κ 0.90–1.00 on the functions) may overstate reliability. The second coder is now a different model.
- **The topic of messages could not be coded reliably** (κ 0.41 on whether a message concerns the person), so the fourth test of registration 6 carries no verdict, although its figures pointed the predicted way. The code is simplified here to one choice.

## 2. Data
Accounts of 150–700 words, none used in test 6: all remaining eligible abduction cases (43), 60 near-death accounts, 90 dreams from DreamBank (English set, 22,415 dreams; Domhoff and Schneider), at most two per dream series, so that a few prolific dreamers do not dominate. Random draw with a fixed seed (`scripts/sequence_sample_2.py`). Codebook: `scripts/sequence_coding_prompt_2.md`, identical for the five functions; `message_about` replaces the topic list. Second coder: a different model, 60 accounts at random. Analysis keeps accounts coded as one episode with another being or person present.

## 3. Tests and verdict rules
- **R1, the set** (as Q1): two or more of the four functions, abductions against dreams and near-death accounts against dreams, logistic with log word count. Hit: both OR > 1, one-sided Holm p < .05. Miss: either OR ≤ 1.
- **R2, each function on its own**: each of the four is more frequent than in dreams in both records (eight comparisons, one-sided Fisher, Holm over the eight). Hit: all eight in the predicted direction and at least three of four significant in each record. Miss: two or more of the eight in the wrong direction.
- **R3, what the message is about**: among accounts with INSTRUCT, `person` more frequent than `world` in both records (one-sided binomial p < .05 in each). Miss: `world` as frequent or more frequent in either.
- **R4, the order** (as Q2), on the fresh accounts. The pooled figure of tests 6 and 8 is reported without a verdict.
Agreement: a code with κ < 0.60 carries no verdict.

## 4. What this cannot show
Reception, examination, instruction and discharge also describe a hospital admission. The test separates these records from dreams. It does not separate them from every institution people know, and a reader may hold that memory of such institutions supplies the form.

## Deviations
- 2026-12-22, before any coding: 60 dreams were drawn, not 90. The 6,000 dreams fetched come from 30 series, and the cap of two per series leaves 60. The cap was kept because it protects the control from a few prolific dreamers.
