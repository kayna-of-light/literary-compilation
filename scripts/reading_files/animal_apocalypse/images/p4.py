import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import sys,re
sys.path.insert(0,ROOT+'swedenborg')
import allidx as X
import p3
ERR=[]
def clean(t):
    t=re.sub(r'\s+',' ',t)
    t=re.sub(r'(?<=[a-z,;]) \d{1,4} (?=[a-z])',' ',t)   # page numbers left inside a sentence by the PDF text
    return t.replace('memoryknowledge','memory-knowledge').replace('well- disposed','well-disposed')
def R(w,lab,start,end=None,passage=None):
    t=X.section_text(w,lab)
    if t is None: ERR.append(f'MISSING {w} {lab}'); return None
    t=clean(t); i=t.find(start)
    if i<0: ERR.append(f'START {w} {lab}: {start}'); return None
    if end:
        j=t.find(end,i)
        if j<0: ERR.append(f'END {w} {lab}: {end}'); return None
        txt=t[i:j+len(end)]
    else:
        m=re.compile(r'[.?!](?:”|\))?(?= [A-Z“\[(]|\s*$)').search(t,i+len(start)); txt=t[i:m.end()] if m else t[i:]
    if len(txt)>700: ERR.append(f'LONG {w} {lab}')
    d={'ref':f'{w} {lab}'}
    if passage: d['passage']=passage
    d['text']=txt.strip(); return d
