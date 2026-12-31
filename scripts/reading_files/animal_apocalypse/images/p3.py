from core import sw
import p1,p2
def S1(w,l,a,e,pas=None): return sw(w,l,a,end=e,on=pas)
FATHER=S1('AC','3794','from the signification of “father” as being good','as being good')
EAR=S1('AC','2942','from the signification of the “ear” as being obedience','as being obedience')
GROWING=S1('AC','6749','from the signification of “growing” as being increase','as being increase')
STARFALL=S1('AC','4060','And the stars shall fall from heaven; signifies that the knowledges of good and truth will perish.','will perish.','Matt 24:29')
SEEN=S1('AC','9297','from the signification of “to be seen” as being appearance and presence','appearance and presence')
BITE=S1('AC','6400','from the signification of “biting,” as being to adhere, and thereby do harm to','do harm to','Gen 49:17')
GENER=S1('AC','6239','from the signification of “generation,” as being the things that belong to faith and charity','faith and charity')
SMITE=S1('AC','4251','from the signification of “smiting” as being to destroy','to destroy')
MYST=S1('AE','88','from the signification of “mystery,” as being what lies concealed in the vision that John had','the vision that John had')
CALL=S1('AC','6790','from the signification of “calling” as being to be conjoined','to be conjoined')
SPEAK=S1('AC','2951','from the signification of “speaking” as being to think','influx is thereby effected')
STRENGTH=S1('AC','6343','from the signification of “strength,” as being the power that is in good','the power that is in good')
OPPRESS=S1('AC','9268','from the signification of “oppressing” as being to infest with evils of life','evils of life')
STAND=S1('AC','8598','from the signification of “standing,” as being to be conjoined and to flow in','to be conjoined and to flow in')
RETURN=S1('AC','6518','from the signification of “returning,” as being presence','as being presence')
PASSOVER=S1('AC','8321','from the signification of “passing over,” as being to be saved without danger of infestation','without danger of infestation','Exod 15:16')
ESCAPE=S1('AC','5899','from the signification of “escape,” as being deliverance from damnation','deliverance from damnation')
WITNESS=S1('AC','4201','from the signification of “witness,” as being confirmation','as being confirmation')
REJOICE=S1('AE','751','from the signification of “rejoicing,” as being joy on account of salvation','on account of salvation')
SILENTG=S1('AC','8176','from the signification of “to be silent,” as being to acquiesce','as being to acquiesce')
FOOD=S1('AC','5293','In the internal sense “food” properly signifies the things that nourish the soul of man','nourish the soul of man')
COMPANION=S1('AC','6765','from the signification of “companion” as being one who is in the truth of faith','in the truth of faith')
COMMAND=S1('AC','5732','from the signification of “commanding,” as being influx','as being influx')
REBUKE=S1('AC','4700','from the signification of “rebuking” as being to be indignant','to be indignant')
GRIEF=S1('AC','5887','from the signification of “grief,” as being anxiety, and indeed of the heart or will','of the heart or will')
BUILD=S1('AC','153','to “build” is to raise up that which has fallen','that which has fallen')
HOUSES=S1('AC','7397','from the signification of “houses” as being the things of the natural mind','the natural mind')
SINEW=S1('AE','666','“being clothed with sinews, flesh, and skin” signifies regeneration','signifies regeneration','Rev 11:11, citing Ezek 37')
DRYBONES=S1('AE','659c','“bones” signify truths in the ultimate of order, upon which spiritual truths are based, and “dry bones” signify falsities from evil','falsities from evil','citing Ezek 37')
BIND=S1('AC','5483','from the signification of “binding” as being separation','as being separation')
PLANK=S1('AC','9645','from the signification of a “plank” as being the good which supports','the good which supports')
GATHER=S1('AC','5293','from the signification of “gathering” as being to bring together and preserve','to bring together and preserve')
CHANGE=S1('AC','5248','from the signification of “changing” as being to remove and reject','to remove and reject')
FULFIL=S1('AE','401c','“fulfilled” signifies ended','signifies ended')
WORKS=S1('AC','6048','That “works” are goods is because they are from the will','true or false.')
TROUBLED=S1('AE','406b','“to be astonished,” “affrighted,” and “troubled,” signify to be entirely changed as to state','changed as to state')
ADD={
('01','አብ (አቡከ)'):[FATHER],('01','እዝነከ'):[EAR],('02','ልህቀ'):[GROWING],
('03','ወድቀ እምሰማይ; ወረዱ ወተገድፉ እምሰማይ'):[STARFALL],('03','ይትረአይ ማእከለ'):[SEEN],('03','ይኔዝሩ'):[BITE],
('04','ትውልደ ምድር'):[GENER],('04','ይወግኦ; ይውኅጦ'):[SMITE],('05','ይወግኦ አሐዱ ለካልኡ'):[SMITE],('05','አሰሮ እደዊሁ ወበእገሪሁ'):[BIND],
('06','ምሥጢረ'):[MYST],('07','ይትናሰኩ'):[BITE],
('08','ጸውዖ; ተናግሮ'):[CALL,SPEAK],('08','ጸንዑ … በኵሉ ኀይሎሙ'):[STRENGTH],('08','ይዝብጦሙ'):[SMITE],
('10','ቆመ ቅድሜሆሙ ወራእዩ ዐቢይ ወግሩም ወኀያል'):[STAND],('10','አግብኦሙ'):[RETURN],
('11','ሐነጸ ቤተ ለእግዚአ አባግዕ'):[BUILD],('11','አቀሞሙ በውእቱ ቤት'):[STAND],('11','ኀለፍዎ ለዝኩ ውሒዘ ማይ'):[PASSOVER],
('12','ተናገሮ ለባሕቲቱ'):[SPEAK],('12','ያጽሕብዎሙ'):[OPPRESS],('12','እግዚአ አባግዕ ቆመ ዲበ ውእቱ ማኅፈድ'):[STAND],('12','ካልእ በግዕ ወመርሖሙ ወአግብኦሙ'):[RETURN],
('13','ጸውዐ … ወለአኮሙ; ፈነወ'):[CALL],('13','ድኅነ … ወቀነጸ'):[ESCAPE],('13','ያስምዑ ወየዐውይዉ ዲቤሆሙ'):[WITNESS],('13','አርመመ እንዘ ይሬኢ ወተፈሥሐ'):[SILENTG,REJOICE],('13','ለመብልዕ'):[FOOD],
('14','ፀማዶሙ'):[COMPANION],('14','ትእዛዝ; ኵሎ ዘእኤዝዘክሙ … ግበሩ'):[COMMAND],('14','ኢያእምሩ ወኢታርእዮሙ ወኢትዝልፎሙ'):[REBUKE],
('15','ሐዘንኩ ብዙኀ ጥቀ'):[GRIEF],
('16','የሐንጹ ኵሎ ዘወድቀ'):[BUILD],('16','አብያተ እግዚአ አባግዕ'):[HOUSES],('16','ያሰምዕ በቅድሜሁ ዲበ ኵሉ ኖላውያን'):[WITNESS],('16','ሠለስቱ እምእልኩ አባግዕ ገብኡ'):[RETURN],
('17','ሥርወ'):[SINEW],('17','አዕፅምቲሆሙ … ወድቁ ዲበ ምድር'):[DRYBONES],
('20','እሱራን; ቆሙ ቅድሜሁ'):[BIND],('20','መንበር … ተሐንጸ በምድር ሐዋዝ'):[BUILD],
('21','ተክሉ'):[PLANK],('21','እለ ተሀጕሉ ወተዘርዘሩ … ተጋብኡ በውእቱ ቤት'):[GATHER],('21','ተፈሥሐ ዐቢየ ፍሥሓ'):[REJOICE],('21','ኮኑ ኵሎሙ ኄራነ ወገብኡ ውስተ ቤቱ'):[RETURN],
('22','ተወለጠ ኵሉ አዝማዲሆሙ'):[CHANGE],('22','ተፈሥሐ ዲቤሆሙ'):[REJOICE],
('23','ኵሉ ይወፅእ ወይትፈጸም'):[FULFIL],('23','ምግባረ ሰብእ'):[WORKS],('23','ተሀወኩ'):[TROUBLED],
}
IMG={**p1.IMG,**p2.IMG}
EMPTY='No statement found by keyword search in Arcana Coelestia, Apocalypse Explained and Heaven and Hell.'
used=set()
for pid,lst in IMG.items():
    for im in lst:
        k=(pid,im['term'])
        if k in ADD:
            used.add(k)
            for x in ADD[k]:
                if x: im['swedenborg'].append(dict(x))
            if im['swedenborg'] and im.get('note','').startswith('No statement found'): del im['note']
        if not im['swedenborg'] and im.get('note','').startswith('No statement found'): im['note']=EMPTY
UNUSED=set(ADD)-used
