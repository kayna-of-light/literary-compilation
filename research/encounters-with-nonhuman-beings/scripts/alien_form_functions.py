"""Exploratory: coded functions (guidance, teaching, telepathic communication) in the ~30 NDE accounts that describe
beings or places in 'alien' form inside the experience (store/source_006, store/source_013), against all other records,
crude and adjusted for log word count. The 30 were selected by one reader; functions are coded per account, not per being.
Not registered; not citable in data/ until reproduced in a structured-data-analysis notebook.
Run from structured-data-analysis/projects/nde/scripts.
"""
import nde_dataset as nd
df = nd.load_frame()
TITLES = ['A lifetime: Brief', 'Algerian Man Hit by Car', 'Archive through July 15, 2002 - Anonymous (Monday, July 15, 2002 - 11:58 pm)',
          'Dying woman experiences life as a flower', 'Meeting Fate Head-on', 'Pepi NDE 67', 'Roger C NDE 744', 'Chris D NDE 794',
          'Ron A NDE 916', 'Bryan S NDE 2528', 'Debra J NDE 2705', 'Beverly B Possible NDE 2945', 'Stephen T NDE 3359',
          'Suzanne B NDE 239', 'Lynne H NDE 4233', 'Jon B NDE 4369', 'SJ NDE 7094', 'Leonardo Probable NDE 8305', 'Jia Ming',
          'Brian H STE 8554', 'Claudine NDE 8798', 'Bonnie J Probable NDE 8836', 'Natalie H NDE 8908', 'Dr. Dennis M NDE 8911',
          'Val C NDE 9155', 'Sam K Probable NDE 9347', 'Kevin L NDE 9362', 'Karen NDE 9425', 'Michael B NDE 9744', 'Bristol O NDE 13171']
sel = df['title'].fillna('').apply(lambda t: any(t.startswith(n) for n in TITLES))
sel &= ~df.duplicated('title')
print('selected', int(sel.sum()))
d = df.assign(alien=sel.astype(int))
d['g'] = d['guidance_received'].eq('yes').astype(int)
d['t'] = d['guidance_types'].apply(lambda v: 'teaching' in list(v) if v is not None else False).astype(int)
d['te'] = d['communication_modes'].apply(lambda v: any('telepath' in str(x) for x in (list(v) if v is not None else []))).astype(int)
for o, name in [('g', 'guidance'), ('t', 'teaching'), ('te', 'telepathic')]:
    k = int(d.loc[sel, o].sum()); r = nd.adjusted_odds_ratio(d, o, 'alien')
    print(f"{name}: {k}/{int(sel.sum())} vs archive {100*d.loc[~sel, o].mean():.1f}%; crude OR {r['crude_or']:.2f}, adj OR {r['adj_or']:.2f} ({r['adj_ci'][0]:.2f}-{r['adj_ci'][1]:.2f}), p {r['adj_p']:.3g}")
print('also has a light being:', int(df.loc[sel, 'has_light_being'].astype(bool).sum()))
