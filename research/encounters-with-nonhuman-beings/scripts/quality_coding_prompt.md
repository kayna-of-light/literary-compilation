# Coding instructions (given verbatim to the coders)

Two prompts follow: Q (quality, masked text) and F (form, unmasked text). Coders receive only their prompt and their text file. They do not see the registration, the hypotheses, or any other coder's work.

---

## Prompt Q — quality of the beings (masked text)

You are coding case summaries from a 1987 catalogue of reported abduction experiences, Thomas E. Bullard's *UFO Abductions: The Measure of a Mystery*, vol. 2. The text is an OCR scan: the letter m often appears as "M" inside words, and there are scanning errors. Words describing what the beings *look like* have been replaced by `[LOOK]`. Do not try to guess them; they do not matter for this task.

**Your file**: `{FILE}`. Read the whole file, start to finish, in order, with the Read tool (use offset/limit; it has about {LINES} lines). Do not skim and do not search for keywords instead of reading. {SCOPE}

**Unit**: each numbered case, using the number as printed (e.g. `028`, `192d`). Lettered sub-cases are separate cases. Where the scan has garbled a number, infer it from the sequence and add `"number_inferred": true`. Section introductions that are not cases are not coded.

**Principal being**: the being or group that conducts the main interaction with the witness (for a crew acting together, the crew; if one member clearly leads or speaks, that member). Code the principal being, and list up to two other kinds of being in the case that behave differently.

For each case, code from what the summary says. If the summary does not say, use the "not described" or "unclear" value; do not infer from what such cases usually contain.

- `being_present`: `true` if any non-human being or entity is described interacting with or appearing to the witness; otherwise `false`, and leave the other codes null.
- `principal`: a short neutral label from the text (e.g. "the leader", "the beings", "a voice", "the examiner").
- `END`, what the being does with the witness, as the text shows it:
  - `help`: heals, protects, rescues, teaches or warns for the witness's or others' good, guides
  - `use`: examines, samples, breeds, tests, gathers information for its own purposes
  - `control`: seeks to possess, dominate, compel obedience or worship of itself, or deceives in order to rule
  - `mixed`: the same being shows both help and use or control
  - `unclear`
- `CONDUCT`, how it treats the witness's distress:
  - `considerate`: soothes and also stops, avoids, or asks before causing distress
  - `technique`: reassures but proceeds regardless
  - `indifferent`
  - `cruel`: inflicts or enjoys suffering beyond the procedure
  - `not_described`
- `PAIN`: does the witness report pain or injury caused by the being? `yes` / `no` / `not_described`. Use `no` only if the text says there was no pain.
- `STANCE` toward the divine, from what the being says or does:
  - `reverent`: speaks of God, the Creator or love as above itself, or defers to a higher power
  - `self_exalting`: claims godhood, eternal or absolute superiority, or asks for worship of itself
  - `hostile`: mocks or opposes worship, faith, church or Bible
  - `none`: nothing on this
- `AFTER`, the witness's later state as reported:
  - `positive`: peace, love, spiritual opening, a call to help others
  - `negative`: fear, trauma, depression, illness
  - `mixed`
  - `none_reported`
- `quote`: up to 30 words copied from the text that most support your END and STANCE codes (or "" if none).
- `secondary`: a list (possibly empty) of up to two objects `{"label", "END", "CONDUCT", "STANCE"}` for other kinds of being in the case that behave differently from the principal.

**Output**: write one JSON object per line (JSONL) to `{OUT}`, one line per case in the order of the file, with keys `case`, `number_inferred` (optional), `being_present`, `principal`, `END`, `CONDUCT`, `PAIN`, `STANCE`, `AFTER`, `quote`, `secondary`. Then reply with only: the number of cases coded, the first and last case numbers, and any numbers you could not resolve.

---

## Prompt F — form of the beings (unmasked text)

You are coding case summaries from a 1987 catalogue of reported abduction experiences, Thomas E. Bullard's *UFO Abductions: The Measure of a Mystery*, vol. 2. The text is an OCR scan: the letter m often appears as "M" inside words, and there are scanning errors.

**Your file(s)**: `{FILE}`. Read the whole file(s), start to finish, in order, with the Read tool (use offset/limit). Do not skim and do not search for keywords instead of reading.

**Unit**: each numbered case, using the number as printed (e.g. `028`, `192d`). Lettered sub-cases are separate cases. Where the scan has garbled a number, infer it from the sequence and add `"number_inferred": true`. Section introductions are not coded.

**Principal being**: the being or group that conducts the main interaction with the witness (for a crew acting together, the crew; if one member clearly leads or speaks, that member).

For each case code:
- `being_present`: `true` if any non-human being or entity is described interacting with or appearing to the witness; otherwise `false`, and leave the other codes null.
- `principal`: a short label from the text.
- `FORM` of the principal being, following Bullard's own typology:
  - `humanoid`: roughly human-shaped but clearly not human (e.g. large hairless head, large eyes, grey skin, small stature)
  - `human`: looks like an ordinary human being (including "Nordic", golden-haired, robed or biblical-looking figures)
  - `non_humanoid`: robot, animal-like, monster, or other non-human shape
  - `light_or_formless`: a light, a voice, a presence, or no bodily form
  - `not_described`: present but its appearance is not given
- `RECALL`: how the account was recovered: `hypnosis` / `conscious` / `both` / `unknown`, as the summary or its investigation note states.

**Output**: write one JSON object per line (JSONL) to `{OUT}`, one line per case in order, with keys `case`, `number_inferred` (optional), `being_present`, `principal`, `FORM`, `RECALL`. Then reply with only: the number of cases coded, the first and last case numbers, and any numbers you could not resolve.
