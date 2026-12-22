# Registration 6: one sequence in two records, with dreams as the control

**Registered 2026-12-22, before the sample is drawn or any account is coded.** Later changes go in a dated Deviations section.

## 1. The question
The author's proposal (2026-12-22): beneath their imagery, near-death experiences and abductions are one passage. A person's state changes; someone receives and calms them; they are looked over; they are among what is like them; they are told something about how to go on; they cannot stay and are returned. "The same sequence" is an easy claim to satisfy, because many stories contain a meeting and a return. It means something only if narratives of another kind of altered state do not show it equally. Dreams are the control.

## 2. Where the prediction is in the text
- **Received and calmed**: angels sit at the head of the one who is waking, silent, and hold him in peaceful thought (*Heaven and Hell* §449); angelic spirits at the head "fear lest their approach and influx should cause man to perceive the least pain or anxiety" (*Earths in the Universe* §73).
- **Looked over**: "the angels to whom the office of searching is assigned look into his face, and their search extends through the whole body, beginning with the fingers of each hand" (*HH* §463); spirits "draw out of the man's memory all the things that he has done or thought" (*EU* §72).
- **Told how to go on**: the instructing spirits "teach them how they ought to live" (*EU* §73); the spiritual angels "teach him about the things of the other life" (*HH* §450).
- **Order**: reception comes first (*HH* §449); examination comes before instruction (*EU* §§72–73). The place of being among one's like is not fixed by the text relative to the examination (*HH* §450 has it early, §§499–511 late), so no order is predicted for it.
- *HH* §491 says some skip whole states. Missing steps are therefore not a miss; only a wrong order, or an equal showing in dreams, is.

## 3. Data
Accounts of 150–700 words: 80 abduction cases (Bullard 1987 vol. 2, being present, motif codes and bibliography stripped), 80 near-death accounts (NDERF and IANDS, pooled), 110 dream accounts (the Mall World collection, structured-data-analysis `data/mallworld/`; more, because some posts describe no single dream). Random draw with a fixed seed by `scripts/sequence_sample.py`. Mixed, shuffled and given neutral numbers. Coders receive the codebook only (`scripts/sequence_coding_prompt.md`). A second coder codes a random 60. Analysis keeps accounts coded as one episode with another being or person present.

Codes: RECEIVE, INSPECT, PLACE, INSTRUCT, RETURNED, each yes or no with its position in the account; the object of INSPECT (body, mind, memory or life, moral or spiritual state); the topic of INSTRUCT.

## 4. Tests and verdict rules
- **Q1, the set**: share of accounts with at least two of RECEIVE, INSPECT, INSTRUCT, RETURNED. Logistic with log word count; abductions against dreams, and near-death accounts against dreams. Hit: both OR > 1, one-sided Holm p < .05. Miss: either OR ≤ 1.
- **Q2, the order**: over the pairs RECEIVE before INSPECT, RECEIVE before INSTRUCT, INSPECT before INSTRUCT, each account's share of pairs in the predicted order. Hit: the mean is above one half in both the abduction and the near-death accounts, one-sided signed-rank p < .05 in each. Miss: either mean ≤ one half. Dreams are reported beside them.
- **Q3, the examination looks inward too**: among abduction accounts with INSPECT, the share in which the mind, memory, life or moral state is looked at, not only the body. Hit: 25% or more. Miss: under 10%.
- **Q4, what is said concerns the person**: among accounts with INSTRUCT, more speak of how to live, inner state or the person's own task than of coming world events, in both records (one-sided McNemar p < .05 in each). Miss: world events are as frequent or more frequent in either.
Agreement: a code with κ < 0.60 carries no verdict.

## 5. What was known before registering
Bullard's eight-episode order and its frequencies (vol. 1, pp. 48–52); in the near-death archive, that the elements recur as a set and not in a fixed order (*Sequential Structure in Near-Death Experience* §3.8) and the frequencies of comfort, review, guidance and being sent back. Q2 for near-death accounts is therefore a prediction the library's own earlier result makes doubtful.

## 6. What this cannot show
- Genre cannot be hidden: a coder will recognise an abduction or a hospital. Neutral instructions limit this; they do not remove it.
- Bullard's cases are summaries in his words, the others are first-person texts.
- Shared structure in reports does not show where the experiences take place.

## Deviations
- 2026-12-22, after the run: Q4 printed as a hit by the script, but whether a message concerns the person reached only κ 0.41 between coders, below the floor of 0.60 set in §4. Q4 carries no verdict. It is tested again with a simpler code in registration 8.
