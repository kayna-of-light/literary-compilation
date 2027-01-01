"""Notes per part (stage 3), and notes on the text as a whole.

Notes give only (1) what researchers have written on the text, in their words or close to them,
with the source and page, and (2) the compiler's comparisons of the witnesses with each other
(kind manuscript). No reading and no interpretation. Source ids are those of build_yaml.SOURCES;
a locator follows the id. "bm ed. 1" is Dillmann's text as transcribed in Beta masahaeft;
"dillmann NN" is his printed page, checked on the scan (PDF page = printed page + 18)."""
import json
import re

T, M, PA = 'text', 'manuscript', 'parallel'


def n(kind, ref, note, source):
    return {'kind': kind, 'ref': ref, 'note': note, 'source': source}


WHOLE = [
    n(T, '72–82', 'Neugebauer: "the text, as we have it, consists of two major versions, both covering essentially the same material, to which are added several still more fragmentary pieces." He finds the two versions in 72–76 and 77–79:1, fragments of further versions in 79:2–80:1, and in 82 a description of the hierarchy of the stars that "evidently belongs to a quite different source".', 'neugebauer 3'),
    n(T, '72–82', 'Neugebauer: "It is also important to note that purely calendaric rules on fasts and feasts are conspicuously absent, in marked contrast to the later Ethiopic \'computus\' of Judaic and Christian origin."', 'neugebauer 3'),
    n(M, '72–82', 'Black: "That the Ethiopic texts go back ultimately to this Aramaic Enoch is amply demonstrated by the surviving fragment of En 78.6-8, 9-12 etc."', 'black 34'),
]

NOTES = {f'{i:02d}': [] for i in range(1, 21)}

NOTES['01'] = [
    n(T, '72:1', 'Neugebauer: "The expression hezabihomu, literally \'their tribes, populations\', obviously refers to the hierarchical grouping of the stars. Similarly šeltānomu means \'their powers\', exercised by the stars over the division of the year, the seasons and the epagomenal days."', 'neugebauer 10'),
    n(M, '72:1', 'Black compares šeltānomu ("their powers") with 82:10 and with 4QEnastr^b 28 2 (Milik 1976, p. 295).', 'black 34'),
]

