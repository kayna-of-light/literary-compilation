"""Assemble the image lists: resolve the statement and rule keys, find the verses of each term, and check.
images(parts) -> {part_id: [image dict]}; problems are collected in PROBLEMS."""
import re
import sw
from statements import STAT, RULES
from parts import IM

PROBLEMS = []
PREFIX = r'(?:ወ|በ|ለ|ዘ|ከ|እም|እ)*'


def _norm(s):
    return ' ' + re.sub(r'[።፤፡]', ' ', s).replace('  ', ' ').strip() + ' '


def _has(text, form):
    words = form.split(' ')
    pat = r'(?<= )' + PREFIX + re.escape(words[0]) + ''.join(r' ' + re.escape(w) for w in words[1:]) + r'(?= )'
    return re.search(pat, text) is not None


def images(parts):
    out = {}
    for p in parts:
        pid = p['id']
        texts = {v: _norm(d['ethiopic'] + ' ' + d['ethiopic_dillmann']) for v, d in p['source_text'].items()}
        lst = []
        for e in IM.get(pid, []):
            forms = [f.strip() for f in e['term'].split(';')]
            if e['verses'] is None:
                vs = [v for v in texts if any(_has(texts[v], f) for f in forms)]
            else:
                vs = e['verses']
            if not vs:
                PROBLEMS.append(f'{pid} no verse for {e["term"]}')
            for v in vs:
                if v not in texts:
                    PROBLEMS.append(f'{pid} verse {v} not in part ({e["term"]})')
                elif not any(_has(texts[v], f) for f in forms):
                    PROBLEMS.append(f'{pid} {v} lacks {e["term"]}')
            for f in forms:
                if not any(_has(texts[v], f) for v in vs if v in texts):
                    PROBLEMS.append(f'{pid} form not in its verses: {f}')
            d = {'term': e['term'], 'gloss': e['gloss'], 'verses': vs}
            if e['aram']:
                d['aramaic'] = e['aram']
            if e['greek']:
                d['greek'] = e['greek']
            if e.get('intext'):
                d['name_in_text'] = e['intext']
            if e.get('meaning'):
                d['name_meaning'] = e['meaning']
            seen, sws = set(), []
            for k in e['keys']:
                if k not in STAT:
                    PROBLEMS.append(f'{pid} unknown key {k}'); continue
                for q in STAT[k]:
                    if q and (q['ref'], q['text']) not in seen:
                        seen.add((q['ref'], q['text'])); sws.append(dict(q))
            d['swedenborg'] = sws
            if e['note'] or not sws:
                d['note'] = e['note'] or 'No statement found by keyword search.'
            rules = []
            for r in e['rules']:
                if r not in RULES:
                    PROBLEMS.append(f'{pid} unknown rule {r}'); continue
                lab, qs = RULES[r]
                for q in qs:
                    if q and (q['ref'], q['text']) not in seen:
                        seen.add((q['ref'], q['text'])); rules.append({'rule': lab, **q})
            if rules:
                d['rules'] = rules
            lst.append(d)
        out[pid] = lst
    PROBLEMS.extend(sw.ERR)
    return out
