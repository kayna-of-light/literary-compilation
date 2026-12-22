"""Fixed search for accounts in which a form is worn, seen through or dropped (synthesis/reading_protocol_disguise.md).
Usage: disguise_search.py <structured-data-analysis/data> <outdir> [--text]   Without --text it prints counts only."""
import glob, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
NOT = r"(?:wasn['’]?t|weren['’]?t|was not|were not)"
WHO = r"(?:him|her|them|my|jesus|christ|god|an? angel|human|who)"
TERMS = {
 'disguise': r"\b(?:disguis\w*|masquerad\w*|impost[eo]r\w*|impersonat\w*|guise)\b", 'shapeshift': r"\bshape[- ]?shift\w*",
 'true form': r"\b(?:true|real|actual|original|natural) (?:form|appearance|shape|face|colou?rs|identity)\b",
 'mask': r"\b(?:masked|masking|unmask\w*|masks?)\b", 'pretend': r"\bpretend\w*", 'deceive': r"\bdece(?:iv|pt)\w*",
 'trick': r"\btrick(?:ed|ing|ery|ster|sters|s)?\b", 'fake': r"\bfak(?:e|ed|ing)\b", 'facade': r"\bfa[cç]ade\b",
 'turned into': r"\b(?:turn(?:ed|ing)?|chang(?:ed|ing)|transform(?:ed|ing)?|morph(?:ed|ing)?|shift(?:ed|ing)?) (?:into|to) (?:an?|the|his|her|its|their|something|someone)\b",
 'morph': r"\bmorph(?:ed|ing|s)?\b", 'not really': rf"\b{NOT} (?:really|actually) {WHO}\b",
 'knew it was not': rf"\bknew (?:that )?(?:it|he|she|this|that|they) {NOT} (?:really |actually )?{WHO}\b",
 'not what seemed': r"\bnot (?:what|who) (?:it|he|she|they) (?:seemed|appeared|claimed|said|pretended)\b",
 'took form': r"\b(?:take|takes|taken|took|taking|assum(?:e|ed|es|ing)|cho(?:se|sen|ose|oses)) (?:on |to take |to take on )?(?:the |a |this |that |any |his |her |its |their )?(?:human |familiar |different )?(?:form|shape|appearance|likeness)\b",
 'chose to appear': r"\b(?:cho(?:se|sen|ose|oses)|want(?:ed)?|able|could|can) (?:to )?(?:appear|look|show (?:itself|himself|herself|themselves)) (?:as|like|to (?:me|us) as)\b",
 'looked like but': r"\b(?:looked|appeared|seemed) (?:just |exactly |to be )?(?:like )?(?:my|jesus|him|her|an? angel)\b[^.]{0,60}\bbut\b"}
MED = re.compile(r"oxygen|an[ae]?esthe|nurse|doctor|surg|hospital|breath|\bgas\b|\bair\b|medic|ambulance|cpap|mask (?:over|on|off|to) (?:my|me|his|her)|scuba|snorkel|dental|dentist|\bicu\b|ventilat|resuscit|covid|\bemt|c-section|operating")
P = {k: re.compile(v) for k, v in TERMS.items()}
def read(f):
    c = json.load(open(f, encoding='utf-8')); return f, ' '.join(str(c.get('content') or '').split())
def scan(rows):
    out = []
    for f, c in rows:
        low = c.lower()
        if len(low) != len(c): low = c
        for k, p in P.items():
            for m in p.finditer(low):
                if k == 'mask' and MED.search(low[max(0, m.start()-150):m.end()+150]): continue
                out.append((f, m.start(), m.end(), k, c[max(0, m.start()-300):m.end()+300]))
    return out
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    D, O = sys.argv[1:3]
    fs = sorted(glob.glob(D+'/nderf/*.json') + glob.glob(D+'/iands/*.json'))
    with ThreadPoolExecutor(8) as ex: rows = list(ex.map(read, fs))
    seen, uniq = set(), []
    for f, c in rows:
        if c and c not in seen: seen.add(c); uniq.append((os.path.relpath(f, D).replace('\\', '/'), c))
    with ProcessPoolExecutor(8) as ex: hits = sorted(h for b in ex.map(scan, [uniq[i::8] for i in range(8)]) for h in b)
    for k in TERMS: s = [h for h in hits if h[3] == k]; print(f"{k:16} hits {len(s):4} accounts {len({h[0] for h in s}):4}")
    merged = []                                   # overlapping or repeated passages in one account become one
    for f, a, b, k, t in hits:
        if merged and merged[-1][0] == f and a - merged[-1][2] < 300: merged[-1][2] = b; merged[-1][3].add(k); continue
        merged.append([f, a, b, {k}])
    text = dict(uniq); final, keys = [], set()
    for f, a, b, ks in merged:
        core = (f, text[f][max(0, a-60):b+60])
        if core in keys: continue
        keys.add(core); final.append((f, a, sorted(ks), text[f][max(0, a-300):b+300]))
    print('unique narratives', len(uniq), '| passages', len(final), '| accounts', len({x[0] for x in final}))
    if '--text' in sys.argv:
        with open(O+'/disguise_passages.jsonl', 'w', encoding='utf-8', newline='\n') as o:
            for i, (f, a, ks, t) in enumerate(final, 1): o.write(json.dumps({'id': i, 'file': f, 'at': a, 'terms': ks, 'text': t}, ensure_ascii=False)+'\n')
