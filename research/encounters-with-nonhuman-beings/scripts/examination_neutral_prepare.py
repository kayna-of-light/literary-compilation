"""Registered test 7: masked case texts for the coders. Usage: examination_neutral_prepare.py <outdir>"""
import random
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bullard_cases as b

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
src = (Path(__file__).resolve().parent / "mask_form_words.py").read_text(encoding="utf-8")
words = eval(re.search(r"# mask_words=(\[.*\])", src).group(1))
MASK = re.compile(r"\b(?:" + "|".join(words) + r")\b", re.I)
MARG = re.compile(r"(?<![\w\-])(?:[EABUXMWSTC85]|[EABUXMWTC][lIt])\s?[\dlIO]{2,3}(?:\s?\.\d)?(?![\w])\s?[,\.]?")
seg = b.segments(b.text())
keys = [k for k, r in b.records("quality_codes_A.jsonl") if r.get("being_present")]


def case(k):
    s = re.split(r"\n\s*1\s?[\)>]\s", seg[k])[0]
    s = re.sub(r"\s+", " ", re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", MARG.sub(" ", s)))
    return f"### CASE {k}\n{MASK.sub('[LOOK]', s).strip()}\n"


tot = [len(case(k)) for k in keys]
part, acc, goal = [[] for _ in range(4)], 0, sum(tot) / 4
for k, n in zip(keys, tot):
    part[min(3, int(acc // goal))].append(k); acc += n
for i, p in enumerate(part, 1):
    (OUT / f"exam_{i}.txt").write_text("\n".join(map(case, p)), encoding="utf-8")
rng = random.Random(20261223)
sec = sorted(rng.sample(range(len(keys)), 63))
(OUT / "exam_second.txt").write_text("\n".join(case(keys[i]) for i in sec), encoding="utf-8")
print("cases", len(keys), "per part", [len(p) for p in part], "chars", sum(tot))
