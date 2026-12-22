"""Fixed search for accounts in which someone questions, refuses or commands a being (synthesis/reading_protocol_challenge.md).
Usage: challenge_search.py <structured-data-analysis/data> <outdir> [--text]   Without --text it prints counts only."""
import glob, json, os, pathlib, re, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
P3 = r"(?:him|her|it|them|the \w+|this \w+)"; N3 = r"(?:he|she|it|they)"
TERMS = {
 'asks who': rf"\b(?:who|what) are you\b(?! (?:doing|going|talking|saying|waiting|looking|trying|learning|afraid|feeling))|\basked (?:{P3} )?(?:who|what) {N3} (?:was|were|really)\b|\bare you (?:really |truly )?(?:god|jesus|christ|an? angel|my (?:guardian|guide|angel)|the (?:devil|virgin|lord)|satan|death|real|a demon)\b",
 'commands': r"\b(?:in the name of (?:jesus|christ|god|the (?:lord|father))|in jesus['’]?s? name|i (?:rebuke|command)\w*|get thee|get behind me|be ?gone\b|go away|get away from me|get out of here|leave me alone|leave (?:him|her|us) alone|let (?:me|go of me) (?:go|alone))",
 'refuses': rf"\bi (?:refused to|would not|wouldn['’]?t) (?:go with|follow|let {P3}|give|surrender|submit|listen|obey|look|join|take)\b|\byou (?:can['’]?t|cannot|can not|won['’]?t) have (?:me|my|him|her)\b|\bi (?:am|['’]?m) not (?:going|coming) with you\b|\bi do(?: not|n['’]?t) (?:want to go with|belong to|believe) you\b|\bi (?:said|told \w+|screamed|yelled|shouted|cried|replied|answered)(?: at \w+| back| out)?[,:]? ?(?:to )?['’‘\x22“]*(?:no|stop|leave|never)\b|\bi (?:fought|resisted|struggled) (?:with |against |off )?(?:him|her|it|them|the \w+|back)\b",
 'prays': r"\b(?:lord['’]?s prayer|our father,? who|hail mary|psalm|the lord is my shepherd|(?:called|cried|calling|crying|screamed|yelled|shouted) (?:out )?(?:to|for|on) (?:god|jesus|the lord|christ)|(?:god|jesus|lord),? (?:please )?(?:help|save) me|(?:began|started) (?:to pray|praying)|i prayed|asked (?:god|jesus|the lord) (?:for help|to (?:help|save|protect))|(?:called|calling) (?:upon |on )?(?:god|jesus|the lord)|(?:said|saying|screamed|shouted|yelled) (?:the name (?:of )?)?jesus)\b"}
DARK = re.compile(r"\b(?:demon\w*|devil\w*|satan\w*|evil|creature\w*|entit(?:y|ies)|monster\w*|shadow (?:figure|being|person|people|man)\w*|dark (?:figure|being|spirit|man|presence|force)\w*|imps?|ghoul\w*|beast\w*|hell|malevolent|sinister|grim reaper)\b")
CP = {k: re.compile(v) for k, v in TERMS.items()}
def read(f):
    return f, ' '.join(str(json.load(open(f, encoding='utf-8')).get('content') or '').split())
def scan(rows):
    out = []
    for f, c in rows:
        low = c.lower(); low = low if len(low) == len(c) else c
        for k, p in CP.items():
            for m in p.finditer(low):
                if k in ('prays', 'commands', 'refuses') and not DARK.search(low[max(0, m.start()-1000):m.end()+1000]): continue
                out.append((f, m.start(), m.end(), k))
    return out
def load(D):
    fs = sorted(glob.glob(D+'/nderf/*.json') + glob.glob(D+'/iands/*.json'))
    with ThreadPoolExecutor(8) as ex: rows = list(ex.map(read, fs))
    seen, uniq = set(), {}
    for f, c in rows:
        if c and c not in seen: seen.add(c); uniq[os.path.relpath(f, D).replace('\\', '/')] = c
    return uniq
def passages(text, skip):
    rows = [(f, c) for f, c in text.items() if f not in skip]
    with ProcessPoolExecutor(8) as ex: hits = sorted(h for b in ex.map(scan, [rows[i::8] for i in range(8)]) for h in b)
    merged, final, keys = [], [], set()
    for f, a, b, k in hits:
        if merged and merged[-1][0] == f and a - merged[-1][2] < 600: merged[-1][2] = b; merged[-1][3].add(k); continue
        merged.append([f, a, b, {k}])
    for f, a, b, ks in merged:
        core = text[f][max(0, a-60):b+60]
        if core not in keys: keys.add(core); final.append((f, a, b, sorted(ks)))
    return hits, final
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); D, O = sys.argv[1:3]; text = load(D)
    ex = pathlib.Path(__file__).parent.parent / 'assets' / 'challenge_excluded.json'
    skip = set(json.loads(ex.read_text(encoding='utf-8'))['files']) if ex.exists() else set()
    hits, final = passages(text, skip)
    for k in TERMS: s = [h for h in hits if h[3] == k]; print(f"{k:10} hits {len(s):4} accounts {len({h[0] for h in s}):4}")
    print('unique narratives', len(text), 'excluded', len(skip & set(text)), '| passages', len(final), '| accounts', len({x[0] for x in final}))
    if '--text' in sys.argv:
        with open(O+'/challenge_passages.jsonl', 'w', encoding='utf-8', newline='\n') as o:
            for i, (f, a, b, ks) in enumerate(final, 1): o.write(json.dumps({'id': i, 'file': f, 'at': a, 'end': b, 'terms': ks}, ensure_ascii=False)+'\n')
