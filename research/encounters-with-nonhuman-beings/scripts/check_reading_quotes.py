"""Checks every quotation in synthesis/reading_surroundings_findings.md against the account it is given under, and that
the groupings in "What holds" cover the thirty exactly once. Usage: check_reading_quotes.py <structured-data-analysis/data>"""
import json, pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8')
DATA = pathlib.Path(sys.argv[1])
NOTE = pathlib.Path(__file__).parent.parent / 'synthesis' / 'reading_surroundings_findings.md'
FILES = {
 '1': 'iands/a-lifetime-brief-moments-of-light-when-suddenly-truth-beams-on-us', '2': 'iands/algerian-man-hit-by-car-is-visited-by-jesus-mohammed-shiva-and-female-deity',
 '3': 'iands/archive-through-july-15-2002-001', '4': 'iands/dying-woman-experiences-life-as-a-flower-and-fish-while-out-of-body', '5': 'iands/meeting-fate-head-on',
 '6': 'nderf/00002_pepi-nde-67', '7': 'nderf/00253_roger-c-nde', '8': 'nderf/00300_chris-d-nde', '9': 'nderf/00383_ron-a-nde', '10': 'nderf/00804_bryan-s-nde-2528',
 '11': 'nderf/00901_debra-j-nde-2705', '12': 'nderf/01031_beverly-b-possible-nde-2945', '13': 'nderf/01308_stephen-t-nde-3359', '14': 'nderf/01401_suzanne-b-nde',
 '15': 'nderf/02064_lynne-h-nde-4233', '16': 'nderf/02164_jon-b-nde-4369', '17': 'nderf/03580_sj-nde-7094', '18': 'nderf/04350_leonardo-probable-nde-8305',
 '19': 'nderf/04445_jia-ming-possible-nde-16093', '20': 'nderf/04510_brian-h-ste-8554-nde-8554', '21': 'nderf/04657_claudine-nde-8798',
 '22': 'nderf/04672_bonnie-j-probable-nde-8836', '23': 'nderf/04713_natalie-h-nde-8908', '24': 'nderf/04716_dr-dennis-m-nde-8911', '25': 'nderf/04890_val-c-nde-9155',
 '26': 'nderf/05013_sam-k-probable-nde-9347', '27': 'nderf/05022_kevin-l-nde-9362', '28': 'nderf/05056_karen-nde-9425', '29': 'nderf/05267_michael-b-nde-9744',
 '30': 'nderf/05538_bristol-o-nde-13171', 'Natacha P 8551': 'nderf/04511_natacha-p-nde-8551', 'Thomas B 9832': 'nderf/05332_thomas-b-nde-9832',
 'Galadriel K 13175': 'nderf/05542_galadriel-k-nde-13175'}
norm = lambda s: re.sub(r"[“”\"'’‘]", '', ' '.join(s.split())).lower()
text = NOTE.read_text(encoding='utf-8')
bad = n = 0
for m in re.finditer(r'^\*\*(?:(\d+)\. [^*]*|([A-Z]\w+ [A-Z] \d+)\.)\*\*(.*)$', text, re.M):
    key = m[1] or m[2]
    src = norm(json.loads((DATA / (FILES[key] + '.json')).read_text(encoding='utf-8'))['content'])
    for q in re.findall(r'"([^"]+)"', m[3]):
        n += 1
        if norm(q).rstrip('.') not in src:
            bad += 1; print('NOT FOUND', key, '|', q)
print('quotations checked', n, 'not found', bad)
hold = re.search(r'\*\*The place follows the person\.\*\*.*', text)[0]
groups = [set(map(int, g.split(', '))) for g in re.findall(r'\((\d+(?:, \d+)*)\)', hold)]
main, sub = groups[:4], groups[4:]
print('groups', [len(g) for g in main], 'cover 1-30 once:', sorted(x for g in main for x in g) == list(range(1, 31)))
print('subgroups', [len(g) for g in sub], 'cover the first group once:', sorted(x for g in sub for x in g) == sorted(main[0]))
