import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import re,glob,pickle,collections
S=WORK
W=S+'sw/'
HEADMAP={'HEAVEN AND HELL':'HH','APOCALYPSE REVEALED':'AR','TRUE CHRISTIAN RELIGION':'TCR','DIVINE LOVE AND WISDOM':'DLW','DIVINE PROVIDENCE':'DP','CONJUGIAL LOVE':'CL',
'NEW JERUSALEM AND ITS HEAVENLY DOCTRINE':'NJHD','BRIEF EXPOSITION':'BE','INTERACTION OF SOUL AND BODY':'ISB','WHITE HORSE':'WH','APPENDIX TO WHITE HORSE':'WH-App','EARTHS IN THE UNIVERSE':'EU',
'LAST JUDGMENT':'LJ','CONTINUATION ON LAST JUDGMENT':'CLJ','DOCTRINE OF THE LORD':'Lord','DOCTRINE OF HOLY SCRIPTURE':'SS','DOCTRINE OF LIFE':'Life','DOCTRINE OF FAITH':'Faith','NINE QUESTIONS':'Nine Questions',
'CORONIS':'Coronis','INVITATION TO THE NEW CHURCH':'Invitation','ADDITIONS TO TRUE CHRISTIAN RELIGION':'Additions to TCR','CANONS OF THE NEW CHURCH':'Canons','CHARITY':'Charity','WORD OF THE LORD FROM EXPERIENCE':'De Verbo',
'CONSUMMATION OF THE AGE':'Consummation of the Age','LAST JUDGMENT (POSTHUMOUS)':'LJ (post.)','ARGUMENT CONCERNING THE JUDGMENT':'LJ (post.)','THE ATHANASIAN CREED':'Athanasian Creed','ON DIVINE LOVE AND DIVINE WISDOM':'Divine Love and Divine Wisdom','CONCERNING THE LORD AND THE HOLY SPIRIT':'Lord and Holy Spirit'}
FILES=['heaven_and_hell','apocalypse_revealed_01','apocalypse_revealed_02','true_christian_religion_01','true_christian_religion_02','divine_love_and_wisdom','divine_providence','conjugial_love','misc_theological_works','four_doctrines','coronis','invitation_to_the_new_church','posthumous_theological_works_01','last_judgment_posthumous','athanasian_creed','charity']
pages=collections.defaultdict(list)
seen_pages=set()
def addfile(path,only=None):
    t=open(path,errors='replace').read()
    for p in t.split('\f'):
        lines=p.split('\n'); idx=[i for i,l in enumerate(lines) if l.strip()]
        if not idx: continue
        h=re.sub(r'\s+',' ',re.sub(r'\s*\d+\s*$','',re.sub(r'^\s*\d+\s*','',lines[idx[0]].strip())))
        w=HEADMAP.get(h)
        if not w or (only and w not in only): continue
        body='\n'.join(lines[idx[0]+1:])
        key=(w,body[:200])
        if key in seen_pages: continue
        seen_pages.add(key); pages[w].append(body)
for f in FILES: addfile(W+f+'.txt', only=None if f!='posthumous_theological_works_01' else {'Additions to TCR','Canons','De Verbo','Consummation of the Age'})
addfile(S+'ae/aex06.txt',only={'Divine Love and Divine Wisdom','Lord and Holy Spirit'})
dl=pages.pop('Divine Love and Divine Wisdom',[])
cur='Divine Love'
for b in dl:
    if re.search(r'(?m)^\s*Divine Wisdom\s*$',b) and re.search(r'In the heavens the Divine wisdom appears',b): 
        k=b.find('Divine Wisdom'); pages['Divine Love'].append(b[:k]); b=b[k:]; cur='Divine Wisdom'
    pages[cur].append(b)
D={}
sd=[]
for f in ['ia/w31.txt','ia/w32.txt','ia/w33.txt','ia/w34.txt','ia/62049.txt']:
    sd.append(open(W+f,errors='replace').read())
pages['SD']=[re.sub(r'(?<=\S)  +(?=\S)',' ','\n'.join(sd))]
def chain(t):
    import bisect
    C=[(m.start(),int(m.group(1)),m.group(1)+(m.group(2) or '')) for m in re.finditer(r'(?:(?<=\n)|^)\s*(\d{1,5})([a-d])?\.\d?[ ]{1,3}(?=[A-Z“"\[(‘\'])',t)]
    C=[c for c in C if not c[2][-1:].isalpha()] + []
    C.sort()
    # longest strictly increasing subsequence of section numbers, in text order
    tails=[]; tidx=[]; prevp=[-1]*len(C)
    for k,(p,n,lab) in enumerate(C):
        i=bisect.bisect_left(tails,n)
        if i>0: prevp[k]=tidx[i-1]
        if i==len(tails): tails.append(n); tidx.append(k)
        else: tails[i]=n; tidx[i]=k
    k=tidx[-1] if tidx else -1; out=[]
    while k>=0: out.append((C[k][0],C[k][2])); k=prevp[k]
    out=out[::-1]
    # drop outliers: a number far above its successor-less tail
    while len(out)>2 and int(re.match(r'\d+',out[-1][1]).group())-int(re.match(r'\d+',out[-2][1]).group())>40: out.pop()
    return out
for w,ps in pages.items():
    t='\n'.join(ps)
    t=re.sub(r'(\w)-\n\s*(\w)',r'\1\2',t)
    t=re.sub(r'(?m)^(\s*)(\d)((?: \d){1,3}) \.(?= )',lambda m:m.group(1)+m.group(2)+m.group(3).replace(' ','')+'.',t)
    heads=chain(t)
    tn=t
    D[(w,w)]=(tn,heads)
    print(w,len(ps),'pages; sections',len(heads), heads[0][1] if heads else None,'..',heads[-1][1] if heads else None)
pickle.dump(D,open(W+'corpus_sf.pkl','wb'))
