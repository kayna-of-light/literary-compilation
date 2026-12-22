"""Exploratory (not registered): near-death accounts in which beings examine the person's body.
Usage: nde_examined_search.py <structured-data-analysis>. Prints candidate passages for reading by hand."""
import glob
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SDA = Path(sys.argv[1])
fs = sorted(glob.glob(str(SDA / "data/nderf/*.json"))) + sorted(glob.glob(str(SDA / "data/iands/*.json")))
with ThreadPoolExecutor(16) as ex:
    D = list(ex.map(lambda f: (Path(f).stem, json.load(open(f, encoding="utf-8"))), fs))
seen, T = set(), []
for k, d in D:
    s = re.sub(r"\s+", " ", d.get("content") or "")
    if s and s not in seen:
        seen.add(s)
        T.append((k, d.get("title"), s))
print("unique texts", len(T))
AG = r"(?:beings?|entit(?:y|ies)|figures?|aliens?|angels?|guides?|spirits?|creatures?|presences?|they|he|she|it|someone|something)"
VB = r"(?:examin(?:ed|ing|e)|inspect(?:ed|ing)|scann(?:ed|ing)|prob(?:ed|ing)|operat(?:ed|ing) on|perform(?:ed|ing) (?:an? )?(?:operation|surgery|tests?)|r(?:an|unning) tests|check(?:ed|ing) me (?:over|out)|look(?:ed|ing) me over|look(?:ed|ing) (?:right )?(?:through|into) me|stud(?:ied|ying) me)"
P = re.compile(rf"\b{AG}\b[^.!?]{{0,60}}?\b{VB}\b[^.!?]{{0,80}}", re.I)
STAFF = re.compile(r"\b(?:doctors?|nurses?|surgeons?|paramedics?|medics?|EMTs?|physicians?|hospital|ER|ambulance|MRI|CAT|CT|x-?ray|ultrasound|police|specialist|anesthe\w+|dentist)\b", re.I)
n = 0
for k, ti, s in T:
    for m in P.finditer(s):
        ctx = s[max(0, m.start() - 160): m.end() + 160]
        if STAFF.search(ctx):
            continue
        n += 1
        print(f"[{n}] {k} | {ti}\n    …{ctx}…")