NOTES['02'] = [
    n(T, '72:2–37', 'Neugebauer: the core of the chapter "is formed by twelve strictly parallel verses that describe the variation of the length of daylight and night during the year", with a general introduction (72:2–7) and general remarks (72:33–37); "This structure of the chapter has been obscured by dividing the text into twenty-five verses unrelated to the original tabulation."', 'neugebauer 9'),
    n(T, '72:3', 'Neugebauer: the "windows" to the right and left of the gates are "presumably for the stars"; "It should be noted that \'right\' and \'left\' are not the same as \'south\' and \'north\' since these associations are reversed with the change of direction of the observer." "Arranged in sequence" "probably refers to the numbering of the gates from one to six or from south to north."', 'neugebauer 10'),
    n(M, '72:3', 'Ed. 2: six gates in the east and six (ስድስቱ) in the west. Beta maṣāḥǝft\'s transcription of Dillmann has ፮ in the east and ፯ (seven) in the west; Dillmann\'s printed page has ፮ (six) for both.', 'bm ed. 2; bm ed. 1; dillmann 46'),
    n(M, '72:6', 'Ed. 2: "these six (ስድስቱ) gates". Beta maṣāḥǝft\'s transcription of Dillmann has ፷ (sixty); Dillmann\'s printed page has ፮ (six).', 'bm ed. 2; bm ed. 1; dillmann 47'),
    n(T, '72:6–7', 'Neugebauer: "Why is gate 4 called \'large\'? Dillmann thinks of a comparison with the 12 windows which eject flames (72,7). Are other gates not provided with such windows?"', 'neugebauer 12'),
    n(M, '72:7', 'Ed. 2: twelve ኀዋኅው (openings, gates). Dillmann: twelve መሳክው (windows). Charles has "twelve window-openings".', 'bm ed. 2; dillmann; charles_apot'),
    n(M, '72:12', 'Ed. 2: the day grows by "two parts" (ክልኤተ እደ). Beta maṣāḥǝft\'s transcription of Dillmann has ፳ (twenty); Dillmann\'s printed page has ፪ (two).', 'bm ed. 2; bm ed. 1; dillmann 47'),
    n(T, '72:13; 72:19', 'Neugebauer: "The translation of teʾemerta ziʾahu as \'its sign\' is misleading since it could be taken as a reference to zodiacal signs (which do not exist in Enoch\'s astronomy)"; "the rising of the sun in a specific gate is \'indicative\' or \'characteristic\' for the seasons."', 'neugebauer 12'),
    n(M, '72:14', 'Ed. 2: the night becomes "six parts" (ስድስተ ክፍለ). Beta maṣāḥǝft\'s transcription of Dillmann has ፷ (sixty); Dillmann\'s printed page has ፮ (six).', 'bm ed. 2; bm ed. 1; dillmann 47'),
    n(M, '72:22', 'Ed. 2: the night grows longer "than the night" (እምሌሊት). Dillmann: "than the day" (እምዕለት).', 'bm ed. 2; dillmann'),
    n(M, '72:25; 72:31', 'Ed. 2 adds "on account of its sign" (በእንተ ትእምርተ ዚኣየ in 72:25, ዚኣሃ in 72:31); Dillmann lacks it in both verses. In 72:25 ed. 2 also has "and rises" (ወይወፅእ) before "in the first gate", which Dillmann lacks.', 'bm ed. 2; dillmann'),
    n(M, '72:26', 'Ed. 2: the day is "seven parts" (ሰብዐተ ክፍለ). Beta maṣāḥǝft\'s transcription of Dillmann has ፯ (seven); Dillmann\'s printed page has ፮ (six). Neugebauer translates "the day is 6 parts".', 'bm ed. 2; bm ed. 1; dillmann 48; neugebauer 7'),
    n(M, '72:27', 'Neugebauer: "A serious disturbance occurred in verse 28 where a gloss (27) intruded into the text (with a repercussion still visible in 29)." He prints 72:27 in square brackets.', 'neugebauer 7, 9'),
    n(T, '72:27', 'Neugebauer: ʾarʾestihu, rendered "Bahnabschnitte" by Dillmann, means "simply the appearances (literally the \'heads\', the \'beginnings\') in the consecutive gates. This interpretation is supported by a variant in Tānā 9: ʾarʾayāhu". Black: Milik (1976, p. 282) equates ʾarʾestihu with an Aramaic word for "its sections" in 4QEnastr^b.', 'neugebauer 12; black 34'),
    n(M, '72:28', 'Ed. 2: the night is eleven parts "and the day one part" (ወመዓልት አሐደ ክፍለ). Dillmann, in the transcription and on the printed page: "and the day ፯ (seven) parts". Ed. 2 also lacks "the night" (ሌሊት) after "decreases".', 'bm ed. 2; bm ed. 1; dillmann 48'),
    n(M, '72:32', 'Neugebauer prints in square brackets "[And the year is exactly 364 days (long)]".', 'neugebauer 9'),
    n(M, '72:35', 'Both editions read "sixty" (ስሳ, ፷). Neugebauer: "A number \'60\' (of risings and settings?) in verse 35 is omitted in several manuscripts (among them Tānā 9). This seems to be the better version." Charles: "As often as he returns sixty times (a–m). m, β \'as often as he returns, he returns sixty times\'."', 'bm ed. 2; dillmann; neugebauer 13; charles1912 156'),
]

NOTES['03'] = [
    n(T, '73:1–8', 'Neugebauer: "only the introduction is preserved (verses 1 to 3) while the tabulation breaks off after day 2. No doubt originally all days until full moon (day 14) had been listed."', 'neugebauer 14'),
    n(M, '73:2', 'Neugebauer: "Knibb\'s MS has \'sun\' instead of \'heaven\'. The parallel with 72,4 shows that \'heaven\' is the better version." Both editions here read "heaven" (ሰማይ).', 'neugebauer 14 n. 13; bm ed. 2; dillmann'),
    n(M, '73:3–4', 'The words "and thus it rises" (ወከመ ዝ ይሠርቅ) begin 73:4 in ed. 2; in Dillmann they stand before his full stop, at the end of 73:3, and are given there in this file.', 'bm ed. 2; dillmann'),
    n(T, '73:4–8', 'Neugebauer: "the term ṣebāḥ \'morning\' here stands for \'day\'"; "To retain in astronomical context the literal meaning of an idiom of this type leads to senseless translations".', 'neugebauer 14'),
    n(M, '73:4', 'Neugebauer: "The conclusion of this verse is incorrectly assigned in part to the next verse."', 'neugebauer 15'),
    n(M, '73:6–8', 'Neugebauer: "The numbers in these verses are obviously corrupt as the many variants show, in part probably caused by the usual confusion of sixes and sevens. Both translation and notes are therefore only tentative".', 'neugebauer 15'),
    n(M, '73:6', 'Black: "The correct translation of 1/14 is found at 78.6, manfaqa sābʿeta ʾeda, lit. \'half of a seventh part\': so Enastr^b 6.8".', 'black 35'),
    n(M, '73:6–7', 'The words "it sets with the sun" (የዐርብ ምስለ ፀሓይ) begin 73:7 in ed. 2; in Dillmann they stand before his full stop, at the end of 73:6, and are given there in this file.', 'bm ed. 2; dillmann'),
    n(M, '73:6; 73:7', 'Ed. 2 has ሰብዐቱ ሰብዐተ in 73:6 and ሰብዐቱ ወስድስቱ ("seven and six") in 73:7. Dillmann has ፯ወ፯ (seven and seven) in both verses; the printed page confirms 73:7.', 'bm ed. 2; dillmann 49'),
    n(M, '73:7', 'Neugebauer: "The number 1/7 . 1/7 . 1/2 at the end of verse 7 is perhaps a meaningless duplication from verse 6."', 'neugebauer 15'),
]

