import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import re,json
t=re.sub(r'\s+',' ',open(ROOT+'sources/charles_apot_ch83-90.txt',errors='replace').read())
t=t[t.index('[Chapter 85]'):t.index('Scanned and Edited')]
t=re.sub(r'\[Chapter \d+\]','',t)
t=re.sub(r'(?<![\w-])(\d{1,2}b?|1,2)(?![\w-])','',t)   # margin verse numbers
t=re.sub(r'\s+',' ',t).replace(' ,',',').replace(' .','.').strip()
t=t.replace('beer folded','been folded').replace('been lett, sind','been left, and')
B=[('01','85:1–2','And after this I saw another dream'),('02','85:3–10','Before I took thy mother Edna'),
('03','86:1–6','And again I saw with mine eyes as I slept'),('04','87:1–4','And again I saw how they began to gore'),
('05','88:1–3','And I saw one of those four who had come forth first'),('06','89:1–9','And one of those four went to that white bull'),
('07','89:10–12','And they began to bring forth beasts of the field'),('08','89:13–20','And when those twelve sheep had grown'),
('09','89:21–27','And I saw the sheep till they departed'),('10','89:28–35','But the sheep escaped from that water'),
('11','89:36–40','And I saw in this vision till that sheep became a man'),('12','89:41–50','And sometimes their eyes were opened'),
('13','89:51–58','And again I saw those sheep that they again erred'),('14','89:59–64','And He called seventy shepherds'),
('15','89:65–71','And I saw till those shepherds pastured in their season'),('16','89:72–77','And forthwith I saw how the shepherds pastured for twelve hours'),
('17','90:1–5','And I saw till that in this manner'),('18','90:6–12','But behold lambs were borne'),
('19','90:13–19','All the eagles and vultures and ravens and kites were gathered'),('20','90:20–27','And I saw till a throne was erected'),
('21','90:28–36','And I stood up to see till they folded up'),('22','90:37–38','And I saw that a white bull was born'),('23','90:39–42','And I slept in their midst')]
idx=[t.index(b[2]) for b in B]+[len(t)]
assert idx==sorted(idx),idx
out=[]
for k,(i,r,s) in enumerate(B):
    out.append(dict(id=i,ref=r,text=t[idx[k]:idx[k+1]].strip()))
json.dump(out,open(ROOT+'build/parts.json','w'),indent=1,ensure_ascii=False)
for p in out: print(p['id'],p['ref'],len(p['text'].split()),'|',p['text'][:70],'…',p['text'][-90:])
