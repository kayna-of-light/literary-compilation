"""Full-text search of the raw NDERF and IANDS files for alien / extraterrestrial / UFO vocabulary.

Run from the repository root of literary-compilation with structured-data-analysis checked out beside it:
    python research/encounters-with-nonhuman-beings/scripts/alien_term_search.py
Prints the number of files scanned, the files that match, and a context snippet for each hit, for reading by hand.
Counts are of files, not unique narratives (two exact duplicates exist in the archive).
"""
import glob, json, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "../structured-data-analysis/data"
PAT = re.compile(r"\b(aliens?|extra-?terrestrials?|E\.?T\.?s\b|UFOs?|space ?ships?|space ?craft|flying saucers?|star ?seeds?|star beings?|greys?\b(?= (?:alien|being))|grays?\b(?= (?:alien|being)))", re.I)
files = sorted(glob.glob(f"{ROOT}/nderf/*.json") + glob.glob(f"{ROOT}/iands/*.json"))
hits = []
for f in files:
    d = json.load(open(f))
    c = d.get("content", "")
    ms = [m for m in PAT.finditer(c) if not re.match(r"alien(at|s?h)", c[m.start():m.start()+8], re.I)]
    if ms:
        hits.append((f, d.get("title", ""), d.get("url") or d.get("source_url") or "", ms, c))
print("files scanned:", len(files))
print("files with a term:", len(hits))
for f, t, u, ms, c in hits:
    print("\n==", f.split("/")[-2] + "/" + f.split("/")[-1], "|", t, "|", u)
    for m in ms[:3]:
        print("   ...", c[max(0, m.start()-220):m.end()+220].replace("\n", " "))
