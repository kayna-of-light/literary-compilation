import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import yaml,re
S=WORK
d=yaml.safe_load(open(S+'reading.yaml'))
bad=0; nim=0; nsw=0; none=0
for p in d['parts']:
    for im in p['images']:
        nim+=1; nsw+=len(im['swedenborg']); none+= (len(im['swedenborg'])==0)
        miss=[v for v in im['verses'] if v not in p['source_text']]
        if miss: print('VERSE NOT IN PART',p['id'],im['term'],miss); bad+=1
        txt=' '.join(p['source_text'][v]['ethiopic']+' '+p['source_text'][v]['ethiopic_dillmann'] for v in im['verses'] if v in p['source_text'])
        for w in re.findall(r'[\u1200-\u137F]+',im['term']):
            if w not in txt: print('NOT IN VERSES',p['id'],w,'|',im['term'],im['verses']); bad+=1
        # each verse should contain at least one Ge'ez word of the term
        ws=re.findall(r'[\u1200-\u137F]+',im['term'])
        for v in im['verses']:
            if v in p['source_text'] and ws and not any(w in p['source_text'][v]['ethiopic']+' '+p['source_text'][v]['ethiopic_dillmann'] for w in ws):
                print('VERSE LACKS TERM',p['id'],v,'|',im['term'])
print('images',nim,'quotes',nsw,'without parallel',none,'problems',bad)