# --- rule statements (Swedenborg stating the rule that applies) ---
RULES={
'opposite':('the opposite sense',[R('AC','5202','for most of the expressions in the Word have an opposite sense, which is known from the genuine sense','of the same kind')]),
'numbers':('numbers as qualities',[R('AR','10','The reason why numbers signify things, or rather resemble certain adjectives to substantives adding some quality to the things, is, because number is, in itself, natural','by things and their states.'),R('AR','348','That all numbers signify the adjuncts of things, determining their quality or quantity','their quality or quantity')]),
'beasts':('animals and affections',[R('HH','110','The animals of the earth correspond in general to affection, mild and useful animals to good affections, fierce and useless ones to evil affections.','evil affections.'),R('AC','9231','For in the Word all beasts signify affections and inclinations such as are in man','evil affections and inclinations.')]),
'herd_flock':('cattle and sheep',[R('HH','110','In particular, cattle and their young correspond to the affections of the natural mind, sheep and lambs to the affections of the spiritual mind','the affections of the spiritual mind')]),
'birds':('birds and thought',[R('HH','110','while birds correspond, according to their species, to the intellectual things of the natural or the spiritual mind','or the spiritual mind'),R('AE','388c','That birds signify thoughts, ideas, and reasonings, in both senses, with a difference according to their genera and species','genera and species')]),
'colors':('colours from light and fire',[R('AC','9467','For there are two fundamental colors from which come the rest: the color red, and the color white.','the truth of faith.'),R('AE','431a','colors in heaven are from the light there, and that they are modifications and variegations of light in accordance with reception','in accordance with reception')]),
'black':('black and the absence of light',[R('AR','312','white also derives its origin from light, and black from darkness, thus from the absence of light, and light is truth.','light is truth.')]),
'right':('east, right and south',[R('HH','142','to the angels the east is always before the face, the west behind, the south to the right, and the north to the left.','the north to the left.'),R('AE','600a','It is from this way of facing that the “right” signifies truth in light, and the “left” truth in shade','truth in shade')]),
'appears':('the Lord appears according to the receiver',[R('AC','6832','for when the Lord appears, he appears according to the quality of the man, because a man receives the Divine no otherwise than according to his own quality.','his own quality.'),R('AC','1838','for the Lord appears according to the state of each person.','of each person.')]),
'anger':('anger and wrath are in man',[R('AC','9143','The anger is attributed to Jehovah, that is, to the Lord, but it is in man','but it is in man'),R('AC','1838','Also take as an example, vastation, punishment, and condemnation, which are attributed to the Lord in many passages of the Word; when nevertheless they belong to the man of the church, who vastates, punishes, and condemns himself.','condemns himself.')]),
'casts':('no one is cast into hell',[R('HH','548','the Lord casts no one into hell, but everyone casts himself into hell','casts himself into hell')]),
'recipient':('one life, man a recipient',[R('AC','3043','man is but a recipient of life; whereas the Lord as to each essence is life itself','is life itself'),R('TCR','470','the statement that man is a receptacle of life, and not life, must needs seem like something unheard of, or like a paradox, because it is opposed to the appearance','opposed to the appearance')]),
'own':('selfhood',[R('AE','318','For what is man’s own is nothing but evil and falsity','is falsity;'),R('AC','252','When the Lord in mercy instills innocence, peace, and good into this own, it still retains its identity, but becomes heavenly and most happy','heavenly and most happy'),R('AC','8179','If man does not fight as of himself, the good and truth which flow in through heaven from the Lord are not appropriated to him','which is a new will.')]),
'removal':('evils removed, not abolished',[R('AC','9334','the evils and falsities with an evil man cannot be removed from their place suddenly; but only in proportion as goods and truths are implanted in their order, and interiorly; for heaven in a man removes hell from him.','removes hell from him.'),R('TCR','539','sins are not abolished, but removed; and they are removed so far as man continues to refrain from them and enters upon a new life','enters upon a new life')]),
'names':('names are things',[R('AC','6674','for all names in the Word signify things, and comprise in sum total all things that belong to the subject that is being treated of, thus its quality and state','its quality and state')]),
'time':('times are states',[R('AC','10605','all times signify states, for the reason that in heaven time is not thought of, but only changes of state in respect to the affections and derivative thoughts','derivative thoughts')]),
'hearts':('the Word written on hearts',[R('AC','2896','so that they had the Word written on their hearts','written on their hearts'),R('HH','25','Consequently they have Divine truths written in their hearts, and they perceive them, and as it were see them in themselves','see them in themselves')]),
'desolation':('desolation before help',[R('AC','2694','That they who are being reformed are reduced into ignorance of truth, or desolation, even to grief and despair, and that they then for the first time have comfort and help from the Lord','help from the Lord')]),
'power':('all power is of truth from good',[R('AC','10062','That the “hands” signify power, and that all power is of truth from good','of truth from good')]),
'order':('truth first, then good',[R('AC','8505','for he who acts from truth leads himself, whereas he who acts from good is led by the Lord','is led by the Lord')]),
'fierce_gentle':('fierce beasts and gentle ones',[R('TCR','312','these same spirits appear like wild beasts of every kind, as tigers, leopards, wolves, foxes, dogs, crocodiles, and all kinds of serpents; and when they see gentle animals in representative forms, they rush upon them in fantasy and strive to tear them in pieces.','tear them in pieces.')]),
}
# --- direct statements from the works not searched before ---
D={
'bed':[R('AR','137','That “a bed” signifies doctrine is from correspondence, for as the body rests in its bed, so does the mind rest in its doctrine.','in its doctrine.')],
'white':[R('WH','1','“white” signifies truth which is in the light of heaven, consequently interior truth','interior truth')],
'black':[R('AR','312','the reason why “black” signifies what is not true, thus falsity is because black is the opposite of white','the opposite of white')],
'red':[R('AR','537','“red” signifies falsity from the evils of lusts, which is infernal falsity.','infernal falsity.')],
'star':[R('AR','51','by “stars” are signified the knowledges of good and truth from the Word.','from the Word.')],
'horse':[R('WH-App','3','in that opposite sense, however, “a horse” signifies the understanding of truth when falsified by reasonings','falsified by reasonings')],
'teeth':[R('AR','435','That “teeth” signify the ultimates of man’s life, which are called sensual things, and which, when separated from the interiors of the mind, are in mere falsities, and do violence to truths even to destroying them','even to destroying them')],
'horn':[R('AR','740','That “horns” signify power, and “ten horns” much power','much power')],
'feet':[R('AR','49','As by “feet” is signified the natural','the natural')],
'dark':[R('AR','413','The reason that “darkness” signifies this is because light signifies truth; and when the light is extinguished, there comes darkness.','there comes darkness.'),R('HH','123','“darkness” signifying falsity from evil, and “light” truth from good','truth from good')],
'three':[R('AR','505','That “three” signifies what is complete, thus to the end','thus to the end')],
'twelve':[R('AR','348','The number “twelve” signifies all, and is predicated of truths from good, because “twelve” is the product of “three” and “four” multiplied by each other','everything as to good')],
'four':[R('AR','348','the number “three” signifies everything as to truth, and the number “four” everything as to good','everything as to good')],
'water':[R('AR','50','that “waters” signify truths, and, specifically, natural truths, which are knowledges from the Word','from the Word')],
'flood':[R('Coronis','34','It is described by a “flood” for the reason that “waters” in the Word signify truths, and in the opposite sense falsities.','falsities.',passage='Gen 6–8')],
'blood':[R('AR','379','“blood” signifies the Divine truth of the Lord or of the Word','or of the Word'),R('TCR','179','“blood” signifying truth falsified.','truth falsified.')],
'beast':[R('AR','567','In all these places by “beasts” are signified men as to their affections.','as to their affections.')],
'bird':[R('AR','757','“birds” signify such things as are of the understanding and thought and thence of design, in each sense, both evil and good','both evil and good')],
'leopard':[R('AR','572','by “a leopard” is signified the affection or lust of falsifying the truths of the Word','the truths of the Word')],
'lion':[R('AR','241','That “a lion” signifies truth in its power','truth in its power')],
'dog':[R('AR','952','By “dogs” are meant the vilest men','the vilest men')],
'eagle':[R('AR','244','by “flying eagles” are signified knowledges from which understanding is derived','understanding is derived'),R('DP','20','Eagles also signify rapacious men with intellectual acumen','intellectual acumen')],
'swine':[R('AR','727','By “swine” are signified they who only love worldly riches, and not spiritual riches','not spiritual riches')],
'calf':[R('AR','242','by “a calf” is signified the affection of knowing','the affection of knowing'),R('TCR','205','calves and oxen signified the affections and powers of the natural man','powers of the natural man')],
'sea':[R('TCR','123','for here, as in many other places, the “sea” signifies hell.','signifies hell.',passage='citing Mark 4:39')],
'grass':[R('AR','401','“green grass” signifies man as to that of the church which is first conceived and also born in him','born in him')],
'rock':[R('TCR','342','for “rock” signifies truth, and also the Lord in respect to Divine truth.','Divine truth.')],
'write':[R('AR','639','“write” signifies that it may be for a remembrance to posterity','to posterity')],
'number':[R('AR','608','“number” signifying quality','signifying quality')],
'time':[R('AR','947','by “time” is signified state','is signified state')],
'hour':[R('AR','389','by “an hour” is signified a full state.','a full state.')],
'throne':[R('AR','14','That “the Lord’s throne” signifies heaven','signifies heaven')],
'fire':[R('AR','691','“fire” signifies the Divine love, and in the opposite sense, infernal love','infernal love')],
'burn':[R('AR','767','by “burning” is signified what is profane','what is profane')],
'pillar':[R('AR','191','by “pillar” is signified that which sustains the church and makes it firm, and this is the Divine truth of the Word.','the Divine truth of the Word.')],
'right':[R('AR','901','from his face are the east and west, and at the sides are the south and north, on the right side the south, and on the left side the north','on the left side the north')],
'wool':[R('AR','47','“wool” signifies good in ultimates','good in ultimates')],
'garment':[R('AR','166','That in the Word “garments” signify truths, and in the opposite sense falsities','in the opposite sense falsities')],
'judgment':[R('AR','668','by “judgment” is signified the Divine truth','the Divine truth')],
'night':[R('AR','922','by “night” is signified the opposite to light','the opposite to light')],
'glory':[R('AR','897','That “glory” signifies the Divine truth','the Divine truth')],
'staff':[R('AR','485','by “staff” is signified great power, such as man has from the Lord','from the Lord')],
'blind':[R('AR','210','By “the blind,” in the Word, are meant those who are without truths','without truths')],
'eye':[R('AR','48','by “eyes” is signified the understanding','the understanding')],
'sleep':[R('CL','194','That to “sleep” signifies to be in ignorance or unwariness','ignorance or unwariness')],
'weep':[R('AR','788','by “weeping” is signified mourning of soul','mourning of soul')],
'flesh':[R('AR','748','Because “flesh” signifies man’s proprium, and they who hate another assail the things that are his own with the purpose of destroying them, this therefore is signified by “eating flesh,”','by “eating flesh,”')],
'rejoice':[R('AR','557','by “rejoice” is signified its new state full of joy','full of joy')],
'father':[R('TCR','377','in the Word “husband” and “father” signify in the spiritual sense the good of charity','the good of charity')],
'hand':[R('AR','457','by “hands,” in the Word, is signified power','is signified power')],
'tower':[R('LJ','58','There also appeared some who were building a tower which should reach even to heaven where the angels are, but this was only representative of their machinations','of their machinations',passage='citing Gen 11:4')],
'book':[R('AR','256','That by “the book” is meant the Word','is meant the Word')],
'rolled':[R('AR','335','And heaven departed as a book rolled together signifies separation from heaven and conjunction with hell.','conjunction with hell.',passage='Rev 6:14')],
'seal':[R('AR','947','by “sealing” is signified to shut, and therefore by “not sealing” is signified to open','is signified to open')],
'abyss':[R('AR','422','By “the pit of the abyss” is signified the hell above described','the hell above described')],
'sword':[R('AR','323','That by “a sword” is signified truth combating against evils and falsities, and destroying them, and in the opposite sense, falsity combating against goods and truths, and destroying them','and destroying them')],
'wilderness':[R('AR','546','by “a wilderness” is signified where there are no longer any truths.','any truths.')],
'way':[R('AR','654','by “ways” are signified leading truths (n. 176), and, in the opposite sense, leading falsities','leading falsities')],
'land':[R('TCR','755','“the land” signifies the church, because the land of Canaan is meant, where the church was.','where the church was.')],
'high':[R('AR','336','by “mountains” are meant those who are in the good of love, because the angels dwell upon mountains','dwell upon mountains')],
'fear':[R('AR','628','That “to fear God” is to love him, by fearing to do evil because it is against him','because it is against him')],
'fountain':[R('AR','683','by “fountains of waters” are signified Divine truths thence','Divine truths thence')],
}
HIGHFIX=R('Divine Wisdom','80','From this it is that “high” signifies in the Word what is internal','what is internal')
# keyword (regex on gloss) -> direct keys, rule keys
MAP=[
 (r'\bbed\b',['bed'],[]),(r'\bwhite\b',['white'],['colors']),(r'\bblack\b',['black'],['colors','black']),(r'\bred\b',['red'],['colors']),
 (r'\bstars?\b',['star'],[]),(r'\bhorses?\b',['horse'],['beasts']),(r'\bteeth\b',['teeth'],[]),(r'\bhorns?\b',['horn'],['power','opposite']),
 (r'\bfoot\b|\bfeet\b',['feet'],[]),(r'\bdark',['dark'],[]),(r'\bthree\b',['three'],['numbers']),(r'\btwelve\b',['twelve'],['numbers']),
 (r'\bfour\b',['four'],['numbers']),(r'\b(one|eleven|seventy|thirty-seven|twenty-three|fifty-eight|seven)\b',[],['numbers']),
 (r'\bwater|\bsea\b',['water'],['opposite']),(r'\bflood|much water|torrent',['flood'],[]),(r'\bblood\b',['blood'],[]),
 (r'\bbeasts?\b|\banimals?\b|wild ass|\bass(es)?\b|camel|elephant|hyena|\bfox|boar|swine|\blions?\b|leopard|wol(f|ves)|\bdogs?\b',['beast'],['beasts']),
 (r'\bbirds?\b|eagle|raven|vulture',['bird'],['birds']),(r'leopard',['leopard'],[]),(r'\blions?\b',['lion'],[]),(r'\bdogs?\b',['dog'],[]),(r'eagle',['eagle'],[]),(r'swine',['swine'],[]),
 (r'\bcalf|\bcalves|\box\b|\boxen\b|\bbull|heifer|cattle',['calf'],['herd_flock']),(r'\bsheep|\blambs?\b|\brams?\b|\bflocks?\b',[],['herd_flock']),
 (r'lions?|leopards?|wol(f|ves)|hyenas?|fox|dogs|boars',[],['fierce_gentle']),
 (r'\bsea\b',['sea'],[]),(r'\bgrass',['grass'],[]),(r'\brock\b',['rock'],[]),(r'\bwrit',['write'],[]),(r'\bnumber\b',['number'],['numbers']),
 (r'\btime|\bseason|\bday\b',['time'],['time']),(r'\bhours?\b',['hour'],['time']),(r'\bthrone',['throne'],[]),(r'\bfire\b|\bflaming',['fire'],['casts']),
 (r'\bburn',['burn'],[]),(r'\bpillars?\b',['pillar'],[]),(r'\bright\b|\bsouth\b',['right'],['right']),(r'\bwool\b',['wool'],[]),
 (r'clothed in white',['garment'],[]),(r'judg|guilty',['judgment'],['casts']),(r'\bnight\b',['night'],[]),(r'glor',['glory'],[]),
 (r'\bstaff\b',['staff'],['anger']),(r'blind',['blind'],[]),(r'\beyes?\b',['eye'],['opposite']),(r'\bsleep|\blay down|lie down|\basleep',['sleep'],[]),
 (r'\bwe(e)?p',['weep'],[]),(r'\bflesh\b',['flesh'],['desolation']),(r'rejoic|\bjoy\b',['rejoice'],['opposite']),(r'\bfather\b',['father'],[]),
 (r'\bhands?\b',['hand'],['power']),(r'\btower\b',['tower'],['opposite']),(r'\bbooks?\b',['book'],[]),(r'roll|fold(ed)? .*up',['rolled'],['removal','order']),
 (r'seal',['seal'],[]),(r'abyss|\bdeep full|cleft|chasm',['abyss'],['casts']),(r'\bsword\b',['sword'],['opposite']),(r'wilderness',['wilderness'],['desolation']),
 (r'\bway\b|\bways\b',['way'],[]),(r'\bland\b',['land'],[]),(r'high place|high rock|summit',['high'],[]),(r'\bfear',['fear'],[]),(r'spring|fountain',['fountain'],[]),
 (r'wrath|angry|\bsmote\b|struck the earth|came down|terrible',[],['appears','anger']),(r'\bshepherds?\b',[],['opposite']),(r'\bhouse\b',[],['opposite']),
 (r'old house|new house|first, old one',[],['order','removal']),(r'\bword\b|first among them|kinds .*changed|all became white',[],['hearts']),
 (r'\bEnoch\b|Methuselah|Edna',[],['names']),(r'of themselves|by their head',[],['own','recipient']),(r'great and black horns',[],['own']),
 (r'\bdevour|\bswallow|tear|snatch|trample|bones|pick out',[],['desolation']),(r'perished and been dispersed|were left|all were good',[],['removal']),
]
IMG=p3.IMG
for pid,lst in IMG.items():
    for im in lst:
        # fix the misattributed AE 1232 reference
        for q in im['swedenborg']:
            if q['ref']=='AE 1232' and HIGHFIX: q.clear(); q.update(dict(HIGHFIX))
        g=im['gloss']
        dk=[];rk=[]
        for pat,d,r in MAP:
            if re.search(pat,g,re.I): dk+= [x for x in d if x not in dk]; rk+=[x for x in r if x not in rk]
        have={(q['ref'],q['text']) for q in im['swedenborg']}
        for k in dk:
            for q in D.get(k,[]):
                if q and (q['ref'],q['text']) not in have: im['swedenborg'].append(dict(q)); have.add((q['ref'],q['text']))
        rules=[]
        for k in rk:
            lab,qs=RULES[k]
            for q in qs:
                if q and (q['ref'],q['text']) not in have:
                    x={'rule':lab,**q}; rules.append(x); have.add((q['ref'],q['text']))
        if rules: im['rules']=rules
        if im['swedenborg'] and im.get('note','').startswith('No statement found'): del im['note']
        if not im['swedenborg'] and im.get('note','').startswith('No statement found'):
            im['note']='No direct statement found by keyword search in his theological works.'
