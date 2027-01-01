import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
import json,textwrap,yaml,sys,re
sys.path.insert(0,ROOT+'images')
import p4 as _p3, core as _core
IMG=_p3.IMG
P={p['id']:p for p in json.load(open(ROOT+'build/parts2.json'))}
def n(kind,ref,note,source=None,status=None):
    d={'kind':kind,'ref':ref,'note':note}
    if source: d['source']=source
    if status: d['status']=status
    return d
T,E,M,PA,R,O='text','source_language','manuscript','parallel','reading','open'

SOURCES=[
 ('charles_apot',"R. H. Charles, ed. The Apocrypha and Pseudepigrapha of the Old Testament in English. Vol. 2, Pseudepigrapha. Oxford: Clarendon Press, 1913. The Book of Enoch, section IV (chapters 83-90), in the electronic text scanned and edited by Joshua Williams, Northwest Nazarene College, 1995, https://www.ccel.org/c/charles/otpseudepig/enoch/ENOCH_4.HTM. Public domain. Base text of the parts."),
 ('hunt','Arthur S. Hunt, ed. The Oxyrhynchus Papyri, Part XVII. London: Egypt Exploration Society, 1927. No. 2069, "Apocalyptic Fragment", pp. 6-8. Public domain. https://archive.org/details/oxyrhynchuspapyrunse_81.'),
 ('charles1912','R. H. Charles, trans. The Book of Enoch, or 1 Enoch. Translated from the Editor\'s Ethiopic Text. Oxford: Clarendon Press, 1912. Public domain. Used for 90:13–15 and for Charles\'s notes; cited by page.'),
 ('bm','Henok ((Ethiopic Book of) Enoch), LIT1340EnochE. In Beta maṣāḥǝft: Manuscripts of Ethiopia and Eritrea, edited by Alessandro Bausi et al. Hiob-Ludolf-Zentrum für Äthiopistik, Universität Hamburg. https://betamasaheft.eu/works/LIT1340EnochE. "ed. 2" is its modern printed text, divided into verses. Licensed CC BY-SA 4.0 (http://creativecommons.org/licenses/by-sa/4.0/); the source_text fields of this file are taken from it unchanged and are under that licence.'),
 ('dillmann','August Dillmann, ed. Liber Henoch aethiopice. Leipzig: Vogel, 1851. Read as edition 1 in Beta maṣāḥǝft.'),
 ('nickelsburg','George W. E. Nickelsburg. 1 Enoch 1: A Commentary on the Book of 1 Enoch, Chapters 1–36; 81–108. Hermeneia. Minneapolis: Fortress Press, 2001. Cited by page; the textual apparatus by verse and note letter.'),
 ('dugan','Elena Dugan. "The Nature of the Beast: The Animal Apocalypse(s) of Enoch." PhD diss., Princeton University, 2021. http://arks.princeton.edu/ark:/88435/dsp01sx61dq363. Cited by page.'),
 ('jastrow','Marcus Jastrow. A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature. 2 vols. London: Luzac; New York: Putnam, 1903. Public domain. Cited s.v. (as given at sefaria.org).'),
 ('tiller','Patrick A. Tiller. A Commentary on the Animal Apocalypse of I Enoch. Early Judaism and Its Literature 4. Atlanta: Scholars Press, 1993.'),
 ('milik','J. T. Milik, ed., with Matthew Black. The Books of Enoch: Aramaic Fragments of Qumrân Cave 4. Oxford: Clarendon Press, 1976. Editio princeps of the Aramaic fragments 4Q204–4Q207 (4QEn^c–f); cited by siglum, fragment and column.'),
 ('AC','Emanuel Swedenborg. Arcana Coelestia. Translated by John Clowes, revised and edited by John Faulkner Potts. 12 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009. Cited by section.'),
 ('AE','Emanuel Swedenborg. Apocalypse Explained. Translated by John C. Ager, revised by John Whitehead. 6 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009. Cited by section.'),
 ('HH','Emanuel Swedenborg. Heaven and Hell. Translated by John C. Ager. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009. Cited by section.'),
('AR','Emanuel Swedenborg. Apocalypse Revealed. Translated by John Whitehead. 2 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('TCR','Emanuel Swedenborg. True Christian Religion. Translated by John C. Ager. 2 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('CL','Emanuel Swedenborg. Conjugial Love. Translated by Samuel M. Warren, revised by Louis H. Tafel. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('DP','Emanuel Swedenborg. Divine Providence. Translated by William F. Wunsch. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('WH','Emanuel Swedenborg. The White Horse. In Miscellaneous Theological Works, translated by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('WH-App','Emanuel Swedenborg. Appendix to The White Horse. In Miscellaneous Theological Works, translated by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('LJ','Emanuel Swedenborg. Last Judgment and Babylon Destroyed. In Miscellaneous Theological Works, translated by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('Coronis','Emanuel Swedenborg. Coronis, or Appendix to True Christian Religion. In Posthumous Theological Works, vol. 1, translated by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('Charity','Emanuel Swedenborg. The Doctrine of Charity. In Posthumous Theological Works, vol. 1, translated by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('Divine Wisdom','Emanuel Swedenborg. Divine Wisdom (posthumous). Printed with Apocalypse Explained, vol. 6, translated by John C. Ager, revised by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
('P&P','Emanuel Swedenborg. A Summary Exposition of the Internal Sense of the Prophetical Books of the Word of the Old Testament, and also of the Psalms of David. London: Swedenborg Society, 1896. Public domain; Internet Archive worksswedenborg35swed (OCR text). Cited by book and chapter.'),
('swedenborg_search','The corpus searched for the images: Arcana Coelestia, Apocalypse Explained, Heaven and Hell, Apocalypse Revealed, True Christian Religion, Divine Love and Wisdom, Divine Providence, Conjugial Love, New Jerusalem and Its Heavenly Doctrine, Brief Exposition, Interaction of Soul and Body, The White Horse with its Appendix, Earths in the Universe, Last Judgment, Continuation on the Last Judgment, the Four Doctrines (Lord, Sacred Scripture, Life, Faith) with Nine Questions, Coronis, Invitation to the New Church, Additions to True Christian Religion, Canons of the New Church, The Doctrine of Charity, De Verbo, Consummation of the Age, Last Judgment (posthumous), The Athanasian Creed, Divine Love, Divine Wisdom, Concerning the Lord and the Holy Spirit (all Standard Edition PDFs); the Spiritual Diary, translated by George Bush, John H. Smithson and James F. Buss, 5 vols. (London: James Speirs, 1883–1902; Internet Archive OCR text); A Summary Exposition of the Prophets and Psalms (1896; OCR text). Not searched: The Word Explained (only volume 1 is available online). The Spiritual Diary was searched but none of it is quoted, because its OCR text is too corrupt to quote word for word.'),
 ('flemming','Johannes Flemming and Ludwig Radermacher. Das Buch Henoch. Die griechischen christlichen Schriftsteller der ersten drei Jahrhunderte 5. Leipzig: J. C. Hinrichs, 1901. Greek of 89:42–49 on p. 114. Public domain. https://archive.org/details/dasbuchhenoc00flem.'),
 ('swete','Henry Barclay Swete, ed. The Old Testament in Greek according to the Septuagint. Vol. 3. Cambridge: Cambridge University Press. The Enoch fragments, including 89:42–49, in the appendix. Public domain. https://archive.org/details/oldtestgreek00unknuoft.'),
]

NOTES={}
NOTES['01']=[
 n(T,'85:1–2','Enoch tells his son Methuselah a second dream, which he saw on his bed before he took Edna as his wife. The whole vision is told by Enoch.','charles_apot'),
 n(PA,'83–84','The first dream (the flood) is told in chapters 83–84; 90:42 returns to it.','charles_apot'),
]
NOTES['02']=[
 n(T,'85:3','A bull comes forth from the earth, and it is white. After it a heifer, and with her two calves, one black and one red.','charles_apot'),
 n(T,'85:4','The black one strikes the red one and pursues it over the earth; from then on the red one is no longer seen. Nothing more is said about the red one: no character, no death.','charles_apot'),
 n(T,'85:5','The black one grows, a heifer comes to it, and many cattle come from it that are like it and follow it.','charles_apot'),
 n(T,'85:6–7','The first heifer leaves the presence of the first bull, seeks the red one, does not find it and laments. The first bull comes to her and quiets her, and from then on she does not cry out.','charles_apot'),
 n(T,'85:8','She bears another white bull, and after it many bulls and black cows.','charles_apot'),
 n(T,'85:9–10','That white bull grows great; many white cattle come from it, like it, and beget many, one following the other.','charles_apot'),
 n(E,'85:4, 5, 10','The black one\'s pursuing (85:4, wa-talawo dibā mədr), the black cattle following it (85:5) and the white cattle following one another (85:10) are one verb, talawa, "to follow".','bm ed. 2; dillmann'),
 n(E,'85:4','The striking is gʷadʾa. The same verb is used of the first ram striking the sheep (89:44) and of the second ram striking the beasts (89:49); Dillmann also has it in 88:2. Other verbs for striking exist (zabaṭa 89:20; wagaʾa 89:43).','bm ed. 2; dillmann'),
 n(M,'85:4','Nickelsburg marks the clause "pursued it over the earth" as doubtful; Tiller proposed a passive.','nickelsburg 371'),
 n(E,'85:7','"quieted her" is ʾarmama (causative). The same verb is used of the sheep falling silent (89:20; 90:11) and of the Lord being silent (89:58, 75).','bm ed. 2'),
 n(T,'85–89:21','No animal is led in the first age. The verb for leading (marḥa) is first used in 89:22 and never of cattle. No eyes are said to be opened or blinded before the sheep.','bm ed. 2; check'),
 n(R,'85:3','Number two is the quality of love and wisdom, good and truth. Here two come forth together, and one strikes the other.','owner; resolution','owner'),
 n(R,'85:3','The bull is celestial good, the affection for that good, and from it all else comes forth.','owner','owner'),
 n(PA,'85:3–4','Black is what is man\'s own; the black lamb is "an own that is innocent" (Jacob takes the black lambs, Gen 30:32).','AC 3993–3994','owner_accepted'),
 n(PA,'Gen 4','Historical correlate: Adam, Eve, Cain, Abel, Seth.','aa_report'),
 n(O,'85:3–8','What the red calf, the heifer\'s searching and her being quieted are in this landscape has not been read yet.'),
]
NOTES['03']=[
 n(M,'86:3','The Aramaic preserves "…ריא" before "in the midst" (במצ[יע]); Milik restores "they turned into bulls" (והתהפכו תו]ריא). The Ethiopic ed. 2 has "were with them".','milik 4QEn^f 1 5'),

 n(T,'86:1','A star falls from heaven, arises, and eats and pastures among the cattle. No light is said of it.','charles_apot; check'),
 n(T,'86:2','The large and the black cattle change their stalls, their pastures and their calves, and begin to lament with one another.','bm ed. 2'),
 n(T,'86:3','Many stars come down and are cast down from heaven to the first star, and are among the calves and pasture with them.','bm ed. 2'),
 n(T,'86:4–6','They let out their members like horses and mount the cows; the cows bear elephants, camels and asses. The cattle are afraid; there is biting, devouring and goring with horns; the offspring devour the cattle, and the children of the earth tremble and flee.','charles_apot'),
 n(M,'86:2','Charles has "began to live with each other"; the Ethiopic has "began to lament with one another".','bm ed. 2; charles_apot'),
 n(E,'86:3','tagadfu can be reflexive ("cast themselves down") or passive ("were cast down").','bm ed. 2; check'),
 n(M,'86:3','Nickelsburg and Charles have "they became bulls" among the calves; the Ethiopic text in Beta maṣāḥǝft ed. 2 says only that they were with them. Nickelsburg notes the clause as uncertain.','nickelsburg; charles_apot; bm ed. 2; check'),
 n(M,'86:5','In the Ethiopic the subject of "began to bite … and to gore with their horns" may still be the cattle. Who bites and gores is not certain.','bm ed. 2'),
 n(T,'86:4','The elephants, camels and asses are begotten by the stars on the cows. They are not of the line of the white bull.','check'),
 n(PA,'86:1, 3','Stars "signify the knowledges of good and truth", also where a star falls from heaven (Rev 8:10).','AC 4697','owner_accepted'),
 n(PA,'86:4','Camels are the general memory-knowledges of the natural person; asses are memory-knowledge. The elephant was not found explained in the sections searched.','AC 3048; AC 5492'),
 n(PA,'86:4','Of the giants of Genesis: they came to be when what is holy was sunk in cupidities, and such a birth "must needs make light of and profane the holy things of faith".','AC 582'),
 n(PA,'1 En 6–11; Gen 6:1–4','The descent of the Watchers. The names of the three animals sound in Aramaic like those of the three classes of giants.','nickelsburg 373'),
 n(O,'86:1–6','Not yet read as a whole.'),
]
NOTES['04']=[
 n(T,'87:1','They gore and devour one another, and the earth begins to cry aloud.','charles_apot'),
 n(T,'87:2','Beings like white men come forth from heaven; one came forth from that place (other manuscripts: four), and three with them.','bm; dillmann; charles1912 188'),
 n(M,'87:2','The manuscripts divide. Charles 1912, 188 (note on 87:2): "Four (a), β \'one\'"; and "With them (m). a–m, β \'with him\'". Both editions given here read "one" (ed. 2 ወአሐዱ; Dillmann ወ፩); ed. 2 has "with them" (ምስሌሆሙ), Dillmann "with him" (ምስሌሁ). Charles prints "four … with them". Later verses speak of "those four" (88:1, 88:3, 89:1).','charles1912 188; bm; dillmann'),
 n(T,'87:3–4','The three take Enoch by the hand, raise him from the generations of the earth to a high place, and show him a tower high above the earth, with all the hills lower. He is to stay there until he sees all that happens to the elephants, camels, asses, the stars and the cattle.','charles_apot'),
 n(T,'87:3–4','This is the place from which Enoch sees everything that follows. The account is his, not the flock\'s.','check'),
 n(O,'87:2','Four, three and seven: not yet read here.'),
]
NOTES['05']=[
 n(T,'88:1','One of the four binds the first star hand and foot and throws it into an abyss, narrow, deep, horrible and dark.','charles_apot'),
 n(T,'88:2','One draws a sword and gives it to the elephants, camels and asses; they strike one another, and the earth quakes.','charles_apot'),
 n(T,'88:3','One stones them from heaven, binds all the great stars and throws them into an abyss of the earth.','charles_apot'),
 n(E,'88:2','"strike one another" is gʷadʾa in Dillmann.','dillmann'),
 n(PA,'1 En 10:4–12','Asael bound; the giants destroy one another.','charles1912'),
]
NOTES['06']=[
 n(M,'89:1','Aramaic: the one of the four comes "to one of the bulls" (על חד מן תוריא); the vessel is ערב, a boat ("he made for himself a boat", ע]בד לה ערב חדה).','milik 4QEn^e 4 i 13–14'),
 n(M,'89:2','Aramaic: "seven sluices pouring out" (מרזבין שבעה שפכין).','milik 4QEn^e 4 i 16'),
 n(M,'89:6','Aramaic: "and the boat floated above the waters, and all the bulls … and the elephants sank" (ופיליא ירו).','milik 4QEn^e 4 i 20–21'),

 n(T,'89:1','One of the four goes to the white bull and teaches it a mystery. It was born a bull and became a man, built a great vessel and dwelt in it; three bulls dwelt with it in the vessel, and it was covered over.','charles_apot'),
 n(M,'89:1','Both Ethiopic editions read "while it trembled" (ʾənza yərʿəd); Charles has "without his being terrified".','bm ed. 2; dillmann; charles_apot'),
 n(M,'89:1','The Aramaic says only that it was instructed and made the vessel; "became a man" is in the Ethiopic.','milik 238'),
 n(T,'89:1','Where the three bulls come from is not said. They dwell with it.','check'),
 n(T,'89:2–4','Seven water-torrents on a high roof; fountains open in the floor of a great enclosure; the water rises above it.','charles_apot'),
 n(T,'89:5–6','The cattle of the enclosure sink and perish. The vessel floats, and all the cattle, elephants, camels and asses sink. No exception is made for white cattle.','charles_apot'),
 n(T,'89:7–9','The water runs off, the vessel settles, the darkness retires and light appears. The white bull that became a man comes out with the three bulls, one white like it, one red as blood, one black; and the white bull departs from them.','charles_apot'),
 n(R,'89:1','Noah, Moses and David represent the word among men, in the different states in which it comes to men. Here it comes as a mystery that is taught.','owner','owner'),
 n(R,'89:2','Seven is the quality of fulfilment and holiness; its opposite is the profane. The same water carries the vessel and drowns the cattle.','owner; AC 5268','proposed'),
 n(PA,'Gen 6–9','Historical correlate: Noah and the flood; Shem, Ham, Japheth.','aa_report'),
]
NOTES['07']=[
 n(M,'89:12','Aramaic: the second birth is "a black boar" (חזי]ר אכום) and "a ram of the flock" (דכר די ען); the Ethiopic has "a white sheep".','milik 4QEn^d 2 i 26; milik 222–223'),

 n(T,'89:10','The three begin to beget beasts of the field and birds of every kind: lions, leopards, wolves, dogs, hyenas, wild boars, foxes, conies, pigs, falcons, vultures, kites, eagles and ravens. Among them a white bull is born.','nickelsburg; charles_apot'),
 n(M,'89:10','Charles lists "tigers" and "squirrels" where Nickelsburg has "leopards" and "conies".','charles_apot; nickelsburg'),
 n(T,'89:11','They begin to bite one another. The white bull begets a wild ass and a white bull; the wild asses multiply.','charles_apot'),
 n(T,'89:12','That bull begets a black wild boar and a white sheep; the boar begets many boars, and the sheep twelve sheep.','charles_apot'),
 n(T,'89:12–90:37','After 89:12 no bull appears until 90:37, and black is not named again until 90:38.','check'),
 n(R,'89:10','The beasts are various states of the ego (selfhood) that devour.','owner','owner'),
 n(PA,'89:10','Wild beasts are "the falsities and evils which are of the loves of self and of the world".','AC 9335','owner_accepted'),
 n(PA,'89:10','Lion: "the evil of the love of self in its power" (and in the good sense the good of celestial love in its power).','AC 6367'),
 n(PA,'89:10','Wolf: what seizes and scatters; the evil opposed to innocence, which seeks to destroy it.','AC 6441; AE 780'),
 n(PA,'89:10','Leopard: reasonings that are discordant yet appear to cohere.','AE 780'),
 n(PA,'89:10','Boar out of the forest (Ps 80:13): the evil lusts of the natural man.','AE 388'),
 n(PA,'89:10','Dogs that "know not satiety" (Isa 56:11): those who care for nothing but worldly and earthly things; dogs as lusts and appetites (Matt 7:6). In the good sense the dog is the appetite for truth (Judg 7:5).','AE 376; AE 1044; AE 455'),
 n(PA,'89:10','Birds: in the good sense things of the understanding; fierce birds the falsities of reasoning. Eagle in the opposite sense: reasonings that are not true. Raven: gross and dense falsities.','AC 988; AC 3901; AC 866'),
 n(O,'89:10','Fox and hyena: no explanation found in Swedenborg so far.'),
 n(R,'89:12','The sheep have affection for truth, and from it good.','owner','owner'),
 n(PA,'Gen 10–35','Historical correlate: Abraham, Ishmael, Isaac, Esau, Jacob and his twelve sons.','aa_report'),
]
NOTES['08']=[
 n(M,'89:14','Aramaic: "and the ram led" (ודבר דכרא) where the Ethiopic has "the Lord brought".','milik 4QEn^e 4 ii 16; milik 223'),

 n(T,'89:13','The twelve give one of themselves to the wild asses; the wild asses give it to the wolves, and it grows up among the wolves.','charles_apot'),
 n(T,'89:14','The Lord brings the eleven to dwell and pasture with it among the wolves; they multiply and become many flocks.','charles_apot'),
 n(M,'89:14','The Ethiopic names "the Lord" here; the Aramaic has "the ram".','nickelsburg; milik'),
 n(T,'89:15','The wolves oppress them, destroy their little ones and throw their young into a river; the sheep cry out for their little ones and complain to their Lord.','charles_apot; bm ed. 2'),
 n(T,'89:16','One sheep escapes to the wild asses. The sheep lament, cry and beseech their Lord with all their might, until the Lord of the sheep comes down at their voice from a lofty abode, comes to them and sees them.','charles_apot'),
 n(T,'89:17–18','He calls the sheep that had escaped and speaks with it about the wolves, that it should admonish them. Another sheep meets it and goes with it; the two enter the assembly of the wolves and admonish them.','charles_apot'),
 n(T,'89:19','After that the wolves oppress the sheep exceedingly, with all their power, and the sheep cry aloud.','charles_apot'),
 n(T,'89:20','The Lord comes to the sheep and begins to strike the wolves; the wolves lament; the sheep fall silent and cry no more.','charles_apot'),
 n(E,'89:16, 19, 21, 57','"With all their might" (ba-kʷəllu ḫaylomu) is said of the sheep crying (89:16), of the wolves oppressing (89:19) and pursuing (89:21), and of Enoch crying (89:57).','bm ed. 2'),
 n(E,'89:20','The Lord\'s striking of the wolves is zabaṭa, not gʷadʾa.','bm ed. 2; check'),
 n(R,'89:15–20','Proposed: when the sufferer cries, the Lord comes. Counter-evidence: in 90:17 the scribe shows his book and in 90:18 the Lord comes; several cries were left out of the earlier list (89:31, 89:53, 90:3b).','check','proposed'),
 n(PA,'Exod 1–12','Historical correlate: Joseph, Egypt, Moses and Aaron, Pharaoh.','aa_report'),
]
NOTES['09']=[
 n(T,'89:21','The sheep go out from among the wolves; the eyes of the wolves are blinded, and the wolves pursue the sheep with all their power.','charles_apot'),
 n(T,'89:22','The Lord of the sheep goes with them as leader, and all his sheep follow him; his face is dazzling, glorious and terrible to see.','charles_apot'),
 n(T,'89:23–25','The wolves pursue them to a sea; the sea divides, the Lord leads them and stands between them and the wolves; the wolves, not seeing the sheep, go into the sea after them.','charles_apot'),
 n(T,'89:26–27','When they see the Lord of the sheep they turn to flee from before his face; the sea gathers itself and covers them; all the wolves that pursued perish.','charles_apot'),
 n(E,'89:21–27','talawa ("follow, pursue") five times: 89:21, 22, 23, 25, 27. In 89:22 it is the sheep following their Lord; in the others the wolves pursuing the sheep.','bm ed. 2; check'),
 n(E,'89:22','marḥa ("lead") is used here for the first time, of the Lord.','bm ed. 2; check'),
 n(T,'89:24, 26','The one sea stands aside for the sheep and covers the wolves.','charles_apot'),
 n(PA,'Exod 14','Historical correlate: the crossing of the sea.','aa_report'),
]
NOTES['10']=[
 n(M,'89:28','Aramaic: "[and they went to] the wilderness, a place where [there was no] …" (צדיותא אתר זי) and "their eyes were opened" (ועיניהון התפתח[ו]).','milik 4QEn^e 4 iii 16–17'),
 n(M,'89:29','Aramaic: "a high (rock)" (חד רם); "the summit" (לר[אש]).','milik 4QEn^e 4 iii 19; milik 4QEn^d 2 ii 27'),
 n(M,'89:31','The two Aramaic copies give "afraid and trembling" in opposite order (4QEn^c 4 1 against 4QEn^d 2 ii 30).','milik 224'),

 n(T,'89:28','The sheep come into a wilderness where there is no water and no grass, and they begin to open their eyes and to see. The Lord pastures them and gives them water and grass, and that sheep goes and leads them.','charles_apot; bm ed. 2'),
 n(E,'89:28; 90:6','The sentence "and they began to open their eyes and to see" occurs here and in 90:6 and nowhere else (ed. 2). In Dillmann the word order in 90:6 differs (ʾaʿyəntihomu yəkśətu).','bm ed. 2; dillmann; check'),
 n(E,'89:28','The one who leads (marḥa) here is the sheep (Moses), not the Lord.','bm ed. 2; check'),
 n(T,'89:29–30','The sheep goes up to the summit of a lofty rock; the Lord sends it to them. The Lord stands before them; his appearance is great, terrible and majestic; all the sheep see him and are afraid before his face.','charles_apot'),
 n(T,'89:31','They fear and tremble, and cry to the sheep that is with them: "We are not able to stand before our Lord or to behold him." They ask nothing of it.','charles_apot; check'),
 n(T,'89:32–33','The sheep goes up again; the sheep begin to be blinded and to stray from the way it showed them, and it does not know. The Lord is exceedingly wrathful against them; the sheep learns of it, comes down and finds most of them blinded and fallen away.','charles_apot'),
 n(T,'89:34–35','They fear it and want to return to their folds. It takes other sheep, comes to those who had fallen away, kills them, and brings the others back to their folds.','charles_apot'),
 n(R,'89:29–36','Moses: the word coming to men in another state.','owner','owner'),
 n(PA,'89:30–32','Apocalypse of Adam: "And the Lord, the God who had created us, stood before us … then darkness came upon our eyes."','linssen V 66,14–25'),
 n(PA,'Exod 15–20; 32','Historical correlate: wilderness, Sinai, the golden calf, the Levites.','aa_report'),
 n(O,'89:31','Do not import Exod 20:19 (the people ask Moses to speak for them). The vision does not say it.','check'),
]
NOTES['11']=[
 n(T,'89:36','The sheep becomes a man, builds a house for the Lord of the sheep, and makes all the sheep stand in that house (Ethiopic ʾaqomomu, "made them stand").','charles_apot; bm ed. 2'),
 n(T,'89:37–38','The sheep that had met it falls asleep; the great sheep perish and little ones arise; they come to a stream. The leader that became a man is separated from them and falls asleep; all the sheep seek it and cry over it greatly.','charles_apot'),
 n(T,'89:39–40','They stop crying and cross the stream; two sheep arise as leaders. They come to a good, pleasant and glorious land and are satisfied, and that house is in their midst in the pleasant land.','charles_apot'),
 n(PA,'89:36; 90:28–29','Two states in one who is being made new: "Before regeneration man acts from obedience; but after regeneration from affection", and "in the former state truth rules, but in the latter good rules".','AC 8505','owner_accepted'),
 n(PA,'Deut 34; Josh','Historical correlate: the death of Moses and Aaron, Joshua and Caleb, the land.','aa_report'),
]
NOTES['12']=[
 n(M,'89:43','Aramaic: "with his horns" (בקרנוהי) is preserved.','milik 4QEn^d 2 iii 27'),
 n(M,'89:44','Aramaic: the line ends "in the way" (בארח) before a blank; with the Greek "its way … no way" (ὁδόν, ἀνοδίᾳ) against the Ethiopic "its glory".','milik 4QEn^d 2 iii 30; milik 225'),

 n(T,'89:41','Sometimes their eyes are opened and sometimes blinded, until another sheep arises, leads them, brings them all back, and their eyes are opened.','charles_apot'),
 n(T,'89:42–43','Dogs, foxes and wild boars devour the sheep, until the Lord raises up a ram from among them (Ethiopic: another sheep, one of them, a ram) which leads them. The ram butts the dogs, foxes and boars until it has destroyed them.','charles_apot; bm ed. 2'),
 n(E,'89:43','The first ram\'s butting is wagaʾa (yəwgāʾ), not gʷadʾa.','bm ed. 2; dillmann; check'),
 n(T,'89:44','The sheep whose eyes were opened see that ram until it forsakes its glory and begins to strike the sheep, tramples them and behaves unseemly.','charles_apot'),
 n(M,'89:44','"forsook its glory" is the Ethiopic; Nickelsburg\'s "forsook its path" follows the Greek.','nickelsburg note 44a; flemming 114'),
 n(E,'89:44','"forsook" is ḫadaga; "strike" is gʷadʾa, as in 85:4.','bm ed. 2'),
 n(T,'89:45–46','The Lord sends this sheep to another sheep to raise it up as ram and leader instead of the ram that had forsaken its glory. It goes to it, speaks with it alone, raises it as ram, ruler and leader; meanwhile the dogs oppress the sheep.','nickelsburg; charles_apot'),
 n(M,'89:45','Charles has "the lamb to another lamb"; the Ethiopic has "sheep" (bagəʿ).','dillmann; charles_apot'),
 n(M,'89:46','The Ethiopic has "alone" (la-baḥtitu). "In silence" (σιγῇ) stands only in the Greek.','bm ed. 2; dillmann; flemming 114'),
 n(T,'89:47','The first ram pursues the second, which flees; the dogs pull down the first ram.','charles_apot'),
 n(E,'89:47','"pursued" here is sadada ("drive out"), not talawa.','bm ed. 2'),
 n(T,'89:48','The second ram arises and leads the little sheep; it begets many sheep and falls asleep; a little sheep becomes ram in its place, ruler and leader.','bm ed. 2; charles_apot'),
 n(M,'89:48–49','Charles moves the second half of 89:48 after 89:49 ("48b"). The text above keeps the Ethiopic order.','charles_apot; bm ed. 2'),
 n(T,'89:49','The sheep grow and multiply; all the dogs, foxes and boars fear and flee from it; the ram strikes and kills the beasts; the beasts no longer prevail among the sheep and snatch nothing at all from them.','charles_apot; bm ed. 2'),
 n(E,'89:49; 90:4','gəmurā ("at all") occurs only in 89:49 (nothing at all snatched) and 90:4 (no flesh at all left).','bm ed. 2; check'),
 n(T,'89:50','The house becomes large and broad, built for the sheep; a high and great tower is built on it for the Lord; the house is low, the tower raised up and high; the Lord stands on the tower, and they offer a full table before him.','charles_apot'),
 n(E,'89:50','"it was high" (kona nawiḫa); "the Lord … stood upon that tower"; the table is "brought near before him" (ʾaqrabu ba-qədmehu), the word for offering.','bm ed. 2'),
 n(M,'89:42–49','The Greek excerpt is headed "From the book of Enoch, a citation". In 89:47 "it is written next" (ἑξῆς δὲ τούτοις γέγραπται, ὅτι) and "he says" (φησίν) are the excerptor\'s words.','flemming 114'),
 n(M,'89:43','The Greek gives the ram\'s acts in detail: it butts and pursues with its horns, strikes (ἐνετίνασσεν) the foxes, then the boars, destroys many boars, and then "…το" the dogs. The damaged word is read differently: a gap (Flemming and Radermacher), [ἐλυμήνα]το, a conjecture of Kirkpatrick (Swete), ἤρξαντο (Milik 1976, 225).','flemming 114; swete; milik 225'),
 n(M,'89:44','Greek: the sheep "whose eyes were opened" (plural) watch the ram "until it left its way (ὁδόν) and began to go where there is no way (ἀνοδίᾳ)". The Ethiopic has "forsook its glory" and adds that it struck and trampled the sheep.','flemming 114; bm ed. 2'),
 n(M,'89:45–46','Greek: "this lamb" (ἄρνα) is sent to "another lamb"; it speaks to it "in silence, alone" (σιγῇ κατὰ μόνας). The Ethiopic has "sheep" and "alone" only.','flemming 114; bm ed. 2'),
 n(M,'89:47–49','Greek: the first ram "pursued" (ἐπεδίωκεν) the second; the second "leaping up" (ἀναπηδήσας) led the sheep; the sheep grew and multiplied, and all the dogs and foxes fled from it and feared it. The excerpt ends there: it has nothing of the second ram begetting sheep, the little sheep made ram, the killing of the beasts, or "nothing at all".','flemming 114; swete'),
 n(R,'89:42–49','Horns are power.','owner; AC 2832','owner'),
 n(R,'89:45–48','David: the word coming to men in another state.','owner','owner'),
 n(PA,'Judg; 1–2 Sam; 1 Kgs 6–8','Historical correlate: the judges, Samuel, Saul, David, Solomon and the temple.','aa_report'),
]
NOTES['13']=[
 n(T,'89:51–53','The sheep stray in many ways and forsake their house. The Lord calls some and sends them; the sheep kill them. One escapes, cries aloud over the sheep, and the Lord brings it up to Enoch and lets it dwell there. Many others are sent to testify and lament.','charles_apot'),
 n(T,'89:54','When they forsake the house of the Lord and his tower they go wholly astray and their eyes are blinded; the Lord of the sheep works much slaughter among them.','charles_apot; nickelsburg; check'),
 n(T,'89:55–56','He gives them over into the hands of lions, leopards, wolves, hyenas, foxes and all the beasts, which begin to tear them in pieces. He forsakes their house and their tower and gives them all to the lions.','charles_apot; bm ed. 2'),
 n(T,'89:57','Enoch cries with all his power and appeals to the Lord about the sheep.','charles_apot'),
 n(T,'89:58','He is silent, though he sees it, and rejoices that they are devoured, swallowed and robbed, and leaves them to be devoured.','charles_apot; bm ed. 2'),
 n(E,'89:44–65','ḫadaga ("forsake, leave") is used of the ram (89:44), the sheep (89:51, 54), the Lord (89:55, 56, 58) and the shepherds (89:65). In 89:56 Dillmann has the singular, ed. 2 the plural.','bm ed. 2; dillmann'),
 n(E,'89:58; 90:33; 90:38','The Lord rejoices with one verb, tafaśśəḥa, three times: here, when all have returned (90:33), and over the first of the changed and all the bulls (90:38).','bm ed. 2; check'),
 n(T,'89:33; 89:54; 90:15; 90:18','The Lord is also wrathful (89:33), works slaughter (89:54), comes in wrath (90:15) and takes the staff of his wrath (90:18).','check'),
 n(T,'89:58','It is Enoch who tells that the Lord rejoiced; he sees from the place to which he was raised (87:3–4).','check'),
 n(PA,'89:58','"Jehovah, or the Lord, appears to everyone according to his quality."','AC 1861; AC 8819'),
 n(R,'89:58','An earlier proposal read the joy as the giving seen by those who have turned away, because the history is told from where they stand. The frame contradicts the second half: Enoch tells it.','check','withdrawn'),
 n(O,'89:58','The Lord\'s silence and joy are not yet read.'),
 n(PA,'1–2 Kgs','Historical correlate: the divided kingdoms, the prophets, Elijah (89:52).','aa_report'),
]
NOTES['14']=[
 n(T,'89:59–60','He calls seventy shepherds and casts the sheep to them to pasture; each is to do what he commands. He delivers them numbered and tells them which are to be destroyed: "and them destroy ye".','charles_apot'),
 n(T,'89:61–63','He calls another to watch: the shepherds will destroy more than commanded. He is to record every excess, how many they destroy by the command and how many of themselves (ba-rəʾsomu), and read it out as testimony against them.','charles_apot; bm ed. 2'),
 n(T,'89:64','The shepherds are not to know it; he is not to declare it to them nor admonish them, only record.','charles_apot'),
 n(T,'89:60–62','Destruction itself is commanded. The line runs between destroying as commanded and destroying more than commanded.','check'),
 n(R,'89:59','The shepherds are truth brought, or truth perverted.','owner','owner'),
 n(PA,'89:59','A shepherd who "does not lead to the good of charity and teach it, is not a true shepherd".','AC 343'),
 n(PA,'Jer 12:9–10','"Many shepherds have destroyed my vineyard … gather together every wild beast of the field": shepherds as those who teach, the wild beasts as the lusts and falsities of the loves of self and the world.','KJV; AE 388'),
 n(PA,'Jer 25:11–12; 29:10','The seventy years: of punishment for Babylon (25:12) and of return (29:10). Source of the number.','KJV; nickelsburg 391'),
 n(R,'89:59','Seventy holds the qualities of two, five and seven. Proposed: holy and profane at once, as received and as claimed.','owner; resolution; AC 5268','proposed'),
]
NOTES['15']=[
 n(T,'89:65–66','The shepherds kill and destroy more than they were told and give the sheep to the lions. Lions and leopards eat the greater part; the wild boars eat with them; they burn the tower and pull down the house.','charles_apot'),
 n(T,'89:67','Enoch grieves over the tower; afterwards he cannot see whether the sheep enter that house.','charles_apot'),
 n(T,'89:68–71','The shepherds give the sheep to all the beasts; each receives a number in his time, and it is written in a book. The writer records each destruction, carries the book up and shows it to the Lord, who reads it, seals it and lays it down.','charles_apot'),
 n(PA,'2 Kgs 24–25','Historical correlate: the fall of Jerusalem and the exile.','aa_report'),
]
NOTES['16']=[
 n(T,'89:72','The shepherds pasture for twelve hours; three sheep turn back, come, enter and begin to rebuild all that had fallen of the house; the wild boars try to hinder them and cannot.','charles_apot'),
 n(M,'89:72','Whether the "twelve hours" close the preceding period or open the next is ambiguous. Nickelsburg divides the verse (72a/72b).','dugan 138; nickelsburg 392–93'),
 n(T,'89:73','They build again as before; they raise up the tower, and it is called the high tower; they begin again to place a table before the tower, and all the bread on it is polluted and not pure.','charles_apot'),
 n(E,'89:50; 89:73','Tower: "it was high" (89:50) against "it was called the high tower" (yəssammay māḫfada nawiḫa, 89:73). Table: "brought near before him" (89:50) against "placed before the tower" (yānabbəru qədma māḫfad, 89:73).','bm ed. 2'),
 n(T,'89:73','That the Lord stands on the rebuilt tower is not said. It is not said either that he does not.','nickelsburg 394; check'),
 n(T,'89:74–75','The eyes of the sheep are blinded and their shepherds\' likewise; they are delivered to destruction, trampled and devoured. The Lord is silent until all the sheep are scattered and mixed with the beasts.','charles_apot; bm ed. 2'),
 n(T,'89:76–77','The writer carries the book up, reads it before the Lord, implores him on their account, and testifies against the shepherds; then he lays the book down beside him and departs.','charles_apot'),
 n(PA,'Mal 1:7, 12','"Ye offer polluted bread upon mine altar … ye have profaned it, in that ye say, The table of the LORD is polluted."','KJV; nickelsburg 395'),
 n(R,'89:73','The opposite of the holy is the profane.','owner; AC 5268','owner'),
 n(PA,'89:73','"No one can profane that of which he does not know the nature or the existence."','AC 1059'),
 n(PA,'Ezra; Neh','Historical correlate: the return and the second temple.','aa_report'),
]
NOTES['17']=[
 n(T,'90:1','Thirty-seven shepherds pasture in the same way and complete their times like the first; others receive the sheep into their hands.','bm ed. 2; dillmann'),
 n(M,'90:1','Every Ethiopic manuscript reads thirty-seven; editors, including Charles, print thirty-five.','dugan 138 n. 269; nickelsburg apparatus 90:1a'),
 n(T,'90:2','All the birds of heaven come, eagles, vultures, kites and ravens, the eagles leading all the birds; they devour the sheep, pick out their eyes and devour their flesh.','charles_apot'),
 n(E,'90:2','The eagles "lead" with marḥa, the verb used of the Lord leading in 89:22.','bm ed. 2'),
 n(T,'90:3','The sheep cry out because their flesh is devoured by the birds; Enoch cries out and laments in his sleep over the shepherd who pastured them.','charles_apot; bm ed. 2'),
 n(T,'90:4','The sheep are devoured by the dogs, the eagles and the kites; they leave no flesh at all on them, nor skin nor sinew, until only their bones remain; the bones fall to the earth, and the sheep become few.','charles_apot; bm ed. 2'),
 n(T,'90:5','Twenty-three shepherds pasture, and they complete in their times fifty-eight times.','charles_apot; bm ed. 2'),
 n(M,'90:1; 90:5','Read as running totals (12 + 23 + 23), fifty-eight fits thirty-five and not thirty-seven. The verse can also be read as twenty-three shepherds completing fifty-eight "times". Both numbers stand in all manuscripts. Neither is to be corrected.','dugan 138–139'),
 n(R,'90:1; 90:5','Thirty-seven and twenty-three are undivided qualities not yet understood. They are read from the states they count; the gap is left open.','owner; resolution','owner'),
 n(PA,'Jer 25:3; 52:30–34; 2 Chr 7:10','Twenty-three years of speaking, "but ye have not hearkened" (Jer 25:3). In the twenty-third year the last captives are carried away (Jer 52:30). In the thirty-seventh year the captive king is brought out of prison and eats before the king of Babylon until he dies (52:31–34). On the twenty-third day Solomon sends the people home glad (2 Chr 7:10).','KJV'),
 n(PA,'90:3–4','Flesh is what is one\'s own in the will; bone what is one\'s own in the understanding.','AC 3812'),
 n(PA,'90:4','Sin bound the mind in bone, the thought in sinew, the insight in vein, the counsel in flesh, the consideration in skin; the Light Mind releases the mind from the bone, and so on.','gardner Coptic p. 95'),
 n(PA,'Ezek 37:1–10','Bones that receive sinews, flesh and skin, then breath. The order in 90:4 (flesh, skin, sinew, bones) is not Ezekiel\'s in reverse.','KJV; check'),
 n(PA,'90:3–6','Those being formed anew are brought into desolation even to despair, so that what they are persuaded of from their own "may be broken", and "then for the first time receive comfort and help from the Lord". In Hagar\'s story "the voice of the child, and not Hagar\'s" is heard.','AC 2682; AC 2694; AC 2691','proposed'),
 n(T,'90:3','No one is said to come at the cry of the sheep.','check'),
 n(PA,'Dan; 1–2 Macc','Historical correlate: the Greek rulers.','aa_report'),
]
NOTES['18']=[
 n(T,'90:6','Lambs are born of those white sheep; they begin to open their eyes and to see, and to cry to the sheep.','charles_apot'),
 n(T,'90:7–8','The sheep do not listen; they are exceedingly deaf and their eyes exceedingly blinded. The ravens fly upon the lambs, take one of them, and dash the sheep in pieces and devour them.','charles_apot'),
 n(T,'90:9–10','Horns grow on the lambs and the ravens cast them down. A great horn sprouts on one of those sheep, and their eyes are opened. It looks on them, cries to the sheep, and the rams see it and all run to it.','charles_apot; bm ed. 2'),
 n(T,'90:11–12','The birds keep tearing the sheep; the sheep are silent, the rams lament and cry. The ravens fight with it to bring down its horn and cannot.','charles_apot'),
 n(T,'90:5–17','The flock is still under shepherds throughout (90:5, 13, 17).','check'),
 n(M,'90:9–16','The verses about the horned ram are widely held to be an addition from the time of Judas Maccabeus.','nickelsburg 397–398'),
 n(PA,'Yasht 19.94','Of the Saoshyant: "his look shall deliver to immortality the whole of the living creatures".','darmesteter'),
 n(PA,'1 Macc','Historical correlate: the pious, the Maccabean revolt, Judas.','aa_report'),
]
NOTES['19']=[
 n(T,'90:13','Shepherds, eagles, vultures and kites come and cry to the ravens to break the horn; they fight with it, and it fights with them and cries that its help might come.','charles1912 210; bm ed. 2'),
 n(T,'90:14','The man who wrote down the names of the shepherds goes up before the Lord, comes and helps it.','charles1912 210'),
 n(T,'90:15','The Lord comes to them in wrath; all who see him flee and fall into the shadow before his face.','charles1912 212; bm ed. 2'),
 n(M,'90:15','Beta maṣāḥǝft ed. 2 reads "the shadow"; Dillmann and several manuscripts read "his shadow" (ṣəlālotu).','bm ed. 2; dillmann; nickelsburg apparatus 90:15b; charles1912 212'),
 n(T,'90:16','All the eagles, vultures, ravens and kites gather, and with them all the sheep of the field, and help one another to break the horn.','charles_apot'),
 n(M,'90:16','Nickelsburg emends "wild sheep" to "wild beasts".','nickelsburg apparatus 90:16b'),
 n(T,'90:17','The man who wrote the book at the Lord\'s command opens the book of the destruction wrought by the last twelve shepherds and shows before the Lord that they destroyed more than those before them.','charles_apot'),
 n(T,'90:18','The Lord comes to them, takes the staff of his wrath and strikes the earth; the earth splits, and all the beasts and all the birds of heaven fall from among the sheep and are swallowed up and covered.','charles_apot'),
 n(T,'90:19','A great sword is given to the sheep; the sheep go out against all the beasts to kill them, and all the beasts and birds flee before them.','charles_apot'),
 n(M,'90:13–19','Charles treats 90:13–15 and 16–18 as doublets, moves 90:19 after 90:13, and brackets or doubts "the shepherds and", "they cried to the ravens", "came and helped it …" and "into His shadow". All of them stand in the manuscripts. The text above keeps the manuscript order; 90:13–15 are taken from Charles 1912 (scan damaged; wording reconstructed where the scan is broken).','charles1912 209–212'),
 n(T,'90:18; 90:30; 90:33','All the beasts and all the birds are swallowed by the earth in 90:18; in 90:30 and 90:33 all the beasts and birds are there again. This is a tension in the text and is not to be smoothed.','check'),
 n(T,'90:17–18','The scribe shows the book before the Lord, and in the next verse the Lord comes.','check'),
]
NOTES['20']=[
 n(T,'90:20','A throne is set up in the pleasant land; the Lord sits on it; the other takes the sealed books and opens them before the Lord.','charles_apot'),
 n(T,'90:21–23','The Lord calls the seven first white ones and has the stars brought, beginning with the first. He tells the writer, one of the seven, to take the seventy shepherds who on their own authority killed more than he commanded; all are bound.','charles_apot'),
 n(T,'90:24–25','The stars are judged first and thrown into an abyss full of fire and flaming, full of pillars of fire; then the seventy shepherds.','charles_apot'),
 n(T,'90:26–27','A like abyss opens in the middle of the earth, full of fire; the blinded sheep are brought, judged and thrown into it, and burn; this abyss is to the right of that house. Enoch sees the sheep burning and their bones burning.','charles_apot'),
 n(T,'90:20–27','No beast is brought before the throne. All beasts and birds had already been swallowed in 90:18.','check'),
 n(T,'90:20','The books are opened. What was recorded concerns the shepherds (89:62, 70; 90:17).','check'),
 n(E,'90:26; 90:28','yamān ("right", also "south") occurs only here ("to the right of that house") and in 90:28 ("at the right of the land"). "Left" never occurs.','bm ed. 2; check'),
 n(R,'90:26; 90:28','Right and left come from facing: whoever faces the light has the ruling love before him, and at the right the south, the understanding in full light. In the hells, too, the south is to their right.','owner; HH 141–151','owner'),
 n(PA,'90:26','"If ye were blind, ye should have no sin: but now ye say, We see; therefore your sin remaineth."','KJV John 9:41','proposed'),
]
NOTES['21']=[
 n(T,'90:28','He rolls up (or immerses) the old house; they carry out all the pillars, and all its beams and ornaments are rolled up with it; they carry it out and lay it in a place at the right (south) of the land.','dugan 161; bm ed. 2'),
 n(M,'90:28','The manuscripts have the singular "he" for the first verb: ṭawamo "he rolled up" (Rylands MS 23) or, in the majority, ṭamʿo "he immersed". Charles\'s "they folded up" follows a conjecture. The carrying out and laying are plural.','dugan 161 n. 322; check'),
 n(T,'90:29','The Lord brings a new house, larger and higher than the first, and sets it in the place of the first; its pillars and ornaments are new and larger than those of the old one which he had removed; and all the sheep are within it.','charles_apot'),
 n(M,'90:29','Most manuscripts have "all the sheep were within it"; some have "the Lord of the sheep was within it".','charles1912 note on 90:29; dugan 350; nickelsburg 403'),
 n(T,'90:29','No tower is mentioned for the new house.','tiller 46–47; check'),
 n(T,'90:30–32','All the sheep that are left, all the beasts and all the birds fall down and do homage to the sheep and obey them. The three in white and the ram take Enoch and set him down in the middle of the sheep. The sheep are all white, their wool abundant and clean.','charles_apot'),
 n(T,'90:33','All that had been destroyed and scattered, all the beasts and all the birds, gather in that house, and the Lord rejoices greatly because they are all good and have returned to his house.','charles_apot; dugan 351'),
 n(M,'90:33','All manuscripts have the beasts in the house; Nickelsburg emends.','nickelsburg 403'),
 n(T,'90:34','The sword is laid down, brought back into the house and sealed before the Lord.','charles_apot'),
 n(T,'90:35–36','The eyes of all are opened; they see the good; there is none that does not see. The house is large, broad and very full.','charles_apot'),
 n(T,'90:33; 90:37','The beasts are called good in the house (90:33) before the white bull is born (90:37).','check'),
 n(R,'90:28–29','The old house is a former state of the same life, in which truth ruled and the flock acted from obedience. It is not destroyed but removed from the middle; the new house stands on its site.','AC 8505; AC 3089; AC 9333','owner_accepted'),
 n(PA,'90:28','The first affection for truth is not pure; it "necessarily precedes", and what is later removed had "been of service as means". What a person has lived "cannot be exterminated, but only removed".','AC 3089; AC 9333'),
 n(PA,'90:28','Whoever is on the roof should "not go down to take anything out of his house" (Matt 24:17): no return from the second state to the first.','AC 8505'),
 n(R,'90:28','Earlier additions shown wrong: "laid whole", "none of its pillars is missing", "a place of rest", and "the beasts are treated the same way" (the beasts are gathered into the house, not set aside).','check','withdrawn'),
 n(PA,'Rev 21:22','The new city without a temple.','dugan'),
]
NOTES['22']=[
 n(T,'90:37','A white bull is born, with large horns; all the beasts of the field and all the birds of heaven fear it and petition it continually. The text names no parent and no place of birth.','charles_apot; check'),
 n(T,'90:38','All their kinds are changed, and they all become white bulls. The first in their midst (ba-māʾkalomu) becomes a word, and that word becomes a great beast and has great black horns on its head; and the Lord of the sheep rejoices over it and over all the bulls.','bm ed. 2; dugan 183'),
 n(M,'90:38','All manuscripts read "word" (nagar). Charles\'s "lamb" and other editors\' "wild ox" or "leader" are conjectures. Dugan keeps "word" and compares John 1:14: "the Word became Flesh", here "the Word became Animal".','dugan 183–184'),
 n(E,'90:38','The great beast is ʾarwe ʿabiy. ʾArwe is the vision\'s word for the wild beasts (e.g. 89:10, 55–58; 90:18, 33); it is not used of sheep, cattle or birds.','bm ed. 2; check'),
 n(T,'90:38','The colour of the great beast is not given. The text says that the first among them became a word (ነገረ), and that word became a great beast.','check'),
 n(R,'90:38','Noah, Moses and David were the word coming to men in different states. At the end it no longer comes as something external: it is celestial perception, the law written in the heart. It is the state of men before the fall, with the difference that then they were children and now they are adults in the same sense.','owner','owner'),
 n(PA,'Jer 31:32–34','The old covenant was made when the Lord "took them by the hand"; in the new one "I will put my law in their inward parts, and write it in their hearts … they shall teach no more every man his neighbour".','KJV'),
 n(PA,'90:38','The celestial angels have Divine truths written in their hearts, "and they perceive them, and as it were see them, in themselves". The most ancient people "had the Word written on their hearts". "The innocence of children is not genuine innocence, because as yet it is without wisdom."','HH 25; AC 2896; HH 341'),
 n(R,'90:38','The black horns are the power of the self, not the self. The Lord does not take away the self; he sets its power to good use, wielded by the good of the Lord through its affection for it (the bull).','owner','owner'),
 n(PA,'90:38','A horn is power. Black is man\'s own; the black lamb is "an own that is innocent": "to know, acknowledge, and believe, not with the mouth but with the heart, that nothing but evil is from one\'s self, and that all good is from the Lord".','AC 2832; AC 3993–3994'),
 n(R,'90:37–38','The one born first is the first and not the exception: after it, all become white bulls.','owner; bridge §8.4','owner'),
 n(PA,'Luke 6:40','"Everyone who has been fully trained will be like his teacher." Attested for Proto-Luke.','protoluke'),
]
NOTES['23']=[
 n(T,'90:39','Enoch sleeps in their midst (māʾkalomu), wakes, and has seen everything.','charles_apot; bm ed. 2'),
 n(T,'90:40–42','He blesses the Lord, then weeps greatly; everything will come and be fulfilled, and all the deeds of men in their order were shown to him. He remembers the first dream and is troubled.','charles_apot'),
 n(R,'whole vision','The writer understood the state through and through, traced it through the written history of Israel, saw what was missing in his own time, and described its conclusion. He is exact about the state and never about its expression in ultimates; the date does not matter for this; Revelation is the same. That the state then developed so is the curious fact, not magic. Where the spiritual flows into such seeing is a further claim, not made here.','owner; parables §8; unfinished §2.3; future §2.1','owner'),
]

# Notes: only what researchers wrote on the text.
NOTES={k:[] for k in [f'{i:02d}' for i in range(1,24)]}
NOTES['02']=[n(M,'85:4','Nickelsburg marks the clause "pursued it over the earth" as doubtful; Tiller proposed a passive.','nickelsburg 371')]
NOTES['03']=[n(M,'86:3','Milik restores "they turned into bulls" (והתהפכו תו]ריא) before "in the midst" (במצ[יע]).','milik 4QEn^f 1 5'),
 n(M,'86:3','Nickelsburg and Charles translate "they became bulls"; Nickelsburg marks the clause as uncertain.','nickelsburg; charles_apot'),
 n(PA,'1 En 6–11; Gen 6:1–4','Nickelsburg: the names of the three animals sound in Aramaic like those of the three classes of giants.','nickelsburg 373')]
NOTES['04']=[n(M,'87:2','Charles: "Four (a), β \'one\'"; "With them (m). a–m, β \'with him\'".','charles1912 188')]
NOTES['05']=[n(PA,'1 En 10:4–12','Asael bound; the giants destroy one another.','charles1912')]
NOTES['06']=[n(M,'89:1','Milik: "After \'and instructed him\' the whole passage in E, \'in a secret, without his being terrified; he was born a bull, and became man\' was not in Ene."','milik'),
 n(M,'89:1–2','Milik\'s translation: "for himself a ship, and dwelt inside it; [and the three oxen enter]ed with him into the ship, and the ship was covered and roofed [over them. And I] was looking and, behold, seven sluices pouring out [on the earth much water]."','milik'),
 n(M,'89:6','Milik\'s translation: "And the ship floated above the waters, and all the oxen [and wild asses and camels] and elephants sank in the waters".','milik')]
NOTES['07']=[n(M,'89:12','Milik\'s translation: "a black wild boar and a [white] ram of the flock". His note: "Not \'and a white sheep\', wabagéʿa ṣaʿadé, E, but \'and a white ram of the flock\'".','milik')]
NOTES['08']=[n(M,'89:14','Milik\'s translation: "And the ram led forth [all of the eleven sheep to live and to pasture with it] beside the wolves".','milik'),
 n(M,'89:13–27','Tiller on the beast of Egypt (Ethiopic አዝእብት): "It is usually translated \"wolf\" on the basis of its cognates in other Semitic languages, but in Ethiopic it means \"hyena.\" The Aramaic fragments show that the original word was" דביא ("bear"); he refers to these animals as bears. Milik translates the Aramaic word "wolves".','tiller 28 n. 20; milik'),
 n(M,'89:14; 89:27','The Aramaic keeps the beast\'s name twice, both times in 4QEn^e: ד°ביא° at 89:14 (4 ii 17; first and last letters damaged) and […]ביא at 89:27 (4 iii 14; first letter lost). Milik\'s glossary lists only these two occurrences. The Greek of these verses does not survive.','milik 241; milik 243; milik 372; milik Pls. XX–XXI'),
 n(M,'89:13–27','Milik\'s glossary files the word under דב ("bear"): "דב: דביא ’azĕ’ĕbĕt 89:14 Enᵉ 4 ii 17 (241/359), 89:27 Enᵉ 4 iii 14 (243/359)". His translation has "wolves" (pp. 241–243).','milik 372'),
 n(M,'89:13–27','Jastrow: דֵּיבָא "(= h. זְאֵב), wolf", plural דֵּיבִין; דּוֹב "bear", plural דּוּבִּין. He records the two words confused in the copies: Targum Isaiah 11:6 "wolf" (Regia דּוּבָא); Targum Isaiah 11:7 "bear" written דיבא; Targum Yerushalmi Gen 49:27 "wolf" (the second recension דּוֹב). Under דֵּב "wolf": Genesis Rabbah 99 reads the לדב of Dan 7:5 ("bear") as "deb (wolf)".','jastrow s.v. דֵּיבָא; jastrow s.v. דּוֹב; jastrow s.v. דֵּב')]
NOTES['10']=[n(M,'89:28','Milik\'s translation: "they [came] to a wilderness, a place where [there was no water nor] grass, and their eyes were opened [and they saw."','milik')]
NOTES['12']=[n(M,'89:43','Milik\'s translation: "[And that ram began to butt] with his horns [and to pursue with his horns and to strike hard the foxes, and thereafter the wild boars, and he destroyed] many wild boars".','milik'),
 n(M,'89:43','The damaged Greek word before "the dogs" is read as a gap (Flemming and Radermacher), as [ἐλυμήνα]το (Kirkpatrick, in Swete), and as ἤρξαντο (Milik).','flemming 114; swete; milik 225'),
 n(M,'89:44','Nickelsburg translates "forsook its path", following the Greek.','nickelsburg note 44a')]
NOTES['14']=[n(PA,'Jer 25:11–12; 29:10','Nickelsburg relates the seventy to the seventy years of Jeremiah.','nickelsburg 391')]
NOTES['16']=[n(M,'89:72','Dugan: whether the "twelve hours" close the preceding period or open the next is ambiguous. Nickelsburg divides the verse (72a/72b).','dugan 138; nickelsburg 392–93'),
 n(PA,'Mal 1:7, 12','Nickelsburg compares Malachi on the polluted bread and the table of the LORD.','nickelsburg 395')]
NOTES['17']=[n(M,'90:1','Every Ethiopic manuscript reads thirty-seven; editors, including Charles, print thirty-five.','dugan 138 n. 269; nickelsburg apparatus 90:1a'),
 n(M,'90:1; 90:5','Dugan: read as running totals (12 + 23 + 23), fifty-eight fits thirty-five; the verse can also be read as twenty-three shepherds completing fifty-eight "times".','dugan 138–139')]
NOTES['18']=[n(M,'90:9–16','Nickelsburg: the verses about the horned ram are widely held to be an addition from the time of Judas Maccabeus.','nickelsburg 397–398')]
NOTES['19']=[n(M,'90:15','Dillmann and several manuscripts read "his shadow" (ṣəlālotu).','dillmann; nickelsburg apparatus 90:15b; charles1912 212'),
 n(M,'90:16','Nickelsburg emends "wild sheep" to "wild beasts".','nickelsburg apparatus 90:16b'),
 n(M,'90:13–19','Charles treats 90:13–15 and 16–18 as doublets, moves 90:19 after 90:13, and brackets or doubts "the shepherds and", "they cried to the ravens", "came and helped it …" and "into His shadow".','charles1912 209–212')]
NOTES['21']=[n(M,'90:28','Dugan: the manuscripts have the singular "he" for the first verb, ṭawamo "he rolled up" (Rylands MS 23) or, in the majority, ṭamʿo "he immersed".','dugan 161 n. 322'),
 n(M,'90:29','Most manuscripts have "all the sheep were within it"; some have "the Lord of the sheep was within it".','charles1912 note on 90:29; dugan 350; nickelsburg 403'),
 n(T,'90:29','Tiller: the house without the tower becomes home to all the animals.','tiller'),
 n(M,'90:33','All manuscripts have the beasts in the house; Nickelsburg emends.','nickelsburg 403'),
 n(PA,'Rev 21:22','Dugan compares Revelation 21, the new city imagined without a temple.','dugan 350–351')]
NOTES['22']=[n(M,'90:38','All manuscripts read "word" (nagar). Charles\'s "lamb" and other editors\' "wild ox" or "leader" are conjectures. Dugan keeps "word" and compares John 1:14: "the Word became Flesh", here "the Word became Animal".','dugan 183–184')]

GLOBAL=[
 n(T,'85:3–90:20','About 85 percent of the vision (counted in Charles\'s translation) retells written history up to the throne; the last bull comes at about 98 percent; no bull appears between 89:12 and 90:37, almost three quarters of the text.','charles_apot; check'),
 n(R,'whole vision','There is one life; it can be received or claimed; to receive there must be a self; claiming adds nothing and turns what is given toward the self, so the opposite is the same thing turned and keeps the same image.','owner','owner'),
 n(R,'whole vision','A quality has no state of its own; it depends on what shines through it. Numbers are undivided qualities, read from their subject (see the skill).','owner; resolution','owner'),
 n(R,'whole vision','Jesus fulfils the state described at the end, as the first and not the exception; he is not God as the orthodox teach.','owner; bridge','owner'),
 n(O,'whole vision','Words that occur on one side only: devour, swallow, snatch, trample, tear (e.g. 86:5–6; 89:55–58, 66, 74; 90:2–4, 11). Not yet read.','check'),
]

def lit(dumper,data):
    if '\n' in data: return dumper.represent_scalar('tag:yaml.org,2002:str',data,style='|')
    return dumper.represent_scalar('tag:yaml.org,2002:str',data)
yaml.add_representer(str,lit)
TITLES={'01':'Enoch tells the dream','02':'The white bull, the heifer, the black and the red calf','03':'The stars come down','04':'The earth cries; the white ones; Enoch raised up','05':'The stars bound; the sword','06':'The bull taught a mystery; the vessel; the water','07':'The beasts and birds; the white bull, the wild ass, the boar and the sheep','08':'The sheep among the wolves; the cry; the Lord comes down','09':'The sea','10':'The wilderness; the rock; blindness','11':'The house; the leader sleeps; the land','12':'Eyes opened and blinded; the rams; the house and the tower','13':'The house forsaken; the Lord silent','14':'The seventy shepherds commissioned','15':'The tower burned, the house pulled down','16':'The return; the tower called high; the polluted bread','17':'Thirty-seven; the birds; the bones; twenty-three','18':'The lambs; the horns; the great horn','19':'The battle; the Lord comes; the sword','20':'The throne; the stars, the shepherds, the blinded sheep','21':'The old house; the new house; the gathering','22':'The white bull; the change; the word with black horns','23':'Enoch wakes and weeps'}
DEP={'04':['87:2 Charles "four went forth … with them": the manuscripts divide between "four" and "one", and between "with them" and "with him"; both editions given here read "one" (see the manuscript note).'],'02':['85:3 Charles "two bulls": the Ethiopic has calves (ṭaʿwā).','85:4 Charles "gored": the Ethiopic has "struck" (gʷadʾa); no horn is named.'],
 '03':['86:2 Charles "began to live with each other": Ethiopic "began to lament with one another".','86:3 Charles "they became bulls": Beta maṣāḥǝft ed. 2 has the accusative ወአልሕምተ ኮኑ, "they became oxen"; Dillmann has the unmarked ወአልህምት, which reads "calves and oxen; they were with them".'],
 '06':['89:1 Charles "without his being terrified": both Ethiopic editions "while it trembled".'],
 '07':['89:10 Charles "tigers", "squirrels": Nickelsburg "leopards", "conies".'],
 '12':['Charles\'s square brackets ("[another sheep]", "[little]") are his.','89:45 Charles "the lamb to another lamb" follows the Greek (ἄρνα); the Ethiopic has "sheep".','89:48–49 restored to the Ethiopic order (Charles moves part of 89:48 after 89:49).'],
 '17':['90:1 Charles "thirty-five": all Ethiopic manuscripts read thirty-seven.'],
 '19':['Manuscript order restored (Charles reorders 90:13–19).','90:13–15 from Charles 1912, pp. 210–212; the scan is damaged and the wording is reconstructed where it is broken; Charles\'s marks of doubt are left out (see notes).','Square brackets in 90:14 are Charles\'s.'],
 '21':['90:28 Charles "they folded up": the manuscripts have the singular "he" (rolled up / immersed).','90:29 "beer folded" in the scan corrected to "been folded".'],
 '22':['90:38 Charles "became a lamb, and that lamb became": all manuscripts "became a word, and that word became".']}
import re as _re
_ns={'ROOT':ROOT,'WORK':WORK}
exec(open(ROOT+'ethiopic/v.py').read(),_ns)
VV=_ns['vv']
exec(open(ROOT+'build/aram.py').read()); AR=A
DIL=json.load(open(ROOT+'build/dill.json'))
GREEK={
'89:42':'Ἐκ τοῦ τοῦ Ἐνὼχ βιβλίου χρῆσις. Καὶ οἱ κύνες ἤρξαντο κατεσθίειν τὰ πρόβατα καὶ οἱ ὕες καὶ οἱ ἀλώπεκες κατήσθιον αὐτά, μέχρι οὗ ἤγειρεν ὁ κύριος τῶν προβάτων κριὸν ἕνα ἐκ τῶν προβάτων.',
'89:43':'καὶ ὁ κριὸς οὗτος ἤρξατο κερατίζειν καὶ ἐπιδιώκειν ἐν τοῖς κέρασιν, καὶ ἐνετίνασσεν εἰς τοὺς ἀλώπεκας καὶ μετ᾽ αὐτοὺς εἰς τοὺς ὕας, καὶ ἀπώλεσεν ὕας πολλούς, καὶ μετ᾽ αὐτοὺς …το τοὺς κύνας.',
'89:44':'καὶ τὰ πρόβατα, ὧν οἱ ὀφθαλμοὶ ἠνοίγησαν, ἐθεάσαντο τὸν κριὸν τὸν ἐν τοῖς προβάτοις, ἕως οὗ ἀφῆκεν τὴν ὁδὸν αὐτοῦ καὶ ἤρξατο πορεύεσθαι ἀνοδίᾳ.',
'89:45':'καὶ ὁ κύριος τῶν προβάτων ἀπέστειλεν τὸν ἄρνα τοῦτον ἐπὶ ἄρνα ἕτερον τοῦ στῆσαι αὐτὸν εἰς κριὸν ἐν ἀρχῇ τῶν προβάτων ἀντὶ τοῦ κριοῦ τοῦ ἀφέντος τὴν ὁδὸν αὐτοῦ.',
'89:46':'καὶ ἐπορεύθη πρὸς αὐτὸν καὶ ἐλάλησεν αὐτῷ σιγῇ κατὰ μόνας καὶ ἤγειρεν αὐτὸν εἰς κριὸν καὶ εἰς ἄρχοντα καὶ εἰς ἡγούμενον τῶν προβάτων· καὶ οἱ κύνες ἐπὶ πᾶσι τούτοις ἔθλιβον τὰ πρόβατα.',
'89:47':'ἑξῆς δὲ τούτοις γέγραπται, ὅτι ὁ κριὸς ὁ πρῶτος τὸν κριὸν τὸν δεύτερον ἐπεδίωκεν, καὶ ἔφυγεν ἀπὸ προσώπου αὐτοῦ· εἶτ᾽ ἐθεώρουν, φησίν, τὸν κριὸν τὸν πρῶτον ἕως οὗ ἔπεσεν ἔμπροσθεν τῶν κυνῶν.',
'89:48':'καὶ ὁ κριὸς ὁ δεύτερος ἀναπηδήσας ἀφηγήσατο τῶν προβάτων,',
'89:49':'καὶ τὰ πρόβατα ηὐξήθησαν καὶ ἐπληθύνθησαν· καὶ πάντες οἱ κύνες καὶ αἱ ἀλώπεκες ἔφυγον ἀπ᾽ αὐτοῦ καὶ ἐφοβοῦντο αὐτόν.'}
GREEK_PAP={
'85:10':['P.Oxy. 2069 fr. 1 recto 1: κα̣ι̣ ε̣ . . […]ε̣ρ̣[…]ο ε','P.Oxy. 2069 fr. 1 recto 2: τερος τ[…]υ̣ ετερου̣[…]'],
'86:1':['P.Oxy. 2069 fr. 1 recto 3: ων αναβλεψας τ̣[…]εν','P.Oxy. 2069 fr. 1 recto 4: υπνω ειδον του̣[…]','P.Oxy. 2069 fr. 1 recto 5: και εθεωρουν[…]','P.Oxy. 2069 fr. 1 recto 6: εκ του ουρανου .[…]'],
'86:2':['P.Oxy. 2069 fr. 1 recto 7: ων των μ̣ε̣γαλω[…]','P.Oxy. 2069 fr. 1 recto 8: το μετα̣[…]','P.Oxy. 2069 fr. 1 recto 9: […]ε̣ . ι̣ν̣[…]','P.Oxy. 2069 fr. 2 recto 18: […]λ̣οι̣ασ̣ . . την[…]','P.Oxy. 2069 fr. 2 recto 19: […] την νομην[…]','P.Oxy. 2069 fr. 2 recto 20: […] και ηρξαν[…]','P.Oxy. 2069 fr. 2 recto 21: […]ε̣ρ[…]'],
'87:1':['P.Oxy. 2069 fr. 1 verso 10: […] . . . […] ετερος','P.Oxy. 2069 fr. 1 verso 11: […]ι̣ ηρξατο πας α'],
'87:2':['P.Oxy. 2069 fr. 1 verso 12: […]ν αναβλεψας','P.Oxy. 2069 fr. 1 verso 13: […] ε̣[…]ς̣ τον ουρανο̄','P.Oxy. 2069 fr. 1 verso 14: […]ρ̣αματι και ι','P.Oxy. 2069 fr. 1 verso 15: […]ν εκ του ουρανου','P.Oxy. 2069 fr. 1 verso 16: […]τ̣ω̣ . […]οις','P.Oxy. 2069 fr. 1 verso 17: […]ωδ̣ο̣ .[…]'],
'87:3':['P.Oxy. 2069 fr. 2 verso 22: […]ν̣ . ε̣ . ε̣ . ς̣ ε̣χο̣[…]','P.Oxy. 2069 fr. 2 verso 23: […] της χειρος μ[…]','P.Oxy. 2069 fr. 2 verso 24: […] ϋϊων της[…]','P.Oxy. 2069 fr. 2 verso 25: […] . α̣τ̣[…]'],
}
GREEK_WIT={
'02':['P.Oxy. XVII 2069 fr. 1 recto 1-2 (Hunt 1927, pp. 6-8), late fourth century: 85:10. Milik identified fr. 1 recto + fr. 2 recto with 85:10-86:2 (Milik 1976, p. 75).'],
'03':['P.Oxy. XVII 2069 fr. 1 recto 3-9 and fr. 2 recto 18-21 (Hunt 1927, pp. 6-8): 86:1-2 (Milik 1976, p. 75).'],
'04':['P.Oxy. XVII 2069 fr. 1 verso 10-17 and fr. 2 verso 22-25 (Hunt 1927, pp. 6-8): 87:1-3, identified by Milik (Milik 1976, p. 75).'],
}
def src(ref):
    c,r=ref.split(':'); a,b=r.split('–'); c=int(c)
    out={}
    for v in range(int(a),int(b)+1):
        k=f'{c}:{v}'
        e={'ethiopic':' '.join(VV[(c,v)].split()),'ethiopic_dillmann':DIL[k]}
        if k in GREEK: e['greek']=GREEK[k]
        if k in GREEK_PAP: e['greek_papyrus']=GREEK_PAP[k]
        ar=[f'{m}: {t}' for (vv_,m,t) in AR if vv_==k]
        if ar: e['aramaic']=ar
        out[k]=e
    return out
ARAM={
'03':['4QEn^f (4Q207) 1: 86:1–3. Milik 1976, sixth copy, Pl. XXI.'],
'05':['4QEn^e (4Q206) 4 i: 88:3–89:6. Milik 1976, fifth copy, Pls. XVIII–XXI.'],
'06':['4QEn^e (4Q206) 4 i–ii: 89:1–6 and 89:7–9 (column ii runs 89:7–16). Milik 1976, fifth copy.'],
'07':['4QEn^e (4Q206) 4 ii: 89:10–12 (column runs 89:7–16). Milik 1976, fifth copy.','4QEn^d (4Q205) 2 i: 89:11–12 (column runs 89:11–14). Milik 1976, fourth copy, Pls. XVI–XVII.'],
'08':['4QEn^e (4Q206) 4 ii: 89:13–16. Milik 1976, fifth copy.','4QEn^d (4Q205) 2 i: 89:13–14. Milik 1976, fourth copy.'],
'09':['4QEn^e (4Q206) 4 iii: 89:26–27 (column runs 89:26–30). Milik 1976, fifth copy.'],
'10':['4QEn^e (4Q206) 4 iii: 89:28–30. Milik 1976, fifth copy.','4QEn^d (4Q205) 2 ii: 89:29–31. Milik 1976, fourth copy.','4QEn^c (4Q204) 4: 89:31–35 (fragment runs 89:31–37). Milik 1976, third copy, Pl. XIV.'],
'11':['4QEn^c (4Q204) 4: 89:36–37. Milik 1976, third copy, Pl. XIV.'],
'12':['4QEn^d (4Q205) 2 iii: 89:43–44. Milik 1976, fourth copy.'],
}
exec(open(ROOT+'critical_notes/notes.py').read()); _PRN=N
parts=[]
for i in sorted(P):
    p=P[i]
    d={'id':i,'ref':p['ref'],'title':TITLES[i],'source_text':src(p['ref']),**({'greek_witnesses':GREEK_WIT[i]} if i in GREEK_WIT else {}),**({'aramaic_witnesses':ARAM[i]} if i in ARAM else {}),'translation':textwrap.fill(p['text'],100)+'\n'}
    d['notes']=[{k:v for k,v in x.items() if k!='status'} for x in NOTES[i] if x['kind']!='reading']+[{'kind':'manuscript','ref':(x.split(' ',1)[0] if x[:2].isdigit() else p['ref']),'note':(x.split(' ',1)[1] if x[:2].isdigit() else x),'source':'bm ed. 2; dillmann; charles_apot'} for x in DEP.get(i,[])]
    _O={('07','89:10'):'charles_apot; nickelsburg',('19','90:13–15'):'charles1912 210–212',('21','90:29'):'charles_apot',('04','87:2'):'charles_apot; charles1912 188; bm ed. 2; dillmann',('21','90:28'):'charles_apot; dugan 161 n. 322',('17','90:1'):'charles_apot; dugan 138 n. 269',('22','90:38'):'charles_apot; dugan 183–184',('12','89:41–50'):'charles_apot',('19','90:13–19'):'charles_apot; bm ed. 2'}
    for x in d['notes']:
        if x.get('source')=='bm ed. 2; dillmann; charles_apot':
            if (i,x['ref']) in _O: x['source']=_O[(i,x['ref'])]
            x['note']=x['note'][0].upper()+x['note'][1:]
    d['images']=IMG[i]
    d['reading']=open(ROOT+f'final_reading/part_{i}.md',encoding='utf-8').read().strip('\n')
    d['pre_reading']={'text':open(ROOT+f'pre_reading/out_{i}.md',encoding='utf-8').read().strip('\n'),'notes':[{'ref':r,'note':n} for r,n in _PRN[i]]}
    parts.append(d)
doc={'meta':{'work':'The Animal Apocalypse (1 Enoch 85–90)','method':'See the correspondence skill (.claude/skills/correspondence/SKILL.md) and the correspondential reading workflow (.claude/skills/correspondential-reading-workflow/SKILL.md). The build scripts are in scripts/reading_files/animal_apocalypse.','source_text':'The Ethiopic (Gəʿəz) text of Beta maṣāḥǝft ed. 2, verse by verse, compared with Dillmann 1851 where noted. The Ethiopic is the only complete witness; it was translated from Greek, which was translated from Aramaic. Per verse: "ethiopic" is Beta maṣāḥǝft ed. 2; "ethiopic_dillmann" is Dillmann 1851 (edition 1 in Beta maṣāḥǝft), divided into verses here by aligning it word by word with ed. 2, with the word divider ፡ written as a space; "greek" is the excerpt of 89:42–49 in Codex Vaticanus graecus 1809, as printed by Flemming and Radermacher 1901 and checked against Swete. "greek_papyrus" gives the lines of P.Oxy. XVII 2069 frs. 1–2 (late fourth century), as printed by Hunt 1927 and read from the page image, only the letters on the papyrus: […] a break (Hunt\'s restoration left out), a dot under a letter a doubtful letter, a dot on the line an illegible letter, ο̄ an o with the stroke that stands for a final n. Milik identified fr. 1 recto + fr. 2 recto with 85:10–86:2 and fr. 1 verso + fr. 2 verso with 87:1–3 (Milik 1976, p. 75); within those ranges the compiler placed each line in its verse by comparing its words with the Ethiopic, and lines too damaged to compare stand under the verse of the line before them. "aramaic" gives the Qumran fragments (4QEn^c 4, 4QEn^d 2 i–iii, 4QEn^e 4 i–iii, 4QEn^f 1) by manuscript, fragment, column and line: only the letters preserved on the fragments, read from Milik\'s transcriptions (Milik 1976); […] marks a gap, where Milik\'s restorations are left out; ° after a letter marks a letter Milik prints as damaged or uncertain; vacat is a blank space in the manuscript. The fragments covering each part are also listed under greek_witnesses and aramaic_witnesses. The analysis rests on the source text.','translation':'charles_apot, as an aid only; restored to the manuscript order where Charles rearranges, with his departures from the manuscripts given in the notes of each part. Verse numbers follow the Ethiopic as divided in Beta maṣāḥǝft ed. 2.','images':'Per part, images lists every image and element of the part as the source text names it: term is the Ethiopic word or phrase as it stands, verses where it stands in the part, gloss its lexical meaning (marked where uncertain), and aramaic or greek the form preserved in a fragment, where there is one. swedenborg gives his closest statements on the image itself; rules gives his statements of a rule that applies to it directly (the opposite sense, numbers as qualities, animals and birds, colours, right and south, the Lord appearing according to the receiver, anger in man, selfhood, removal of evils, names, times, the Word written on hearts, desolation, power, order). Both are quoted word for word with work and section, from the works listed under swedenborg_search; a quotation may begin or end inside his sentence, and page numbers left inside a sentence by the PDF text are removed. passage names the passage of the Word the statement belongs to, where it belongs to his exposition of a passage the vision retells (or one he cites there); the vision itself names no one. These lists only report what he writes; they do not interpret the vision, and which rules are listed for an image was decided by the kind of image (an animal, a colour, a number, and so on). Where nothing is given, nothing was found by keyword search, which does not mean he says nothing about it.','notes':'Notes give what researchers have written on the text (editors, translators, commentators), each with its source, and the compiler\'s comparisons of the texts of the witnesses with each other (kind manuscript). They contain no reading and no interpretation.','reading':'Per part, the final reading, written by the compiler from everything in this file (source text, witnesses, notes, image lists, the pre-reading and its notes) and from a full critical reading of the whole vision by one agent that had only this file and the skill then in use (.claude/skills/correspondential-reading/SKILL.md, since replaced by the correspondence skill and the correspondential reading workflow); with the correspondence skill and the library as witnesses. Each verse group gives the text (from the Ethiopic, with the witnesses where they differ) and then the reading; what stays open is listed at the end. Where an older witness (the Aramaic, the Greek) is preserved and differs, the reading rests on it; only the letters preserved count, and a scholar\'s restoration or inference about a gap is reported as his. Each image is read through Swedenborg\'s statements on it where the place of the image in the vision supports them. Swedenborg is quoted word for word, checked against his text.','pre_reading':'Per part, text is a reading written by a separate agent that was given only the skill then in use (.claude/skills/correspondential-reading/SKILL.md, since replaced by the correspondence skill and the correspondential reading workflow), that part of this file, and the source text and translation of the whole vision, and was told not to use any other source; it is given unedited. notes are the compiler\'s critical notes on that reading.','last_updated':'2026-12-31'},
 'sources':[{'id':a,'citation':b} for a,b in SOURCES],'whole_text_notes':[],'parts':parts}
s=yaml.dump(doc,allow_unicode=True,sort_keys=False,width=100,default_flow_style=False)
hdr='# The Animal Apocalypse read in correspondence: the natural parts, their text, and the notes on each.\n# Notes and image lists record facts and sources only; a reading is written only in the reading field of each part.\n'
open(WORK+'reading.yaml','w').write(hdr+s)
d2=yaml.safe_load(open(WORK+'reading.yaml'))
print(len(d2['parts']),sum(len(p['notes']) for p in d2['parts']),len(s.split()))
ids={x['id'] for x in d2['sources']}
import re
bad=set()
for p in d2['parts']+[{'notes':d2['whole_text_notes']}]:
    for x in p['notes']:
        for tok in re.split(r'[;,]\s*',x.get('source','')):
            k=tok.split(' ')[0]
            if k and k not in ids: bad.add(k)
print('unknown source ids',bad)
