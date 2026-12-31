import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import json
P={p['id']:p for p in json.load(open(ROOT+'build/parts.json'))}
t=P['12']['text']
s="And that ram begat many sheep and fell asleep; and a little sheep became ram in its stead, and became prince and leader of those sheep."
assert t.count(s)==1; t=t.replace(' '+s,'')
a="And that second ram arose and led the [little] sheep."
assert t.count(a)==1; P['12']['text']=t.replace(a,a+' '+s)
t=P['19']['text']
v16="All the eagles and vultures and ravens and kites were gathered together, and there came with them all the sheep of the field, yea, they all came together, and helped each other to break that horn of the ram."
v19="And I saw till a great sword was given to the sheep, and the sheep proceeded against all the beasts of the field to slay them, and all the beasts and the birds of the heaven fled before their face."
v17="And I saw that man, who wrote the book according to the command of the Lord, till he opened that book concerning the destruction which those twelve last shepherds had wrought, and showed that they had destroyed much more than their predecessors, before the Lord of the sheep."
v18="And I saw till the Lord of the sheep came unto them and took in His hand the staff of His wrath, and smote the earth, and the earth clave asunder, and all the beasts and all the birds of the heaven fell from among those sheep, and were swallowed up in the earth and it covered them."
for v in (v16,v17,v18,v19): assert t.count(v)==1,v[:30]
v13="And I saw till the shepherds and eagles and those vultures and kites came, and they cried to the ravens that they should break the horn of that ram, and they battled and fought with it, and it battled with them and cried that its help might come."
v14="And I saw till that man, who wrote down the names of the shepherds [and] carried up into the presence of the Lord of the sheep [came and helped it and showed it everything: he had come down for the help of that ram]."
v15="And I saw till the Lord of the sheep came unto them in wrath, and all who saw Him fled, and they all fell into His shadow from before His face."
P['19']['text']=' '.join([v13,v14,v15,v16,v17,v18,v19])
json.dump(list(P.values()),open(ROOT+'build/parts2.json','w'),indent=1,ensure_ascii=False)
print(P['12']['text'][-900:])
