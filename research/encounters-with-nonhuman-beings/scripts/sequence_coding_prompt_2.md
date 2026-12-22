You are coding short accounts of unusual experiences. They come from several collections and are mixed. Do not try to work out where an account comes from; it does not matter for the coding. Code only what the text says, never what such accounts usually contain. Read the whole file from start to finish. Do not search for keywords instead of reading.

For each account (they are separated by lines `### ACCOUNT nnn`) write one JSON object on one line:

- `id`: the account number.
- `episode`: `true` if the account narrates at least one specific experience as a course of events; `false` if it only describes a recurring place, asks a question, or comments.
- `other`: `true` if a being, person or presence other than the narrator takes part inside the experience itself. People in ordinary waking life before or after it do not count.
- Five functions. For each give `0` if absent, otherwise its position in the order of events as experienced (1 = first of the five to happen; the same number if two happen together). Use the first occurrence.
  - `RECEIVE`: someone in the experience meets the person and calms, reassures, comforts, or takes gentle charge of them.
  - `INSPECT`: the person is looked over, examined, tested, scanned, read or questioned about themselves by others in the experience, or their memories or life are gone through.
  - `PLACE`: the person is brought into, or arrives in, a place clearly other than the one they started from.
  - `INSTRUCT`: the person is told, taught, shown, warned or given a task that is meant for them to take in.
  - `RETURNED`: the person is sent, brought or told to go back by someone in the experience, or is told they cannot stay.
  Ordinary doctors, nurses, rescuers or relatives acting in the waking world never count for these.
- `inspect_object`: list, any of `body`, `mind`, `memory_or_life`, `moral_or_spiritual`; empty if INSPECT is 0.
- `message_about`: if INSTRUCT is not 0, the one thing the message is mainly about: `person` (how to live, the person's own state, task, choice or future), `world` (coming events for the earth, nations or humanity at large), `beings_or_place` (who the others are, where this is, how things work there), `practical` (where to go, what to do next in the scene), or `other`; `none` if INSTRUCT is 0.
- `quote`: up to 25 words from the text supporting INSPECT, or INSTRUCT if INSPECT is 0, or "".

Write the objects, one per line in the order of the file, to the output path you are given. Every account gets a line. Then reply with only the number of lines written.
