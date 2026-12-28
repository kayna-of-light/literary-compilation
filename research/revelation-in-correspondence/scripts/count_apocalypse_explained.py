"""Count confessional vocabulary per chapter in Apocalypse Explained.

Input: the six PDFs of the Standard Edition (tr. J. C. Ager, rev. J. Whitehead),
swedenborg.com/wp-content/uploads/2013/03/swedenborg_foundation_apocalypse_explained_0N.pdf
extracted to ae1.txt ... ae6.txt with pypdfium2.
Usage: python3 count_apocalypse_explained.py <folder with ae1.txt ... ae6.txt>
"""
import re
import sys

FAITH = (r"faith alone|solifid|faith separate|separated? from (?:the )?"
         r"(?:charity|life|works|good works)|without charity|without works")
CONFESSION = r"papist|papal|the pope\b|Catholic|\bReformed\b|Protestant|Luther|Calvin|\bMelanc"

text = "\n".join(open(f"{sys.argv[1]}/ae{n}.txt", encoding="utf-8").read() for n in range(1, 7))
starts = []
for m in re.finditer(r"(?m)^\s*(?:Revelation|REVELATION)\s+(\d+)\s*$", text):
    if re.match(r"\s*(1\. |After these|\[CONT)", text[m.end():m.end() + 30]):
        starts.append((int(m.group(1)), m.start()))
chapters = {c: re.sub(r"\s+", " ", text[a:b]) for (c, a), (_, b) in zip(starts, starts[1:])}


def rate(group, pattern):
    words = sum(len(chapters[c].split()) for c in group)
    hits = sum(len(re.findall(pattern, chapters[c], re.I)) for c in group)
    return hits, words, round(hits / words * 1e4, 1)


GROUPS = {"1-2, 4-11": [1, 2, *range(4, 12)], "3": [3], "12-16": range(12, 17), "17-19:10": [17, 18, 19]}
for name, group in GROUPS.items():
    print(name, "faith", rate(group, FAITH), "confessions", rate(group, CONFESSION))
print({c: rate([c], FAITH)[2] for c in chapters})
