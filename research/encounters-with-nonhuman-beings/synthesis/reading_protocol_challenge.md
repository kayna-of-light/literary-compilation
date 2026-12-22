# Reading protocol: does a being give way when it is challenged?

**Written 2026-12-22, before any passage found by the search was read.** Only counts had been seen. It follows from `reading_disguise_findings.md`, where a form seemed to give way when the person *did* something (asked, refused, stopped going along) and not when they only knew. That was noticed afterwards, in the accounts it describes. Here it is tested on others.

## Accounts
`scripts/challenge_search.py`, wording fixed with this protocol: someone asks a being who or what it is; or commands it, refuses it, or calls on God, with a word for a dark being within 1,000 characters. All passages are read. Left out: the 70 accounts already read for the two earlier questions, and 7 other copies of them (`assets/challenge_excluded.json`).

**Kept**: inside an experience the teller reports, the person acts towards a being that is present. Not kept: ordinary people, prayers with no being present, dreams told as dreams, opinions, and refusals of the *return to the body* (these are refusals of a message, not of the being).

**Baseline**: 60 accounts drawn at random (seed 20261222) from those with at least three words for a dark being that the search did not find. Where a harmful being is present and the person does not act, how the encounter ends is recorded. If the person turns out to act, in words the search missed, the account joins the main group and is marked.

Each encounter is read from the being's first appearance to its end.

## Read from each encounter
1. **Act**: asks who it is; refuses; commands; calls on God. The first is taken if there are several, and the others noted.
2. **Quality**, as shown before the act: *harmful* (attacks, threatens, holds, torments, or is met as evil), *kind*, *unclear*.
3. **False form**: does the account say the form or identity is not the being's own?
4. **What is told next**:
   - *gives way*: its form changes or its true nature shows; or it lets go, backs off, flees, vanishes;
   - *answers*: it replies and stays as it was;
   - *unchanged or worse*: it goes on, or attacks harder;
   - *rescue*: another being or light comes and ends it;
   - *ends*: the person is back in the body or elsewhere, and nothing is told of the being;
   - *not told*.

*Rescue* and *ends* are not counted as giving way. They are reported beside it, because after a prayer a rescue may be the answer.

## Verdicts, fixed now
- **C1, false forms.** Where a being with a false form is challenged, it gives way in more than half.
- **C2, harmful beings.** Where a harmful being is refused, commanded, or God is called on, it gives way in more than half of the encounters whose outcome is told.
- **C3, contrast.** Harmful beings give way more often than kind ones when challenged (Fisher's exact test, one-sided, p < .05). Without this, giving way would only be how such stories go on after any question.
- **C4, baseline.** Harmful beings give way more often when challenged than when the person does not act (same test).

Fewer than ten encounters for C1 or C2, or fewer than ten on either side for C3 or C4: **too few to say**. C3 and C4 are corrected for two tests (Holm).

## Limits known in advance
One reader, who knows the idea. People who resisted and were freed may be likelier to tell it than those who were not. The baseline does not remove that.

## Addition, 2026-12-22, after reading the first 60 baseline accounts
They hold 8 encounters or fewer with a harmful being towards whom the person does not act, under the ten the rule asks for. Exactly 60 more are drawn from the same pool with the same generator (`challenge_baseline.py --second`), and no further. All of both draws count. The outcomes of the first draw were known when this was decided.
