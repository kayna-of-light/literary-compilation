"""Write the input files given to the reading agents.

  python build/prepare_agent_inputs.py pre    one file per part for the pre-reading agents
                                              (WORK/pre_reading/part_XX.yaml, without the reading
                                              fields) and WORK/pre_reading/text.yaml (meta, sources,
                                              the notes on the whole text and, per part, id, ref, title,
                                              source text, translation)
  python build/prepare_agent_inputs.py full   the whole file, unchanged except that the final reading
                                              and the compiler's critical notes (pre_reading.notes) are
                                              left out, split for the full-reading agent into
                                              WORK/full_reading/in/00_meta_sources.yaml and part_XX.yaml

Reads WORK/reading.yaml (built by build/build_yaml.py).
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from paths import WORK
import yaml


def dump(o):
    return yaml.dump(o, allow_unicode=True, sort_keys=False, width=100000)


stage = _sys.argv[1] if len(_sys.argv) > 1 else ''
d = yaml.safe_load(open(WORK + 'reading.yaml', encoding='utf-8'))
if stage == 'pre':
    out = WORK + 'pre_reading/'
    _os.makedirs(out, exist_ok=True)
    open(out + 'text.yaml', 'w', encoding='utf-8').write(dump({
        'meta': d['meta'], 'sources': d['sources'], 'whole_text_notes': d['whole_text_notes'],
        'parts': [{k: p[k] for k in ('id', 'ref', 'title', 'source_text', 'aramaic_after_82_20', 'translation') if k in p}
                  for p in d['parts']]}))
    for p in d['parts']:
        open(out + f"part_{p['id']}.yaml", 'w', encoding='utf-8').write(
            dump({k: v for k, v in p.items() if k not in ('reading', 'pre_reading')}))
elif stage == 'full':
    out = WORK + 'full_reading/in/'
    _os.makedirs(out, exist_ok=True)
    meta = {k: v for k, v in d['meta'].items() if k != 'reading'}
    meta['pre_reading'] = meta['pre_reading'].split(' notes are the compiler')[0]
    open(out + '00_meta_sources.yaml', 'w', encoding='utf-8').write(
        dump({'meta': meta, 'sources': d['sources'], 'whole_text_notes': d['whole_text_notes']}))
    for p in d['parts']:
        q = {k: v for k, v in p.items() if k != 'reading'}
        if 'pre_reading' in q:
            q['pre_reading'] = {'text': q['pre_reading']['text']}
        open(out + f"part_{p['id']}.yaml", 'w', encoding='utf-8').write(dump(q))
else:
    _sys.exit(__doc__)
print('written to', out)
