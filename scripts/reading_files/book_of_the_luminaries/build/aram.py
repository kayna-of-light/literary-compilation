"""The Aramaic of 1 Enoch 76-82 preserved in the Qumran fragments of the Astronomical Book.

Only the letters preserved on the fragments, read by eye from the page images of Milik 1976
(pp. 284-296), checked against his translation and notes. Milik's restorations are left out.
[…]  a gap (Milik's restoration left out).
°    after a letter: a letter Milik prints as damaged or uncertain (with a circle or a dot);
     standing alone: the trace of a letter that cannot be identified.
…    letters too damaged to read (Milik prints dots).
vacat  a blank space in the manuscript.
Milik's sigla: 4QEnastr^b = 4Q209, 4QEnastr^c = 4Q210, 4QEnastr^d = 4Q211. Where a line runs over two verses it is
given under each verse with the same line number.
Not given: Milik's supplement of a letter the scribe left out (4QEnastr^c 1 ii 17, ומתכ<נ>סין),
which is not on the fragment; the line is given as the scribe wrote it, and the notes say so.
"""
A = [
    # 4QEnastr^c 1 ii 1-10 (Milik 1976, pp. 284-287, Pl. XXVIII): En. 76:3-10
    ('76:3', '4QEnastr^c 1 ii 1', 'ותלתת די בתריהון על שמאל vacat […]'),
    ('76:4', '4QEnastr^c 1 ii 2', 'להין לרפיא ארעא ולאחיתה vacat ו°[…]'),
    ('76:4', '4QEnastr^c 1 ii 3', 'ומיא וכל מה די בהן די רבין וצמחין ורחש[…]'),
    ('76:5', '4QEnastr^c 1 ii 4', 'בתרעא קדמיא נפקא רוח קדים די ב°[…]'),
    ('76:6', '4QEnastr^c 1 ii 5', 'ובתרעא תנינא נפקא° רוח קדי°ם קד°[…]'),
    ('76:6', '4QEnastr^c 1 ii 6', 'קדים גר°בה די קריב לרוח גרי°[…]'),
    ('76:7', '4QEnastr^c 1 ii 7', 'נפק לקדמין בתרעא קדמיא […]'),
    ('76:8', '4QEnastr^c 1 ii 8', 'די קרין לה נגבה ט°ל […]'),
    ('76:10', '4QEnastr^c 1 ii 9', '[…]ב°תרה נפק רוחא ג°[…]'),
    ('76:10', '4QEnastr^c 1 ii 10', '[…]ד°ן° vacat […]'),
    # 4QEnastr^c 1 ii 13-20 (Milik 1976, pp. 287-288, Pl. XXVIII): En. 76:13-77:4
    ('76:13', '4QEnastr^c 1 ii 13', '[…]°[…]'),
    ('76:13', '4QEnastr^c 1 ii 14', 'וחרבן'),
    ('76:14', '4QEnastr^c 1 ii 14', 'ושלמו תרי עשר תרעי ארבע רוחי שמ°[…]'),
    ('77:1', '4QEnastr^c 1 ii 15', 'בדי הוא קדמיא וקרין לדרומא דרום בד[…]'),
    ('77:2', '4QEnastr^c 1 ii 16', 'שמיא מנאין ערבין ומנאן על°[…]כ°וכביא בדיל כ[…]'),
    ('77:3', '4QEnastr^c 1 ii 17', 'ומתכסין וסחרין וכל ערבי […] למדנח שמיא ו°[…]'),
    ('77:3', '4QEnastr^c 1 ii 18', 'די מנאין דרחין ירחין בהשת°ל°[…]ו°ם° לאתחזיא ע°[…]'),
    ('77:3', '4QEnastr^c 1 ii 19', '[…] vacat וחד מנה°ן […]'),
    ('77:4', '4QEnastr^c 1 ii 20', '[…]ע°ת ט°[…]'),
    # 4QEnastr^b 23 (Milik 1976, pp. 288-290, Pl. XXVII): En. 76:13-77:4
    ('76:13', '4QEnastr^b 23 1', '[…]ב°ד°ן° […]מ°ו°ת° ו[…] וחרבן'),
    ('76:14', '4QEnastr^b 23 1', 'ושלמו'),
    ('76:14', '4QEnastr^b 23 2', '[…] ש°מיא שלמהון ופרשהון אח°[…]'),
    ('77:1', '4QEnastr^b 23 3', '[…] קדמיה וקרין לדרומא דרום בדיל לתמן ד°א°ר רבא וב°[…]'),
    ('77:1', '4QEnastr^b 23 4', 'ד°אר […]ך° עלמא vacat'),
    ('77:2', '4QEnastr^b 23 4', 'ולרוחא רבא רוח מערבא בדי תמן'),
    ('77:2', '4QEnastr^b 23 5', 'א°ת°[…]כ°בי שמיא מאין ערבין ומאין עללין וכלהון כוכבין ובדכן קרין מער°בא'),
    ('77:3', '4QEnastr^b 23 6', '[…] בדי בה צפנין ומתכנסין וסחרין כל ערבי שמיא ואזלין למדנחי ש°מ°יא'),
    ('77:3', '4QEnastr^b 23 7', '[…]ד°נח בדי מן ת°מן דנחין מאני שמיא ואף מזרח בדי מא°[…]ן° זרחין vacat'),
    ('77:3', '4QEnastr^b 23 8', '[…]ת° ארעא חד מנהון למדבר בה° בני אנשא וחד מנהון […]ל° […]'),
    ('77:3', '4QEnastr^b 23 9', '[…] למדברין ולש°[…]ע° […]ל°[…]ס° קושטא vacat'),
    ('77:4', '4QEnastr^b 23 10', '[…]ל ט°[…]ל°[…]חת עליהון תלגא°[…]'),
    # 4QEnastr^c 1 iii 3-9 (Milik 1976, pp. 292-293, Pl. XXX): En. 78:6-8
    ('78:6', '4QEnastr^c 1 iii 3', '[…]י°ר° ב°שמיא לאת°ח°[…]'),
    ('78:6', '4QEnastr^c 1 iii 4', '[…]מין בכל יום ויום° עד יום ארבעת עשר ומש°[…]'),
    ('78:7', '4QEnastr^c 1 iii 5', '[…]חמשת עשר ומשלמין בה כל נהורה°'),
    ('78:7', '4QEnastr^c 1 iii 6', '[…]ו°דבר ירחיא בפלגי שביעין vacat […]'),
    ('78:8', '4QEnastr^c 1 iii 7', '[…]ר°יא וביומא תנינא חד מן תל[…]'),
    ('78:8', '4QEnastr^c 1 iii 8', '[…]י°עיא חד מן חד ע°ש°[…]'),
    ('78:8', '4QEnastr^c 1 iii 9', '[…]° °[…]'),
    # 4QEnastr^b 25 (Milik 1976, p. 293, Pl. XXVII): En. 78:9-12
    ('78:9', '4QEnastr^b 25 1', '[…]שניא ל° °[…]'),
    ('78:9', '4QEnastr^b 25 2', '[…] vacat […]'),
    ('78:10', '4QEnastr^b 25 3', '[…]ש°בון אחרן אחזית לה די אזל ו°[…]'),
    ('78:12', '4QEnastr^b 25 4', '[…]ל[…]ח°ד°ש°ין ע°[…]'),
    # 4QEnastr^b 26 (Milik 1976, pp. 294-295, Pl. XXVII): En. 79:3-5 + 78:17-79:2
    ('79:3', '4QEnastr^b 26 1', '[…]…[…]'),
    ('79:3', '4QEnastr^b 26 2', '[…]ב°תרעא שתיתיא בה°[…]'),
    ('79:4', '4QEnastr^b 26 3', '[…]ומין תרן'),
    ('79:5', '4QEnastr^b 26 3', 'ומחסר מן דבר שמשא°[…]'),
    ('79:5', '4QEnastr^b 26 4', '[…]ק°ן° בה כדמות חזו דמי כדי נהורה בה האח°[…]'),
    ('78:17', '4QEnastr^b 26 5', '[…]ק°צ°ת דמי חזוא דן כדמות אנש° ו°ביממא מן°[…]'),
    ('78:17', '4QEnastr^b 26 6', '[…]ה בלחודהי'),
    ('79:1', '4QEnastr^b 26 6', 'וכען מחוא אנה לך ברי […]'),
    ('79:1', '4QEnastr^b 26 7', '[…]ח°שבון אח°ר°ן°[…]'),
    # 4QEnastr^b 28 (Milik 1976, pp. 295-296, Pl. XXX): En. 82:9-13
    ('82:9', '4QEnastr^b 28 1', '[…]מעדיהון לחדשיהון לדגליהון'),
    ('82:10', '4QEnastr^b 28 1', 'ו°[…]'),
    ('82:10', '4QEnastr^b 28 2', '[…]לט°נהון לכל מסרתהון'),
    ('82:11', '4QEnastr^b 28 2', 'אר°[…]'),
    ('82:11', '4QEnastr^b 28 3', '[…]ן ראשין ד°[…]ל°[…]'),
    ('82:11', '4QEnastr^b 28 4', '[…]רשין בי[…]'),
    ('82:13', '4QEnastr^b 28 5', '[…]לן° שמהת°[…]'),
]

