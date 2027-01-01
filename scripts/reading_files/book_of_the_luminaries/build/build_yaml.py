"""Build research/book-of-the-luminaries-in-correspondence/reading.yaml (into WORK) from the
committed data: build/parts.json (Charles by part), build/dill.json (Dillmann by verse),
build/aram.py, build/greek.py, and edition 2 read from the Beta masahaeft TEI file.
Stages 2 (source text), 3 (notes, from build/notes.py), 4 (images, from images/), 5–6 (pre-readings and critical notes) and 8 (final reading, from final_reading/)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT, WORK
_sys.path.insert(0, ROOT + 'ethiopic')
_sys.path.insert(0, ROOT + 'build')
from ext import VV
import aram, greek, notes
_sys.path.insert(0, ROOT + 'images')
import imglist
import json, textwrap, yaml, re

P = json.load(open(ROOT + 'build/parts.json', encoding='utf-8'))
DILL = json.load(open(ROOT + 'build/dill.json', encoding='utf-8'))

SOURCES = [
    ('bm', 'Henok ((Ethiopic Book of) Enoch), LIT1340EnochE. In Beta maṣāḥǝft: Manuscripts of Ethiopia and Eritrea, edited by Alessandro Bausi et al. Hiob-Ludolf-Zentrum für Äthiopistik, Universität Hamburg. https://betamasaheft.eu/works/LIT1340EnochE. "ed. 2" is its modern printed text, divided into verses. Licensed CC BY-SA 4.0 (http://creativecommons.org/licenses/by-sa/4.0/); the ethiopic and ethiopic_dillmann fields of this file are taken from it unchanged and are under that licence.'),
    ('dillmann', 'August Dillmann, ed. Liber Henoch aethiopice. Leipzig: Vogel, 1851. Read as edition 1 in Beta maṣāḥǝft; compared with the printed edition (Internet Archive bub_gb_DigVAAAAQAAJ) where the notes say so.'),
    ('milik', 'J. T. Milik, ed., with Matthew Black. The Books of Enoch: Aramaic Fragments of Qumrân Cave 4. Oxford: Clarendon Press, 1976. The Astronomical Book (4QEnastr^a-d = 4Q208-4Q211) on pp. 273-297; cited by siglum, fragment, column and line, and by page.'),
    ('hunt', 'Arthur S. Hunt, ed. The Oxyrhynchus Papyri, Part XVII. London: Egypt Exploration Society, 1927. No. 2069, "Apocalyptic Fragment", pp. 6-8. Public domain. https://archive.org/details/oxyrhynchuspapyrunse_81.'),
    ('neugebauer', 'O. Neugebauer. The "Astronomical" Chapters of the Ethiopic Book of Enoch (72 to 82): Translation and Commentary. With Additional Notes on the Aramaic Fragments by Matthew Black. Det Kongelige Danske Videnskabernes Selskab, Matematisk-fysiske Meddelelser 40:10. Copenhagen: Munksgaard, 1981. Cited by page and footnote.'),
    ('black', 'Matthew Black. "Additional Notes on the Aramaic Fragments." In Neugebauer 1981 (see neugebauer), pp. 34-40. Cited by page.'),
    ('charles1912', 'R. H. Charles, trans. The Book of Enoch, or 1 Enoch. Translated from the Editor\'s Ethiopic Text. 2nd ed. Oxford: Clarendon Press, 1912. Public domain. Cited by page for Charles\'s notes and apparatus.'),
    ('nickelsburg', 'George W. E. Nickelsburg. 1 Enoch 1: A Commentary on the Book of 1 Enoch, Chapters 1-36; 81-108. Hermeneia. Minneapolis: Fortress Press, 2001. Cited by page; the textual apparatus by verse.'),
    ('AC', 'Emanuel Swedenborg. Arcana Coelestia. Translated by John Clowes, revised and edited by John Faulkner Potts. 12 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009. Cited by section.'),
    ('AE', 'Emanuel Swedenborg. Apocalypse Explained. Translated by John C. Ager, revised by John Whitehead. 6 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009. Cited by section.'),
    ('AR', 'Emanuel Swedenborg. Apocalypse Revealed. Translated by John Whitehead. 2 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
    ('HH', 'Emanuel Swedenborg. Heaven and Hell. Translated by John C. Ager. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009. Cited by section.'),
    ('TCR', 'Emanuel Swedenborg. True Christian Religion. Translated by John C. Ager. 2 vols. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
    ('BE', 'Emanuel Swedenborg. A Brief Exposition of the Doctrine of the New Church Which Is Meant by "The New Jerusalem" in the Book of Revelation (1769). Standard Edition, edited by William Ross Woofenden. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
    ('Divine Wisdom', 'Emanuel Swedenborg. Divine Wisdom (posthumous). Printed with Apocalypse Explained, vol. 6, translated by John C. Ager, revised by John Whitehead. Standard Edition. West Chester, PA: Swedenborg Foundation, 2009 (PDF from swedenborg.com). Cited by section.'),
    ('strong', 'James Strong. "A Concise Dictionary of the Words in the Hebrew Bible." In The Exhaustive Concordance of the Bible. New York: Hunt & Eaton, 1890. Public domain. Cited by entry number (as given at blueletterbible.org).'),
    ('bdb', 'Francis Brown, S. R. Driver and Charles A. Briggs. A Hebrew and English Lexicon of the Old Testament. Oxford: Clarendon Press, 1906. Public domain. Cited s.v. (as given at blueletterbible.org).'),
    ('swedenborg_search', 'The corpus searched for the images, with the index built for the Animal Apocalypse (scripts/reading_files/animal_apocalypse/swedenborg): Arcana Coelestia, Apocalypse Explained, Heaven and Hell, Apocalypse Revealed, True Christian Religion, Divine Love and Wisdom, Divine Providence, Conjugial Love, New Jerusalem and Its Heavenly Doctrine, Brief Exposition, Interaction of Soul and Body, The White Horse with its Appendix, Earths in the Universe, Last Judgment, Continuation on the Last Judgment, the Four Doctrines (Lord, Sacred Scripture, Life, Faith) with Nine Questions, Coronis, Invitation to the New Church, Additions to True Christian Religion, Canons of the New Church, The Doctrine of Charity, De Verbo, Consummation of the Age, Last Judgment (posthumous), The Athanasian Creed, Divine Love, Divine Wisdom, Concerning the Lord and the Holy Spirit (all Standard Edition PDFs, translators as in the entries above and in the Animal Apocalypse file). The Spiritual Diary (Bush, Smithson and Buss, 5 vols., London: James Speirs, 1883-1902; Internet Archive OCR text) is in the index, but its matches were left out, because its OCR text is too corrupt to quote word for word. Not searched: A Summary Exposition of the Prophets and Psalms (1896), and The Word Explained (only volume 1 is available online).'),
    ('charles_apot', "R. H. Charles, ed. The Apocrypha and Pseudepigrapha of the Old Testament in English. Vol. 2, Pseudepigrapha. Oxford: Clarendon Press, 1913. The Book of Enoch, section III (chapters 72-82), in the electronic text scanned and edited by Joshua Williams, Northwest Nazarene College, 1995, https://www.ccel.org/c/charles/otpseudepig/enoch/ENOCH_3.HTM. Public domain. The translation of the parts."),
]

ARAM = {}
for ref, siglum, letters in aram.A:
    ARAM.setdefault(ref, []).append(f'{siglum}: {letters}')
GREEK = {}
for ref, label, lines in greek.G:
    head = label.split(' (')[0]
    GREEK[ref] = [f'{head.rsplit(" ", 1)[0]} {ln}' for ln in lines]


def verses(ref):
    ch_a, rest = ref.split(':')
    if '–' in rest:
        a, b = rest.split('–')
        if ':' in b:
            raise ValueError(ref)
        return [(int(ch_a), v) for v in range(int(a), int(b) + 1)]
    return [(int(ch_a), int(rest))]


def src(ref):
    out = {}
    for c, v in verses(ref):
        k = f'{c}:{v}'
        d = {'ethiopic': VV[(c, v)], 'ethiopic_dillmann': DILL[k]}
        if k in GREEK:
            d['greek'] = GREEK[k]
        if k in ARAM:
            d['aramaic'] = ARAM[k]
        out[k] = d
    return out


BRACKETS = notes.charles_brackets(ROOT + 'build/parts.json')


def refkey(ref):
    m = re.match(r'(\d+):(\d+)', ref)
    return (int(m.group(1)), int(m.group(2))) if m else (999, 0)


parts = []
for p in P:
    i = p['id']
    d = {'id': i, 'ref': p['ref'], 'title': p['title'], 'source_text': src(p['ref'])}
    if i in greek.WITNESSES:
        d['greek_witnesses'] = greek.WITNESSES[i]
    if i in aram.WITNESSES:
        d['aramaic_witnesses'] = aram.WITNESSES[i]
    if i == '20':
        d['aramaic_after_82_20'] = aram.AFTER_82_20
    d['translation'] = textwrap.fill(p['text'], 100) + '\n'
    d['images'] = []
    d['notes'] = sorted(notes.NOTES[i] + ([BRACKETS[i]] if i in BRACKETS else []), key=lambda x: refkey(x['ref']))
    parts.append(d)

META = {
    'work': 'The Book of the Luminaries (1 Enoch 72–82)',
    'method': 'See the correspondence skill (.claude/skills/correspondence/SKILL.md) and the correspondential reading workflow (.claude/skills/correspondential-reading-workflow/SKILL.md). The build scripts are in scripts/reading_files/book_of_the_luminaries.',
    'source_text': ('The Ethiopic (Gəʿəz) text of Beta maṣāḥǝft ed. 2, verse by verse, with Dillmann 1851 beside it. '
                    'The Ethiopic is the only complete witness; it was translated from Greek, which was translated from Aramaic. '
                    'In this book Milik judges that the translators from the Aramaic shortened the original and adapted it freely, reducing its calendar to tables (Milik 1976, pp. 19, 274-275). '
                    'Per verse: "ethiopic" is Beta maṣāḥǝft ed. 2; "ethiopic_dillmann" is Dillmann 1851 (edition 1 in Beta maṣāḥǝft), '
                    'divided into verses here by aligning it word by word with ed. 2, with the word divider ፡ written as a space; '
                    'where the two editions put a word on either side of a verse boundary, Dillmann is cut at his own full stop. '
                    '"greek" gives the lines of P.Oxy. XVII 2069 fr. 3, as printed by Hunt 1927 and read from the page image, '
                    'only the letters on the papyrus: […] a break (Hunt\'s restoration left out), a dot under a letter a doubtful letter, '
                    'a dot on the line an illegible letter, vacat the short blank space by which the scribe marks a pause. '
                    '"aramaic" gives the Qumran fragments of the Astronomical Book (4QEnastr^b = 4Q209, 4QEnastr^c = 4Q210) by '
                    'manuscript, fragment, column and line: only the letters preserved on the fragments, read from the page images '
                    'of Milik\'s transcriptions (Milik 1976) and checked against his translation; […] marks a gap, where Milik\'s '
                    'restorations are left out; ° after a letter marks a letter Milik prints as damaged or uncertain, ° standing alone '
                    'the trace of a letter that cannot be identified, … letters too damaged to read; vacat is a blank space in the '
                    'manuscript. Milik describes these fragments as corresponding to the Ethiopic "in an approximate fashion" '
                    '(Milik 1976, p. 284). The fragments covering each part, or the absence of any, are listed under aramaic_witnesses '
                    'and greek_witnesses. Part 20 also gives, under aramaic_after_82_20, the Aramaic that continues after 82:20 in 4QEnastr^d (4Q211) and has no counterpart in the Ethiopic; there ⸌ ⸍ encloses a letter the scribe wrote above the line. The analysis rests on the source text.'),
    'translation': 'charles_apot, as an aid only: the margin verse numbers of the printed page are removed from the electronic text, and scan errors are corrected (listed in scripts/reading_files/book_of_the_luminaries/build/charles.py). Verse numbers follow the Ethiopic as divided in Beta maṣāḥǝft ed. 2.',
    'notes': 'Notes give what researchers have written on the text (editors, translators, commentators), each with its source, and the compiler\'s comparisons of the texts of the witnesses with each other (kind manuscript). They contain no reading and no interpretation. In a source, "bm ed. 2" is the modern printed text and "bm ed. 1" Dillmann as transcribed in Beta maṣāḥǝft; "dillmann" with a number is the page of Dillmann\'s printed edition, checked on the scan; other numbers are pages.',
    'images': ('Per part, images lists every image and element of the part as the source text names it: term is the Ethiopic word or phrase as it stands (forms joined by "; ", without the proclitics), verses where it stands in the part, gloss its lexical meaning (marked where uncertain), and aramaic or greek the form preserved in a fragment, where there is one. '
               'swedenborg gives his closest statements on the image itself; rules gives his statements of a rule that applies to it directly (the opposite sense, numbers as qualities, times as states, names as things, east, right and south, the Lord appearing according to the receiver, anger in man, no one cast into hell, selfhood, one life and man a recipient, power, cattle and sheep). '
               'Both are quoted word for word with work and section, from the works listed under swedenborg_search; a quotation may begin or end inside his sentence, and page numbers left inside a sentence by the PDF text are removed. passage names the passage of the Word the statement belongs to, where it belongs to his exposition of a passage. '
               'These lists only report what he writes; they do not interpret the text, and which rules are listed for an image was decided by the kind of image (a number, a time, a name, a direction, and so on), so an image may carry a rule it does not need or lack one it does. '
               'A name is an image too, and is read from what the text says around it or from the meaning of the name in its source language; so for a name, name_in_text quotes what the text says about it (Ethiopic, with an English rendering), name_meaning gives the meaning of the name as researchers or lexicons give it, with the source, and swedenborg gives his statements on names in general and on the kind of thing named (angels, stars, leaders, the sun, the moon, a quarter). '
               'For a number he does not treat, the statements on its parts are given, and the note says so. Where nothing is given, nothing was found by keyword search, which does not mean he says nothing about it. The Aramaic that continues after 82:20 (part 20) has no Ethiopic and no image list.'),
    'pre_reading': 'Per part, text is a reading written by a separate agent (Sonnet) that was given only the correspondence skill (.claude/skills/correspondence/SKILL.md), that part of this file, and the source text and translation of the whole book with the notes on the text as a whole, and was told not to use any other source; it is given unedited. The instructions are in scripts/reading_files/book_of_the_luminaries/pre_reading/PROMPT.txt. notes are the compiler\'s critical notes on that reading.',
    'reading': 'Per part, the final reading, written by the compiler from everything in this file (source text, witnesses, notes, image lists, the pre-reading and its notes) and from a full critical reading of the whole book by one agent that had only this file and the correspondence skill (instructions in scripts/reading_files/book_of_the_luminaries/full_reading/PROMPT.txt). Each verse group gives the text (from the Ethiopic, with the older witnesses where they are preserved and differ) and then the reading; what stays open is listed at the end. Where an older witness is preserved and differs, the reading rests on it. Swedenborg is quoted word for word, checked against his text.',
    'last_updated': '2026-12-31',
}


def lit(dumper, data):
    if '\n' in data:
        return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|')
    return dumper.represent_scalar('tag:yaml.org,2002:str', data)


yaml.add_representer(str, lit)
IMG = imglist.images(parts)
for q in parts:
    q['images'] = IMG.get(q['id'], [])
    q['notes'] = q.pop('notes')  # keep notes before images
    q['images'] = q.pop('images')
_CN = {}
exec(open(ROOT + 'critical_notes/notes.py', encoding='utf-8').read(), _CN)
for q in parts:
    f = ROOT + f"pre_reading/out_{q['id']}.md"
    if _os.path.exists(f):
        q['pre_reading'] = {'text': open(f, encoding='utf-8').read().strip('\n'),
                            'notes': [{'ref': r, 'note': n} for r, n in _CN['N'].get(q['id'], [])]}
for q in parts:
    f = ROOT + f"final_reading/part_{q['id']}.md"
    if _os.path.exists(f):
        q['reading'] = open(f, encoding='utf-8').read().strip('\n')
if imglist.PROBLEMS:
    raise SystemExit('image problems: ' + '; '.join(imglist.PROBLEMS))
ids = {a for a, b in SOURCES}
for q in parts:
    for im in q['images']:
        for s in im['swedenborg'] + im.get('rules', []):
            assert s['ref'].rsplit(' ', 1)[0] in ids, s['ref']
        for m in im.get('name_meaning', []):
            assert m['source'].split(' ')[0] in ids, m['source']
for x in notes.WHOLE + [y for q in parts for y in q['notes']]:
    for s in x['source'].split(';'):
        sid = s.strip().split(' ')[0]
        assert sid in ids, (x['ref'], sid)
used = {s.strip().split(' ')[0] for x in notes.WHOLE + [y for q in parts for y in q['notes']] for s in x['source'].split(';')}
print('sources not used by notes:', sorted(ids - used))
doc = {'meta': META, 'sources': [{'id': a, 'citation': b} for a, b in SOURCES], 'whole_text_notes': notes.WHOLE, 'parts': parts}
s = yaml.dump(doc, allow_unicode=True, sort_keys=False, width=100, default_flow_style=False)
hdr = ('# The Book of the Luminaries read in correspondence: the natural parts, their text, and the notes on each.\n'
       '# Notes and image lists record facts and sources only; a reading is written only in the reading field of each part.\n')
_os.makedirs(WORK, exist_ok=True)
open(WORK + 'reading.yaml', 'w', encoding='utf-8').write(hdr + s)

# checks
d2 = yaml.safe_load(open(WORK + 'reading.yaml', encoding='utf-8'))
allv = [k for p in d2['parts'] for k in p['source_text']]
assert len(d2['parts']) == 20, len(d2['parts'])
assert len(allv) == len(set(allv)) == len(VV) == 154, (len(allv), len(set(allv)), len(VV))
assert all(p['source_text'][k]['ethiopic'] == VV[tuple(map(int, k.split(':')))] for p in d2['parts'] for k in p['source_text'])
na = sum(len(v.get('aramaic', [])) for p in d2['parts'] for v in p['source_text'].values())
ng = sum(len(v.get('greek', [])) for p in d2['parts'] for v in p['source_text'].values())
assert na == len(aram.A), (na, len(aram.A))
assert all(re.fullmatch(r'\d\d:\d+', k) for k in ARAM)
print('parts', len(d2['parts']), 'verses', len(allv), 'aramaic lines', na, 'greek lines', ng, 'words', len(s.split()))