NOTES['04'] = [
    n(T, '74:1–2', 'Neugebauer: "A reference to the angel Uriel supports our impression that this chapter was originally not connected with the preceding or following chapter. Also full moon is here associated with day 15, not with day 14, as in chapter 73".', 'neugebauer 17'),
    n(M, '74:4', 'Ed. 2: the moon "completes" (ይፌጽም) its settings. Dillmann: it "changes" (ይዌልጥ) them.', 'bm ed. 2; dillmann'),
    n(M, '74:6', 'Neugebauer: "At the end of this verse the words \'enters for eight days the sixth gate\' do not belong here and should be deleted."', 'neugebauer 17'),
    n(M, '74:7', 'Neugebauer: "The assignment of seven days to the return to gate 4 … is a scribal error, perhaps caused by a similar passage in verse 8."', 'neugebauer 18–19 n. 18'),
]

NOTES['05'] = [
    n(M, '74:10–17', 'Neugebauer: "It is quite evident that these verses (10 to 17) are a later addition"; they "constitute an abortive attempt to describe an octaeteris"; "I surmise that this whole group of verses is a late addition, written under the influence of some computus treatise".', 'neugebauer 17–19'),
    n(T, '74:10–16', 'Neugebauer gives no translation of these verses: "It seems pointless to attempt to give an accurate translation of the confused nonsense which some scribes produced from some trivial arithmetical relations".', 'neugebauer 16'),
    n(M, '74:10', 'Dillmann has "is added" (ይትዌሰክ) before "five years"; ed. 2 lacks it. Charles: "if five years are added together".', 'bm ed. 2; dillmann; charles_apot'),
    n(M, '74:12', 'Dillmann adds "for ever" (ለዓለም). For the number of days ed. 2 reads 364; Beta maṣāḥǝft\'s transcription of Dillmann has ፫፻ወ፮ወ፬, and Dillmann\'s printed page has ፫፻ወ፷ወ፬ (364), as in 74:10.', 'bm ed. 2; bm ed. 1; dillmann 50'),
    n(M, '74:14', 'Ed. 2: 1062 days (ዐሠርቱ ምእት ወስሳ ወክልኤቱ) and "sixty-two days" at the end of the verse. Beta maṣāḥǝft\'s transcription of Dillmann has ፲፻ወ፰ወ፪ and ፰ወ፪ (eight and two); Dillmann\'s printed page has ፲፻ወ፷ወ፪ and ፷ወ፪ (1062 and 62), as in ed. 2. Charles: "1,062 days" and "(1,000 and) 62 days".', 'bm ed. 2; bm ed. 1; dillmann 51; charles_apot'),
]

NOTES['06'] = [
    n(M, '75:1–2', 'Neugebauer on the four days "not counted in the computus of the year": "This admission of a contradiction between theory and practice is obviously due to a gloss that intruded into the text."', 'neugebauer 20'),
    n(M, '75:1', 'Ed. 2: "which are not reckoned" (እለ ኢይትሐሰቡ). Beta maṣāḥǝft\'s transcription of Dillmann has እይትሐሰቡ; Dillmann\'s printed page has ኢይትሐሰቡ, as in ed. 2.', 'bm ed. 2; bm ed. 1; dillmann 51'),
    n(M, '75:2', 'Ed. 2: 364 (ሠለስቱ ምእት ወስሳ ወረቡዕ). Beta maṣāḥǝft\'s transcription of Dillmann has ፫፻ወ፰ወ፬; Dillmann\'s printed page has ፫፻ወ፷ወ፬ (364), as in ed. 2.', 'bm ed. 2; bm ed. 1; dillmann 51'),
]

