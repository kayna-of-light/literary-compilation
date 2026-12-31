"""Resolve Swedenborg quotations by work and section from the corpus index built for the Animal
Apocalypse (scripts/reading_files/animal_apocalypse/swedenborg/allidx.py, with its WORK folder).
R(work, section, start, end=None, passage=None) returns {'ref', 'passage'?, 'text'}: the text from
`start` to `end` (or to the end of the sentence), word for word from the section."""
import os, re, sys, types
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import paths as _lum  # noqa: E402
# allidx reads ROOT and WORK from a module named paths; give it the Animal Apocalypse folders.
_stub = types.ModuleType('paths'); _stub.ROOT = _lum.SW_ROOT; _stub.WORK = _lum.SW_WORK
_saved = sys.modules.get('paths'); sys.modules['paths'] = _stub
sys.path.insert(0, _lum.SW_ROOT + 'swedenborg')
import allidx as X  # noqa: E402
if _saved is not None:
    sys.modules['paths'] = _saved

# In the index, Arcana Coelestia §§6-31 and Apocalypse Explained §§1-20 are merged under one number
# (AC "31", AE "20"), because the Genesis 1 and Revelation 1 verse lines that open those volumes carry
# the same numbers; the labels 6-30 and 1-19 resolve to verse lines. Split the merged text at the real
# section headings, in order, so that every section number resolves to its own text.
_orig_section_text = X.section_text
_MERGED = {'AC': ('31', 6, 31), 'AE': ('20', 1, 20)}


def _real_section(w, lab):
    if w not in _MERGED:
        return None
    m = re.fullmatch(r'(\d+)', str(lab))
    key, lo, hi = _MERGED[w]
    if not m or not lo <= int(m.group(1)) <= hi:
        return None
    n = int(m.group(1)); t = _orig_section_text(w, key); pos = 1; heads = {}
    for k in range(lo, hi + 1):
        mm = re.compile(r'(?<=\s)(?<!Verse )(?<!Verses )%d\. (?=[A-Z\u201c\[(])' % k).search(t, pos)
        if mm:
            heads[k] = mm.start(); pos = mm.end()
    if n not in heads:
        return None
    later = [p for k, p in heads.items() if k > n]
    return t[heads[n]:min(later) if later else len(t)]


def _section_text(w, lab):
    r = _real_section(w, lab)
    return r if r is not None else _orig_section_text(w, lab)


X.section_text = _section_text

ERR = []
SENT_END = re.compile(r'[.?!](?:”|\))?(?= [A-Z“\[(]|\s*$)')


def clean(t):
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'(?<=[a-z,;]) \d{1,4} (?=[a-z])', ' ', t)   # page numbers left inside a sentence
    return t.replace('memoryknowledge', 'memory-knowledge').replace('well- disposed', 'well-disposed')


def R(w, lab, start, end=None, passage=None):
    t = X.section_text(w, lab)
    if t is None:
        ERR.append(f'MISSING {w} {lab}'); return None
    t = clean(t); i = t.find(start)
    if i < 0:
        ERR.append(f'START {w} {lab}: {start}'); return None
    if end:
        j = t.find(end, i)
        if j < 0:
            ERR.append(f'END {w} {lab}: {end}'); return None
        txt = t[i:j + len(end)]
    elif re.search(r'[.?!]”?$', start):
        txt = start  # the start is itself a whole sentence
    else:
        m = SENT_END.search(t, i + len(start)); txt = t[i:m.end()] if m else t[i:]
    if len(txt) > 700:
        ERR.append(f'LONG {w} {lab}')
    d = {'ref': f'{w} {lab}'}
    if passage:
        d['passage'] = passage
    d['text'] = txt.strip()
    return d