FEW=R('AC','468','But the case with every church is that in course of time it decreases, and at last remains among a few','remains among a few')
import p1,p2
EXTRA={('17','ንእሱ'):([FEW],[]),('18','በቈለ'):(p1.HORN+D['horn'],['power']),('21','አቀሞ ውስተ መካነ ቀዳሚት'):([],['order']),
       ('21','ዘኢይሬኢ አልቦ'):(p2.EYES[:1]+D['eye'],['hearts']),('03','ውሉደ ምድር'):(p1.EARTH,[])}
for pid,lst in IMG.items():
    for im in lst:
        k=(pid,im['term'])
        if k in EXTRA:
            ds,rs=EXTRA[k]; have={(q['ref'],q['text']) for q in im['swedenborg']}
            for q in ds:
                if q and (q['ref'],q['text']) not in have: im['swedenborg'].append(dict(q)); have.add((q['ref'],q['text']))
            for r in rs:
                lab,qs=RULES[r]
                for q in qs:
                    if q and (q['ref'],q['text']) not in have: im.setdefault('rules',[]).append({'rule':lab,**q})
            if im['swedenborg'] and 'note' in im and im['note'].startswith('No direct'): del im['note']
SHEP=R('Charity','160','He therefore that entereth in by the Lord as the “door” into the sheepfold is a good shepherd.','(John 10:1–9).',passage='citing John 10:1–9')
PPEAGLE={'ref':'P&P Ezekiel 17','text':'the eagle is the understanding, and Lebanon the rational of the church.','passage':'Ezek 17'}
for pid,lst in IMG.items():
    for im in lst:
        g=im['gloss']; have={(q['ref'],q['text']) for q in im['swedenborg']}
        add=[]
        if re.search(r'\bshepherds?\b|\bfolds?\b|\bfold\b',g,re.I) and SHEP: add.append(SHEP)
        if re.search(r'eagle',g,re.I): add.append(PPEAGLE)
        for q in add:
            if (q['ref'],q['text']) not in have: im['swedenborg'].append(dict(q))
        if im['swedenborg'] and im.get('note','').startswith('No direct'): del im['note']
for pid,lst in IMG.items():
    for im in lst:
        if 'note' in im: im['note']=im['note'].replace(' found in Arcana Coelestia, Apocalypse Explained or Heaven and Hell.',' found in his theological works.')
        if 'note' in im: im['note']=im['note'].replace('No statement on fifty-eight found;','No statement on fifty-eight found in his theological works;')
        if 'rules' in im:  # keep rules after the direct statements and any note
            r=im.pop('rules'); n=im.pop('note',None)
            if n: im['note']=n
            im['rules']=r