NOTES['07'] = [
    n(T, '75:4', 'Neugebauer: "This picture has no parallel in the rest of the text and I suspect some confusion with the gates traversed by the sun (cf. also verse 7) or with the twelve windows from which flames are ejected (72,7)."', 'neugebauer 21'),
    n(M, '75:5', 'Neugebauer: "Probably an intrusion, in part duplicating verse 6."', 'neugebauer 21'),
    n(M, '75:8', 'Both editions read "above them and below them". Neugebauer: "Some manuscripts add here \'and below them\', which makes no sense. Unfortunately Knibb accepted this version (following Dillmann but not Flemming)."', 'bm ed. 2; dillmann; neugebauer 21 n. 22'),
]

NOTES['08'] = [
    n(T, '76:1–14', 'Neugebauer: "In 76 and 77 the speaker faces east, the \'front of heaven\' (gasa samay), thus north is \'left\' and south is \'right\'."', 'neugebauer 25'),
    n(T, '76:1–14', 'Neugebauer: "the twelve-wind arrangement contains four beneficial gates and only four qualities for the remaining eight gates. This suggests an historical evolution from an 8-point rose of winds to a 12-point arrangement". An abridged version of the list stands in 1 Enoch 34:2–36:1.', 'neugebauer 23–24'),
    n(M, '76:3', 'Milik: the Aramaic (4QEnastr^c 1 ii 1) enumerates the twelve gates in the order "[E S] N [W], just as in verses 5 to 13. At v. 3, the Ethiopic follows the order E N S W". Black: the Aramaic has "and the three (gates) which are after them are on the north (lit. the left)", which "corresponds to the clause in Ethiopic, \'and then those on the left\'. Charles bracketed this clause (Charles, Enoch, p. 163) as \'nonsense\'. It is undoubtedly original: the preceding clause \'and (then) three are in the direction of the north\' seems to be a doublet"; "there is no evidence in the fragment for [Milik\'s order] — only the north is mentioned."', 'milik 286; black 35'),
    n(M, '76:3', 'Charles: "The order of the winds in this verse is undoubtedly wrong"; "the clause which I have bracketed is nonsense in any case. It was added after the transposition."', 'charles1912 163'),
    n(M, '76:4', 'Milik: the Aramaic has "[The winds which] are for the healing of the earth and for its revival"; "E shorter, \'the winds of benediction and of prosperity\'". Further, E "is shorter and inverts the order of the phrases"; after the waters the Aramaic enumerates animals, plants and reptiles.', 'milik 286'),
    n(M, '76:6', 'Milik reads the wind of the middle eastern gate as "the east-east wind", like "the east-north wind" of the third gate. Black: "\'east-east\' is a meaningless tautology."', 'milik 286–287; black 35'),
    n(M, '76:7', 'Neugebauer: "Verse 7 is corrupt, as is evident from the restriction to only one quality (heat = moq, in some MSS misread to mot = death)."', 'neugebauer 25'),
    n(M, '76:8', 'Milik: the Aramaic "which they call the South" "is translated in E by \'which is beside it, come pleasant smells\'". The Greek translator may have read another word and rendered εὐοδία, "good route", which "was understood as εὐωδία, \'pleasant smell\', by the Abyssinian translator."', 'milik 287'),
    n(M, '76:10', 'Milik: "The Ethiopic text of this verse varies a lot from one manuscript to another." Neugebauer: "The text of this verse is corrupt but there is no doubt about the essential points, the order of the gates and the quality of the winds." He calls the name baḥr given to the north wind a gloss.', 'milik 287; neugebauer 22 n. 24, 25–26'),
    n(M, '76:10; 76:12', 'Dillmann prints "which is called baḥr" (ዘስሙ ባሕር) and "three" (፫) in 76:10, and "four" (፬) in 76:12, in square brackets; ed. 2 has them without brackets.', 'bm ed. 2; dillmann'),
    n(M, '76:13', 'Milik: the Aramaic (4QEnastr^b 23 1) has "destruction and death and [heat] and desolation"; "E omits \'and death\', but in 76: 5 some Ethiopic manuscripts have wamot instead of wamoq \'and heat\'." Black: "mot may have fallen out of Eth. by haplography."', 'milik 290; black 36'),
    n(M, '76:14', 'Black: the Aramaic has "the twelve gates of the four quarters of heaven"; "Eth.\'s \'four gates\' (ḫewāḫewe) is a scribal error for nafāsāt … \'quarters\' (Flemming)". Charles: "MSS. read \'portals\', i.e. θυρῶν corrupt for μερῶν". Milik: "\'their punishments\' has been added in the Ethiopic version (or even previously in the Greek translation)".', 'black 36; charles1912 165; milik 290'),
    n(M, '76:14', 'Ed. 2 has "and all their peace" (ወኵሎ ሰላሞሙ); Dillmann has "and their peace" (ወሰላሞሙ).', 'bm ed. 2; dillmann'),
]

