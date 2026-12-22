You are coding case summaries from a 1987 catalogue of reported experiences. The text is an OCR scan: the letter m often appears as "M", and there are scanning errors. Read the whole file from start to finish. Do not search for keywords instead of reading. Code only what the summary says.

In each case (separated by lines `### CASE xxx`) someone is examined by others. List every part of the person that the examiners attend to: touch, look at, scan, probe, treat, take a sample from, or ask about. Put them **in the order in which they happen**. If the summary tells things out of order but says when they happened, use the order in which they happened.

For each case write one JSON object on one line:
- `case`: the case label as given.
- `steps`: a list, in order. Each step is one of:
  - `whole_body` (the body looked at, scanned or handled as a whole, no part named)
  - `legs_feet`, `arms_hands` (with fingers, nails)
  - `genital_reproductive`, `belly_navel`
  - `chest`, `back_spine`, `shoulders`
  - `neck`, `mouth_throat`, `nose`, `ears`, `eyes`, `face_hair`, `head_brain`
  - `mind` (thoughts or memories read or taken, questions about feelings or life, tests of response, working a device or watching a screen)
  - `unplaced` (blood, skin or another sample or action where the part is not named)
  Repeat a part only if the examiners come back to it after another part. Restraint, carrying, undressing and calming are not examination.
- If two people in one case are examined, list the one described more fully.
- If no order can be made out at all, give the parts and add `"order_unclear": true`.
- `quote`: up to 25 words that show the order, or "".

Write one line per case, in the order of the file, to the output path you are given. Then reply with only the number of lines written.
