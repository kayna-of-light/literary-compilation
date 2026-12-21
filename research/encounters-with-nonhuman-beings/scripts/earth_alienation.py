"""Exploratory: the NDE schema's earth_alienation field (Q3.5.2, "Sense of not belonging on Earth or being a 'stranger'")
against mission commissioning and identification of the spiritual realm as home.

Not a registered test and not yet in a structured-data-analysis notebook; no figure from it may be cited in a data/ document
until it is reproduced in a notebook there (structured-data-analysis CLAUDE.md §2.6, §4.15). Reliability of earth_alienation
has not been measured by the second coder (§6.2).

Run from structured-data-analysis/projects/nde/scripts with scipy, statsmodels and pydantic installed.
"""
import nde_dataset as nd
df = nd.load_frame()
ea = nd.isin(df, "earth_alienation", ["yes_explicit", "implied"])
stated = nd.isin(df, "earth_alienation", ["yes_explicit", "implied", "no"])
mc = nd.isin(df, "mission_commissioned", ["yes_explicit", "implied"])
home = df["home_identifications"].apply(lambda v: "spiritual_realm" in (list(v) if v is not None else []))
print("earth_alienation, all records:", nd.fmt_pct(int(ea.sum()), len(df)))
print("earth_alienation, where stated:", nd.fmt_pct(int(ea.sum()), int(stated.sum())))
d = df.assign(ea=ea.astype(int), mc=mc.astype(int), home=home.astype(int))
for exp in ["mc", "home"]:
    print("ea ~", exp, nd.adjusted_odds_ratio(d, "ea", exp))
for name, g in [("commissioned", mc), ("not commissioned", ~mc), ("home = spiritual realm", home), ("other", ~home)]:
    print(name, nd.fmt_pct(int((ea & g).sum()), int(g.sum())))
