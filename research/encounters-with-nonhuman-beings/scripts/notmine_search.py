"""Fixed search for accounts in which a thought, feeling or voice is recognised as not one's own
(synthesis/reading_protocol_not_mine.md). Usage: notmine_search.py <structured-data-analysis/data> <outdir> [--text]"""
import json, pathlib, re, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import challenge_search as cs
NOT = r"(?:not|never|(?:was|were|is|are|did|do|does)n['’]?t|(?:was|were|is|are) not)"
IN = r"(?:thoughts?|thinking|ideas?|feelings?|emotions?|voices?|words?|mind|will|desires?|urges?|impulses?|inner voice|imagination|conscience|consciousness|self)"
TERMS = {
 'not my own': rf"\b{NOT} (?:really |actually |even |just |exactly |coming from |from |of )?(?:any of )?my (?:own )?{IN}\b",
 'not mine': rf"\b{IN}\b[^.!?]{{0,50}}\b{NOT} (?:really |actually )?(?:mine|my own|me|from me|coming from me)\b|\b{NOT} (?:mine|from me|coming from me)\b[^.!?]{{0,40}}\b{IN}\b",
 'not like me': r"\bi (?:do(?: not|n['’]?t)|did(?: not|n['’]?t)|would(?: not|n['’]?t| never)|never) (?:usually |normally |ever |even )?(?:think|talk|speak|feel) (?:that way|like that|this way|like this|such (?:a )?(?:thing|thought)s?|in (?:those|such) (?:terms|words))\b|\b(?:not|nothing) like me\b|\bout of character\b",
 'put into me': r"\b(?:put|puts|putting|placed|planted|implanted|inserted|injected|pushed|forced|dropped) (?:\w+ ){0,5}(?:in|into|inside) my (?:mind|head|thoughts|brain|consciousness)\b",
 'from outside me': rf"\b{IN}\b[^.!?]{{0,40}}\b(?:(?:from|came|coming) outside|outside (?:of )?(?:me|myself|my (?:own )?(?:mind|head|self))|did(?: not|n['’]?t) belong to me)\b",
 'someone else thinking': r"\b(?:someone|somebody|something|somewhere) else['’]?s? (?:\w+ )?(?:thoughts?|voice|thinking|speaking|talking|feelings?|emotions?)\b|\b(?:foreign|alien|strange|intruding|intrusive|invading) (?:thoughts?|voices?|feelings?)\b"}
CP = {k: re.compile(v) for k, v in TERMS.items()}
def scan(rows):
    out = []
    for f, c in rows:
        low = c.lower(); low = low if len(low) == len(c) else c
        for k, p in CP.items(): out += [(f, m.start(), m.end(), k) for m in p.finditer(low)]
    return out
def passages(text, skip):
    rows = [(f, c) for f, c in text.items() if f not in skip]
    with ProcessPoolExecutor(8) as ex: hits = sorted(h for b in ex.map(scan, [rows[i::8] for i in range(8)]) for h in b)
    merged, final, keys = [], [], set()
    for f, a, b, k in hits:
        if merged and merged[-1][0] == f and a - merged[-1][2] < 500: merged[-1][2] = max(b, merged[-1][2]); merged[-1][3].add(k); continue
        merged.append([f, a, b, {k}])
    for f, a, b, ks in merged:
        core = text[f][max(0, a-60):b+60]
        if core not in keys: keys.add(core); final.append((f, a, b, sorted(ks)))
    return hits, final
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); D, O = sys.argv[1:3]; text = cs.load(D)
    skip = set(json.loads((pathlib.Path(__file__).parent.parent/'assets/notmine_excluded.json').read_text(encoding='utf-8'))['files'])
    hits, final = passages(text, skip)
    for k in TERMS: s = [h for h in hits if h[3] == k]; print(f"{k:22} hits {len(s):4} accounts {len({h[0] for h in s}):4}")
    print('unique narratives', len(text), 'excluded', len(skip & set(text)), '| passages', len(final), '| accounts', len({x[0] for x in final}))
    if '--text' in sys.argv:
        with open(O+'/notmine_passages.jsonl', 'w', encoding='utf-8', newline='\n') as o:
            for i, (f, a, b, ks) in enumerate(final, 1): o.write(json.dumps({'id': i, 'file': f, 'at': a, 'end': b, 'terms': ks}, ensure_ascii=False)+'\n')