NOTES['09'] = [
    n(T, '77:1–3', 'Neugebauer: "The cardinal directions are here enumerated in the order E-S-W-N, in contrast to 76 and 33 to 36 … As in 76,2 we are facing east."', 'neugebauer 26'),
    n(M, '77:1', 'Black: the Aramaic (4QEnastr^b 23 2) has "because there the Great One dwells"; "The Aram. assumes an etymology from Heb. …; the translator reads the text as … καταβαίνει ὁ ὕψιστος". Milik\'s translation of the Aramaic: "and they call the south South (darôm), because the Great One dwells (dā\'er rabbâ) there, and in it dwells [. . .] blessed forever." He calls it a "popular etymology".', 'black 36; milik 289–290'),
    n(T, '77:1', 'Milik: "I see in this passage an unmistakable reference to Mount Sinai (cf. En. 1: 4) and not to the mountain-throne of God in En. 25: 3, as Charles suggests, because the latter was situated in the north. See also Jub. 4: 26". Neugebauer: "where the Most High descends" is "explained in an Amharic (unpublished) commentary as a reference to Mt. Sinai".', 'milik 290; neugebauer 27'),
    n(M, '77:1', 'Neugebauer puts "and there in particular descends the one blessed in eternity" in braces: "Probably a gloss."', 'neugebauer 26 n. 29'),
    n(M, '77:2', 'Milik: "This verse is much shorter in E." Black\'s reading of the Aramaic: "And the West is called the great quarter, because there the heavenly luminaries wane, (celestial) bodies setting and (celestial) bodies entering, and all the stars; and on this account it is called West".', 'milik 291; black 36'),
    n(M, '77:3', 'Milik: "This verse has been drastically shortened in the Ethiopic version … with the result that the division into three parts is represented as applying to the North alone, and not to the whole earth." Milik\'s translation of the Aramaic: "[And I saw three sections] of the earth: one of them was for the dwelling of the sons of men in it; and one of them for all [the seas, and the rivers; and one of them] for the deserts and for the Seven and for the Paradise of righteousness." Black calls "the Seven" "a fascinating but unsupported guess".', 'milik 290, 291; black 37'),
]

NOTES['10'] = [
    n(M, '77:4', 'Neugebauer puts "And days and seasons and years traverse them" in braces as probably a gloss, and translates "traverse" for the traditional "pass away and vanish" (Charles), which "makes no sense in the present context". "Some MSS (but not Tānā 9) have here wayaḥawer: \'and proceed\'"; both editions here have ወየሐውር.', 'neugebauer 26–27, 27 n. 30; bm ed. 2; dillmann'),
    n(M, '77:4', 'Milik\'s translation of the Aramaic: "[And I saw] seven mountains, [higher than] all the mountains [which are on the] earth; and snow comes down upon them". Black: "and snow comes down upon them" is certain.', 'milik 290; black 37'),
    n(T, '77:5–8', 'Neugebauer: "The tendency of this geography is too mythological to allow accurate identifications. It seems plausible, however, to take the Erythrean Sea for the Persian Gulf"; the two islands "on land" "could be land between rivers, as Dillmann suggested (p. 238), Mesopotamia and Meroe. Milik assumed a Greek version meaning \'near land.\'"', 'neugebauer 27'),
]

NOTES['11'] = [
    n(T, '78:1–2', 'Neugebauer: "A two-division of the year is reflected in the attribution of two names to the sun"; "Corresponding to its four major phases the moon is given four names". Black: ʾEblā "can only be [the Aramaic for] \'the white one\'", ʾErāʿe "moon", and Benāsē "is probably corrupt in the first syllable (Dillmann) unless it stands for [the Aramaic for] \'man\' (cf. 78.17)."', 'neugebauer 29; black 37'),
    n(M, '78:6–7', 'Milik: "Verses 6 and 7 were more detailed in the original text than in the Ethiopic version". His translation of the end of the Aramaic of 78:7: "and it accomplishes (lit. guides) (its) phases by halves of sevenths."', 'milik 292–293'),
    n(T, '78:7', 'Neugebauer: "What the character of the \'year\' has to do in this context (verse 7) I do not understand. Error for \'month\' (hollow/full)?"', 'neugebauer 29'),
    n(M, '78:8', 'Black: the Aramaic (4QEnastr^c 1 iii 8) reads "and on the fourth day (the moon decreases) by one part from eleven parts", "i.e. to ten parts (not as Milik \'eleven parts\')".', 'black 38'),
    n(M, '78:9', 'Milik: "\'the years\', is not found in verse 9 of the Ethiopic version" (4QEnastr^b 25 1). Black: Milik\'s identification of this fragment "is doubtful".', 'milik 293; black 38'),
]

