import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import sys,re,yaml
sys.path.insert(0,ROOT+'swedenborg'); sys.path.insert(0,ROOT+'images')
import allidx as X
from p4 import clean
S=WORK
d=yaml.safe_load(open(S+'reading.yaml'))
ok=bad=0; flags=set(); seen=set()
for p in d['parts']:
    for im in p['images']:
        for q in im['swedenborg']+im.get('rules',[]):
            if q['ref'].startswith('P&P'):
                pp=re.sub(r'\s+',' ',open(S+'sw/ia/w35.txt',errors='replace').read()); ok+= q['text'] in pp; bad+= q['text'] not in pp; continue
            w,lab=q['ref'].rsplit(' ',1)
            if (w,lab,q['text']) in seen: continue
            seen.add((w,lab,q['text']))
            raw=X.section_text(w,lab)
            if raw is None: print('MISSING',q['ref']); bad+=1; continue
            t=clean(raw)
            if q['text'] not in t: print('NOT VERBATIM',q['ref'],q['text'][:70]); bad+=1; continue
            ok+=1
            if not re.match(r'\s*%s\.'%re.escape(lab),t): flags.add((q['ref'],'section does not start with its number'))
            n=int(re.match(r'\d+',lab).group()); pos=t.find(q['text'])
            for k in range(n+1,n+6):
                m=re.search(r'(?:^| )%d\. (?=[A-Z“])'%k,t[:pos])
                if m and m.start()>5: flags.add((q['ref'],f'heading {k}. appears before the quote'))
print('verbatim',ok,'bad',bad,'distinct quotes',len(seen))
for f in sorted(flags): print('FLAG',f)
