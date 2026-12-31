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