NOTES['12'] = [
    n(M, '78:10', 'Black: "Milik equates the fragment Enastr^b 25.1-4 with this verse but the identification is doubtful. All that is now visible in the photograph are the words: \'Another calculation I was shown with regard to it (the moon?).\'"', 'black 38'),
    n(T, '78:11', 'Neugebauer: "Prof. E. Isaac suggests … translating baqedma dahay as \'facing the sun\'."', 'neugebauer 29'),
    n(M, '78:11', 'Ed. 2: "until fifteen (ዐሥር ወኀምስ) days". Dillmann: ፲ወ፬ (fourteen), in the transcription and on his printed page. Charles and Neugebauer have fourteen.', 'bm ed. 2; dillmann 55; charles_apot; neugebauer 28'),
    n(M, '78:12', 'Milik: the Aramaic (4QEnastr^b 25 4) uses the Hebrew word for "new moons".', 'milik 293'),
    n(M, '78:17', 'Both editions read "twenty" (ዕሥራ, ፳). Neugebauer: "The reading 20 in the MSS is obviously a scribal error, unfortunately not emended by Dillmann and thus retained ever since. The Aramaic version has no number." Black: "There is nothing in the Aram. text about \'twenty (nine) days\', which could have arisen in the Eth. text from the Greek κατ\' εἰκόνα read as κατ\' εἴκοσι".', 'bm ed. 2; dillmann; neugebauer 29 n. 32; black 38'),
    n(M, '78:17', 'Black: the Aramaic (4QEnastr^b 26 4–5) is longer: "it resembles the likeness of a mirror when the light shines on it. On some nights this appearance resembles the image of a man". Milik\'s translation: "[In the night] this appearance looks a little as if it was the image of a man; and in the day this appearance [looks a little like the sun in the sky, and there is nothing else in her save] her light only." Black: "There is no evidence to support Milik\'s \'like the sun in the sky\'."', 'black 38–39; milik 294'),
    n(M, '78:11', 'Charles\'s electronic text opens a square bracket before "her light is accomplished in the heaven" and does not close it; in Charles 1912 the bracket closes after "heaven".', 'charles_apot; charles1912 168–169'),
]

NOTES['13'] = [
    n(M, '79:1', 'Black: the Aramaic (4QEnastr^b 26 6) has "And now I am showing to you, my son …".', 'black 39'),
    n(M, '79:3–5', 'Black: the Aramaic (4QEnastr^b 26 2–4) preserves "in the sixth gate …" and "(twenty five weeks) and two days. And it (the moon) falls behind the course of the sun …". Milik would "eliminate the conjunction \'for\' in the Ethiopic version" in 79:3.', 'black 39; milik 294'),
    n(M, '79:3–4', 'Neugebauer: "Details remain obscure since the text is obviously corrupt." "Sixth gate" and "first gate" "probably mean here \'a sixth gate\' and \'a first gate\', thus describing an interval of six gates traversed by the sun".', 'neugebauer 30'),
    n(M, '79:3–4', 'The word "and the decrement" (ወታሕጻጺት) ends 79:3 in ed. 2; in Dillmann (ወታኅፃፂት) it begins 79:4, after his full stop, and is given there in this file.', 'bm ed. 2; dillmann'),
]

NOTES['14'] = [
    n(M, '80:2–82:3', 'Neugebauer: "80,2 to 82,3 is an intrusion of non-astronomical material: apocalyptic and again concluding words to Methuselah."', 'neugebauer 31'),
    n(T, '80:1', 'Neugebauer: "The \'turning back\' probably refers to the return of the celestial bodies to the east after their setting".', 'neugebauer 31'),
    n(M, '80:6', 'Ed. 2: "and they do not turn (ወኢይትመየጡ) in their times". Dillmann: "and they are not seen (ወኢይትረአዩ) in their times". Charles: "And not appear at the seasons prescribed to them".', 'bm ed. 2; dillmann; charles_apot'),
]

