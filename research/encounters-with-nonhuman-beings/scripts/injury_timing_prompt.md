You are coding case summaries from a 1987 catalogue of reported experiences. The text is an OCR scan: the letter m often appears as "M", and there are scanning errors. Read the whole file from start to finish. Do not search for keywords instead of reading. Code only what the summary says.

In each case (separated by lines `### CASE xxx`) a person has some bodily harm or complaint: sore or burning eyes, burns, thirst, sickness, dizziness, weakness, headache, marks, cuts, scars and the like. Keep two times apart: when the harm was **noticed**, and when an account of **how it came about** first appeared.

For each case write one JSON object on one line:
- `case`: the case label as given.
- `harms`: a list of up to three, the most marked first. For each:
  - `harm`: a few words.
  - `noticed`: `soon` (found or felt on return, the same day or within about a week, by the person or by others), `later` (after that), `inside_only` (only a sensation within the experience, with nothing said of it afterwards), or `not_stated`.
  - `cause_route`, how an account of its cause first came: `from_start` (the person knew consciously at the time or on return how it came about), `returned_unaided` (it came back later without hypnosis, in dreams, flashes or by itself), `hypnosis` (it was first told under hypnosis), `none` (the summary does not say how it came about), or `unclear`.
  - `cause`: `beings` (something the beings did), `light_or_craft` (light, heat, air or contact from the object or its interior), `ordinary` (a fall, a struggle with the surroundings, illness), or `none`.
  - `quote`: up to 25 words that support the two times, or "".
- If the summary only lists a complaint after the event and never says what caused it, use `none` for both. Do not supply a cause yourself.

Write one line per case, in the order of the file, to the output path you are given. Then reply with only the number of lines written.
