import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import re,difflib,json
ns={'ROOT':ROOT,'WORK':WORK}; exec(open(ROOT+'ethiopic/v.py').read(),ns); VV=ns['vv']
G=WORK+'geez/'
def toks(s): return [w for w in re.split(r'[\s፡]+',s) if w and w not in ('።','፨','፤','፣')]
def norm(w): return w.replace('።','').replace('፤','').replace('፣','').replace('ኲ','ኵ').replace('ኊ','ኍ').replace('ኁ','ኍ')
out={}; report=[]
for c in range(85,91):
    D=open(G+f'D{c}.txt',encoding='utf-8').read()
    D=re.sub(r'\s+',' ',D).strip()
    dt=[w for w in re.split(r'(?<=\S) ?፡ ?| ',D) if w.strip()]
    # keep raw words incl. ።
    dw=[w for w in D.replace('፡',' ').split() ]
    dn=[norm(w) for w in dw]
    vs=sorted(v for (cc,v) in VV if cc==c)
    et=[];bounds=[]
    for v in vs:
        t=[norm(w) for w in VV[(c,v)].split()]
        t=[w for w in t if w]
        bounds.append(len(et)); et+=t
    sm=difflib.SequenceMatcher(None,et,dn,autojunk=False)
    m={}
    for a,b,size in sm.get_matching_blocks():
        for k in range(size): m[a+k]=b+k
    def mp(i):
        j=i
        while j<len(et) and j not in m: j+=1
        return m.get(j,len(dn))
    starts=[mp(b) for b in bounds]+[len(dw)]
    starts[0]=0
    for k in range(1,len(starts)-1):
        s0=starts[k]; best=None
        for d in sorted(range(-5,6),key=abs):
            j=s0+d
            if 0<j<len(dw) and dw[j-1].endswith('።') or (0<j<len(dw) and dw[j-1]=='።'):
                best=j; break
        if best is not None: starts[k]=best
    for k,v in enumerate(vs):
        seg=' '.join(dw[starts[k]:starts[k+1]]).strip()
        out[f'{c}:{v}']=seg
        if not seg.endswith('።'): report.append((c,v,seg[-20:]))
    print(c,len(vs),round(sm.ratio(),3))
json.dump(out,open(ROOT+'build/dill.json','w'),ensure_ascii=False,indent=0)
print('verses not ending in ።:',len(report)); print(report[:20])
