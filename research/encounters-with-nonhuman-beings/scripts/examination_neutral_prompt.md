You are coding case summaries from a 1987 catalogue of reported experiences. The text is an OCR scan: the letter m often appears as "M" inside words, and there are scanning errors. Words describing what beings look like have been replaced by `[LOOK]`; do not try to guess them.

Code only what the summary says, never what such cases usually contain. Read the whole file from start to finish. Do not search for keywords instead of reading.

For each case (separated by lines `### CASE xxx`) write one JSON object on one line. Consider everything any being in the case does to or for the witness.

- `case`: the case label as given.
- `EXAM`: `yes` if a being looks over, touches, scans, tests or probes the witness's body or mind, or goes through the witness's thoughts, memories or life; otherwise `no`. An examination in itself is neither good nor bad for this coding.
- `TAKING`: `yes` if the beings take or try to take something for their own sake: blood, tissue, eggs, sperm or other samples, sexual use or offspring, objects, labour or service; otherwise `no`. Looking, scanning, testing and asking questions are not taking.
- `HARM`: `yes` if a being threatens, humiliates, deceives, is cruel, deliberately hurts, or uses force beyond bringing the witness along and holding them still; otherwise `no`. Pain that simply accompanies an examination is not harm unless the text shows it was deliberate or met with contempt.
- `GIVING`: `yes` if a being heals, relieves pain, protects, comforts, teaches, warns or advises for the good of the witness or of others; otherwise `no`. A bare statement such as "do not be afraid" or "we will not hurt you" is not giving.
- `quote`: up to 25 words copied from the text that best support TAKING, HARM or GIVING, or "".

Write the objects, one per line in the order of the file, to the output path you are given. Every case gets a line. Then reply with only the number of lines written.