# 4QEnastr^d (4Q211) 1 i-iii (Milik 1976, pp. 296-297, Pl. XXIX): after En. 82:20, a passage the
# Ethiopic does not have (winter, then a reckoning of the stars). ⸌ ⸍ encloses a letter the scribe
# wrote above the line (ii 5: Milik 1976, p. 297).
AFTER_82_20 = [
    '4QEnastr^d 1 i 1: […]א° °מ° …',
    '4QEnastr^d 1 i 2: […]ו°מטר מחתין […]ל ארעא וזרע',
    '4QEnastr^d 1 i 3: […]עשב ארעא ועא ונפ°ק ועל',
    '4QEnastr^d 1 i 4: […]ת° ושתוא הוה ועלי כל אילניא',
    '4QEnastr^d 1 i 5: […]ע°שר אילנין די לא חזה להון',
    '4QEnastr^d 1 i 6: […]ל° °[…]ל[…]ן° מתקימין',
    '4QEnastr^d 1 ii 2: דן מן משחתה °[…]',
    '4QEnastr^d 1 ii 3: מעשר תשיע ח°[…]',
    '4QEnastr^d 1 ii 4: תשיע חד וכוכ[…] נזחו ב°[…] שמיא° קד[…] נ°פ°קו',
    '4QEnastr^d 1 ii 5: ביומא קדמיא […] מעשר°[…]ת חד ותנינ⸌י⸍א חד מן חמשת',
    '4QEnastr^d 1 ii 6: עשר בשתית ח°[…]ת°לתיא ח[…]ן תלתין בשתית חד vacat',
    '4QEnastr^d 1 ii 7: […]ל[…]ל°[…]',
    '4QEnastr^d 1 iii 4: ב°[…]ש°ת ע°[…]°[…] ובאותה בימ°[…]',
    '4QEnastr^d 1 iii 5: אף°[…]ל°י°ל°יא דן מן ל°[…]לת תשיע ו°ח°מש°[…]',
    '4QEnastr^d 1 iii 6: ומעשר תשיע vacat […]',
    '4QEnastr^d 1 iii 7: […]ל°[…]',
]

