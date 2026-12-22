"""Baseline sample of synthesis/reading_protocol_challenge.md. Usage: challenge_baseline.py <data> <outdir>"""
import json, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import challenge_search as cs
if __name__ == '__main__':
    text = cs.load(sys.argv[1]); skip = set(json.loads((pathlib.Path(__file__).parent.parent/'assets/challenge_excluded.json').read_text(encoding='utf-8'))['files'])
    hits, _ = cs.passages(text, skip); found = {h[0] for h in hits}
    pool = sorted(f for f, c in text.items() if f not in skip and f not in found and len(cs.DARK.findall(c.lower())) >= 3)
    pick = sorted(random.Random(20261222).sample(pool, 60)); print('pool', len(pool), 'drawn', len(pick))
    if '--second' in sys.argv:
        pick = sorted(random.Random(20261222).sample([f for f in pool if f not in pick], 60)); print('second draw', len(pick))
    json.dump(pick, open(sys.argv[2]+('/challenge_baseline_2.json' if '--second' in sys.argv else '/challenge_baseline.json'), 'w', encoding='utf-8'), indent=1)