NOTES['15'] = [
    n(M, '81:1–82:4', 'Nickelsburg: "modern commentators have generally conceded that this passage has been imported from another context"; 81:1–82:4a–c "is a piece of narrative, which concludes with another reference to calendrical error (82:4d-6)". "The heavenly tablets that Enoch views (81:1) do not contain astronomical laws, as one might expect from 80:1, but the records of all deeds of humanity".', 'nickelsburg 334–335'),
    n(M, '81:1', 'Nickelsburg\'s apparatus: β reads "O Enoch, look at the book of these tablets of heaven".', 'nickelsburg 334, note 81:1a'),
    n(M, '81:3', 'Ed. 2: "I blessed the great Lord (ለእግዚእ ዐቢይ) and King of glory", "and I blessed and I wept (ወበከይኩ) over the sons of Adam (አዳም)". Dillmann: "the Lord, the King of glory", "and I blessed over the sons of the world (ዓለም)". Nickelsburg: "wept" (bakayku) in Tānā 9, following Uhlig, against "I blessed" (bāraku) in other manuscripts; "Adam" against "of eternity" (ʿālam) in β.', 'bm ed. 2; dillmann; nickelsburg 334'),
    n(M, '81:4', 'Ed. 2: "and no guilt was found against him on the day of judgment" (ጌጋይ በላዕሌሁ በዕለተ ኵነኔ). Dillmann lacks "on the day of judgment". Nickelsburg: "There are two distinct sets of readings for this line" ("guilt against him", "the day of judgment"); "A combined text occurs in t²"; he posits "a corruption from laʿlēhu (\'against him\') to baʿelata kwennanē (\'on the day of judgment\')".', 'bm ed. 2; dillmann; nickelsburg 334'),
    n(PA, '81:4; 82:4; 99:10', 'Nickelsburg: the form of 82:4 "as a beatitude parallels 81:4, and its form and wording closely parallel 99:10 in the Epistle."', 'nickelsburg 336'),
]

NOTES['16'] = [
    n(M, '81:5', 'Both editions: "three holy ones" (ሠለስቱ, ፫; Dillmann\'s printed page, p. 57, has ፫). Charles: "those seven holy ones"; his note: "Seven holy ones (a). β \'three holy ones\'". Nickelsburg translates "seven", with "three" in β.', 'bm ed. 2; dillmann; charles_apot; charles1912 175; nickelsburg 333–334'),
    n(T, '81:5', 'Nickelsburg: "Although Enoch\'s interpreter throughout chaps. 72-80 has been the angel Uriel, 81:5 unexpectedly mentions a plurality of holy ones who return him to earth."', 'nickelsburg 335'),
    n(M, '81:6', 'Dillmann adds "to them" (ሎሙ) in "and testify to them, to all your sons". Nickelsburg\'s apparatus: some manuscripts read "your son" (waldeka) for "your children" (weludeka).', 'bm ed. 2; dillmann; nickelsburg 334'),
    n(M, '81:10', 'Nickelsburg\'s apparatus: "the Lord of eternity" (ʿālam); some manuscripts "of the ages" (ʿālamāt).', 'nickelsburg 334'),
]

NOTES['17'] = [
    n(M, '82:1', 'Nickelsburg\'s apparatus: "A few mss. of β omit" the line "and all of them I have revealed to you".', 'nickelsburg 333–334'),
    n(M, '82:3', 'Nickelsburg\'s apparatus: one manuscript (t) reads "and they will not sleep, but they will understand".', 'nickelsburg 334'),
    n(PA, '82:3; 92:3', 'Nickelsburg: "The language of 82:3a is paralleled in the introduction to the Epistle (92:3)."', 'nickelsburg 336'),
]

NOTES['18'] = [
    n(M, '82:4', 'Nickelsburg prints "«who listen to the words of the wise»" and "«For they will be saved.»" in his translation and refers to his commentary for the textual problem. Neither edition given here has these words.', 'nickelsburg 334; bm ed. 2; dillmann'),
    n(T, '82:4', 'Neugebauer: "In verse 4 ʾanqaṣ \'door\' (also \'division,\' \'chapter\' and \'cycle\') probably means here not the gates but the divisions between the seasons."', 'neugebauer 33'),
    n(M, '82:6', 'Ed. 2: 364 (ሠለስቱ ምእት ወስሳ ወረቡዕ). Beta maṣāḥǝft\'s transcription of Dillmann has ፫፻ወ፰ወ፬; Dillmann\'s printed page has ፫፻ወ፷ወ፬ (364), as in ed. 2.', 'bm ed. 2; bm ed. 1; dillmann 58'),
    n(M, '82:7', 'Ed. 2: "Uriel the angel (ኡርኤል መልአክ), whom (ዘአዘዘ) the Lord of all creation commanded for me". Dillmann: "Uriel, whom (ዘአዘዞ) the Lord of all the creation of the world (ፍጥረተ ዓለም) commanded for me". Charles: the manuscripts read "whom He hath commanded for me", "which I have emended into za\'azaza lotu = ἐπέταξε. But ἐπέταξε is corrupt for ὑπέταξε."', 'bm ed. 2; dillmann; charles1912 176'),
    n(M, '82:8', 'Ed. 2: "by day and by night" (በመዓልት ወበሌሊት). Dillmann: "by night and by day" (በሌሊት ወበመዓልት).', 'bm ed. 2; dillmann'),
]

