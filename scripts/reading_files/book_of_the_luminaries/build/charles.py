"""Cut Charles's translation (the CCEL e-text of APOT 1913, chapters 72-82) into the 20 parts.

The e-text carries the margin verse numbers of the printed page inside the running text.
They are removed in order, chapter by chapter: a standalone number is removed when it is the
next verse number expected (numbers may be skipped where the scan lost them). Content numbers
(364, 1,092, "in 5 years", ...) are kept. Scan errors that the rule cannot catch are fixed
explicitly in FIXES and printed. Writes build/parts.json.
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import ROOT
import re, json

MAXV = {72: 37, 73: 8, 74: 17, 75: 9, 76: 14, 77: 8, 78: 17, 79: 6, 80: 8, 81: 10, 82: 20}
# Margin numbers that the scan damaged (a dropped "1", or "5" read as "s"), removed by hand.
FIXES = {
    74: [('there is 5 to be added', 'there is to be added'),          # margin 15
         ('for the moon the days 6 in 8 years', 'for the moon the days in 8 years'),  # margin 16
         ('amount to 21,832 days', 'amount to 2,832 days')],  # the "1" of margin 16; Charles 1912, p. 161: "2832 days"
    78: [('it is s transferred', 'it is transferred'),                # margin 5
         ('void of 5 light', 'void of light'),                        # margin 15
         ('in the first 6 portal', 'in the first portal')],           # margin 16
}
SCAN = [('six portals in the cast]', 'six portals in the east]'), ('twenty- nine', 'twenty-nine'), ('one- and-thirty', 'one-and-thirty'), ("(lit. ' that ')", "(lit. 'that')")]

raw = open(ROOT + 'sources/charles_apot_ch72-82.txt', encoding='utf-8').read()
raw = re.sub(r'\s+', ' ', raw)
raw = raw[raw.index('[ Chapter 72 ]'):raw.index('Scanned and Edited')]
pieces = re.split(r'\[ ?Chapter (\d+) ?\]', raw)
chapters = {}
removed = []
for ch, body in zip(pieces[1::2], pieces[2::2]):
    ch = int(ch)
    for a, b in FIXES.get(ch, []):
        assert body.count(a) == 1, (ch, a)
        body = body.replace(a, b)
        removed.append((ch, 'fix', a))
    expected = 1
    out = []
    pos = 0
    for m in re.finditer(r'(?<![\w,\-.])(\d{1,2})(?![\w\-]|,\d)', body):
        n = int(m.group(1))
        if expected <= n <= MAXV[ch]:
            # also swallow a following " , N" (e.g. "1 , 2")
            out.append(body[pos:m.start()])
            removed.append((ch, n, body[max(0, m.start() - 25):m.end() + 25]))
            pos = m.end()
            expected = n + 1
    out.append(body[pos:])
    body = ''.join(out)
    body = re.sub(r'\s*,\s*(?=And the names of the sun)', ' ', body)   # "1 , 2 And the names" -> leftover comma
    for a, b in SCAN:
        body = body.replace(a, b)
    body = re.sub(r'\s+', ' ', body)
    body = body.replace('from which the , sun', 'from which the sun')   # left by removing "9 , 10" (74:9-10)
    body = body.replace(' ,', ',').replace(' .', '.').replace(' :', ':').strip()
    chapters[ch] = body

text = ' '.join(chapters[c] for c in sorted(chapters))
B = [('01', '72:1', 'Uriel shows Enoch the book of the courses', 'The book of the courses of the luminaries'),
     ('02', '72:2–37', 'The sun through the six portals', 'And this is the first law of the luminaries'),
     ('03', '73:1–8', 'The moon', 'And after this law I saw another law'),
     ('04', '74:1–9', 'The course of the moon', 'And I saw another course, a law for her'),
     ('05', '74:10–17', 'The reckoning of the years', 'And if five years are added together'),
     ('06', '75:1–3', 'The four added days; Uriel over the lights', 'And the leaders of the heads of the thousands'),
     ('07', '75:4–9', 'Openings, windows and chariots', 'In like manner twelve doors Uriel showed me'),
     ('08', '76:1–14', 'The twelve gates of the winds', 'And at the ends of the earth I saw twelve portals'),
     ('09', '77:1–3', 'The four quarters', 'And the first quarter is called the east'),
     ('10', '77:4–8', 'Seven mountains, seven rivers, seven islands', 'I saw seven high mountains'),
     ('11', '78:1–9', 'The names of sun and moon; the moon filling and waning', 'And the names of the sun are the following'),
     ('12', '78:10–17', 'Another law: from where the moon receives light', 'And Uriel showed me another law'),
     ('13', '79:1–6', '"I have shown you everything"', 'And now, my son, I have shown thee everything'),
     ('14', '80:1–8', 'The days of the sinners', 'And in those days the angel Uriel answered'),
     ('15', '81:1–4', 'The heavenly tablets', 'And he said unto me'),
     ('16', '81:5–10', 'Brought back to his door; one year with his son', 'And those seven holy ones brought me'),
     ('17', '82:1–3', 'The books and the wisdom handed on', 'And now, my son Methuselah, all these things'),
     ('18', '82:4–8', 'The righteous and the reckoning of the days', 'Blessed are all the righteous'),
     ('19', '82:9–14', 'The orders of the stars and the names of the leaders', 'And these are the orders of the stars'),
     ('20', '82:15–20', 'Two of the four seasons', 'In the beginning of the year Melkejal rises first')]
idx = [text.index(b[3]) for b in B] + [len(text)]
assert idx == sorted(idx), idx
parts = [dict(id=i, ref=r, title=ti, text=text[idx[k]:idx[k + 1]].strip()) for k, (i, r, ti, s) in enumerate(B)]
json.dump(parts, open(ROOT + 'build/parts.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
if __name__ == '__main__':
    for r in removed:
        print('removed', r)
    print()
    print('digits left:', sorted(set(re.findall(r'(?<![\w,])\d[\d,]*', text)), key=lambda x: (len(x), x)))
    for p in parts:
        print(p['id'], p['ref'], len(p['text'].split()), '|', p['text'][:60], '…', p['text'][-60:])
