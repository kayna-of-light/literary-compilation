import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import re,pickle
S=WORK
_D=pickle.load(open(S+'swed.pkl','rb'))
IDX={}
for key,(t,h) in _D.items():
    for i,(p,lab) in enumerate(h):
        e=h[i+1][0] if i+1<len(h) else len(t)
        IDX[(key[1],lab)]=t[p:e]
# Arcana Coelestia 6-31 and Apocalypse Explained 1-20 resolve to Genesis 1 and Revelation 1 verse
# lines in this older index; take those sections from the corrected index in swedenborg/allidx.py.
_MERGED={'AC':range(6,32),'AE':range(1,21)}
def _lookup(w,lab):
    if w in _MERGED and str(lab).isdigit() and int(lab) in _MERGED[w]:
        _sys.path.insert(0, ROOT+'swedenborg'); import allidx
        return allidx.section_text(w,lab)
    return IDX.get((w,lab))
END=re.compile(r'[.?!](?:”|\))?(?= [A-Z“\[(]|\s*$)')
ERR=[]
def sw(w,lab,start,end=None,on=None):
    t=_lookup(w,lab)
    if t is None: ERR.append(f'MISSING section {w} {lab}'); return None
    t=re.sub(r"\s+"," ",t); i=t.find(start)
    if i<0: ERR.append(f'START not found {w} {lab}: {start}'); return None
    if end:
        j=t.find(end,i)
        if j<0: ERR.append(f'END not found {w} {lab}: {end}'); return None
        txt=t[i:j+len(end)]
    else:
        m=END.search(t,i+len(start))
        txt=t[i:m.end()] if m else t[i:]
    txt=re.sub(r'\s+',' ',txt).strip().replace('memoryknowledge','memory-knowledge').replace('well- disposed','well-disposed')
    if len(txt)>650: ERR.append(f'LONG {w} {lab} {len(txt)}: {start}')
    d={'ref':f'{w} {lab}'}
    if on: d['passage']=on
    d['text']=txt
    return d
def I(term,gloss,verses,sws,aram=None,greek=None,note=None):
    d={'term':term,'gloss':gloss,'verses':verses}
    if aram: d['aramaic']=aram
    if greek: d['greek']=greek
    d['swedenborg']=[dict(x) for x in sws if x]
    if note: d['note']=note
    if not d['swedenborg'] and not note: d['note']='No statement found in Arcana Coelestia, Apocalypse Explained or Heaven and Hell.'
    return d