NOTES['19'] = [
    n(M, '82:9–20', 'Neugebauer: "What follows in the remaining verses of Chapter 82 is obviously an addition taken from a different source"; Dillmann also assumes their "Unächtheit". Charles: "Dillmann regards these verses as a later addition to the book, but without adequate reason".', 'neugebauer 33, n. 34; charles1912 176'),
    n(M, '82:9', 'Milik\'s translation of the Aramaic (4QEnastr^b 28 1): "with regard] to their Zodiacal periods, their new moons, their (daily) signs"; E "in their festivals", and the last term is "omitted in E". Black: "There is no astronomical justification for taking [the word] as \'signs of the Zodiac\'"; "Eth.\'s \'months\' should be understood, in the light of Aram. …, as \'their new moons\'".', 'milik 295; black 39'),
    n(M, '82:11', 'Both editions: "three hundred and sixty-four with the heads of thousands". Charles: "For the three hundred and sixty (days) there are heads (gqu). t, β \'for the three hundred and sixty-four (days) with the heads\'." Milik judges preferable the reading "who separate the months and the year (into) three hundred and sixty-four (days) with the chiefs of a thousand".', 'bm ed. 2; dillmann; charles1912 176; milik 296'),
    n(T, '82:11', 'Neugebauer: "These leaders are presumably angels. Dillmann expressed their ranks by hellenistic titles: 4 toparchs, 12 taxiarchs, 360 chiliarchs."', 'neugebauer 33'),
    n(M, '82:13', 'The names in ed. 2: ምልክኤል, ሕልመልሜሌክ, ሚልኤል, ናሬል. In Dillmann: ምልክኤል, ህልእምሜሌክ, ሜልኤየል, ናሬል. Neugebauer: Melkiel, Helemmemelek, Meleyal, Narel.', 'bm ed. 2; dillmann; neugebauer 33'),
    n(T, '82:14', 'Neugebauer: "The second half of verse 14 seems to express in a clumsy fashion the fact that it is immaterial in a circular sequence of stars to distinguish between leading and following positions."', 'neugebauer 34'),
]

NOTES['20'] = [
    n(M, '82:15', 'Ed. 2: ምልክኤል, "called Tamaʿane (ተመዓኔ) and sun". Dillmann: ምልክያል, ተመዓኒ, and he adds እለ before "rules".', 'bm ed. 2; dillmann'),
    n(T, '82:15; 82:18', 'Neugebauer: "The names \'Southern Sun\' and \'Luminous Sun\', associated with seasonal leaders, do not fit very well, respectively, spring and summer, where they are mentioned."', 'neugebauer 34'),
    n(T, '82:16; 82:19', 'Neugebauer: "The \'signs\' are here clearly referring to climatic and agricultural characteristics (cf. 72,13)."', 'neugebauer 34'),
    n(M, '82:18', 'Ed. 2: "all the days of his dominion (ሥልጣኑ)"; the name ሕልመልሜሌክ. Dillmann: "all the days of his light (ብርሃኑ)"; ህልዕምሜሌክ. Charles: "all the days of his light".', 'bm ed. 2; dillmann; charles_apot'),
    n(M, '82:19', 'Ed. 2: ትእምርታተ, ይሁቡ, ይቡሰ ("they give their fruit dry"). Dillmann: ትእምርተ, ይሁብ, ይየብስ.', 'bm ed. 2; dillmann'),
    n(M, '82:20', 'Neugebauer: "Only the name Asfael is preserved for the last season. Here the text ends abruptly." Charles considers the name Asfael "merely an inversion" of Heloyaseph; Neugebauer: "There is, of course, no reason visible for such a reduction".', 'neugebauer 34, n. 36'),
    n(M, 'after 82:20', 'Milik: "The Greek translator of the Astronomical Book had at his disposal only a single manuscript, the last part of which … was mutilated. Alternatively, it was perhaps the Ethiopic translator who had at his disposal a mutilated copy of the Greek version." After spring and summer "there must inevitably have come, in the Aramaic original, the description of autumn and of winter. Now, the description of winter is found in Enastr^d 1 i." Black: "Milik detects in this piece the missing original of the description of autumn and winter which should have followed 82.20."', 'milik 297; black 39'),
]


def charles_brackets(parts_json):
    """One note per part listing the square brackets in Charles's translation."""
    out = {}
    for p in json.load(open(parts_json, encoding='utf-8')):
        b = re.findall(r'\[[^\]\[]*\]', p['text'])
        if b:
            out[p['id']] = n(M, p['ref'], 'Square brackets in the translation are Charles\'s: ' + '; '.join(b) + '.', 'charles_apot')
    return out