# Per part: which fragments cover it (or why none does).
WITNESSES = {
    '02': ['No fragment of the Qumran manuscripts corresponds to En. 72-75 (Milik 1976, p. 274).'],
    '03': ['No fragment corresponds verse by verse. 4QEnastr^a (4Q208) and most of 4QEnastr^b (4Q209) preserve a "synchronistic calendar" of the moon and sun, day by day, of which Milik takes En. 73:1-74:9 to be the résumé (Milik 1976, pp. 273-275).'],
    '04': ['No fragment corresponds verse by verse; see part 03 on the synchronistic calendar (Milik 1976, pp. 273-275).'],
    '05': ['No fragment corresponds verse by verse. Milik takes En. 74:10-17 and 79:3-5 to contain the remains of a summary of the synchronistic calendar (Milik 1976, pp. 274-275).'],
    '06': ['No fragment of the Qumran manuscripts corresponds to En. 72-75 (Milik 1976, p. 274).'],
    '07': ['No fragment of the Qumran manuscripts corresponds to En. 72-75 (Milik 1976, p. 274).'],
    '08': ['4QEnastr^c (4Q210) 1 ii 1-10: 76:3-10; 4QEnastr^c 1 ii 13-20 and 4QEnastr^b (4Q209) 23: 76:13-77:4. Milik 1976, pp. 284-290, Pls. XXVII-XXVIII. The fragments correspond to the Ethiopic "in an approximate fashion" (Milik 1976, p. 284).'],
    '09': ['4QEnastr^c (4Q210) 1 ii 15-19 and 4QEnastr^b (4Q209) 23 3-9: 77:1-3. Milik 1976, pp. 287-290, Pls. XXVII-XXVIII.'],
    '10': ['4QEnastr^c (4Q210) 1 ii 20 and 4QEnastr^b (4Q209) 23 10: 77:4. Milik 1976, pp. 287-290.'],
    '11': ['4QEnastr^c (4Q210) 1 iii 3-9: 78:6-8 (Milik 1976, pp. 292-293, Pl. XXX); 4QEnastr^b (4Q209) 25 1-2: 78:9 (Milik 1976, p. 293, Pl. XXVII).'],
    '12': ['4QEnastr^b (4Q209) 25 3-4: 78:10-12 (Milik 1976, p. 293, Pl. XXVII); 4QEnastr^b 26 5-6: 78:17 (Milik 1976, pp. 294-295, Pl. XXVII).'],
    '13': ['4QEnastr^b (4Q209) 26: 79:3-5 and 78:17-79:2, in that order on the fragment (Milik 1976, pp. 294-295, Pl. XXVII). Milik places line 4 at 79:5, though its wording is close to 79:6 (Milik 1976, p. 295).'],
    '19': ['4QEnastr^b (4Q209) 28: 82:9-13 (Milik 1976, pp. 295-296, Pl. XXX).'],
    '20': ['4QEnastr^d (4Q211) 1 i-iii continues after 82:20 with a description of winter and a reckoning of the movements of the stars, which the Ethiopic does not have (Milik 1976, pp. 274, 296-297, Pl. XXIX). It corresponds to no verse of the Ethiopic and is given under aramaic_after_82_20.'],
}
