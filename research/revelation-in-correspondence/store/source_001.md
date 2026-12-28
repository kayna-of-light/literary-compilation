# Source 001: Swedenborg, *Apocalypse Explained*, counted

**Edition**: Emanuel Swedenborg, *Apocalypse Explained*, translated by John C. Ager, revised by John Whitehead, 6 vols., Standard Edition (West Chester, PA: Swedenborg Foundation, 2009). PDFs: `https://swedenborg.com/wp-content/uploads/2013/03/swedenborg_foundation_apocalypse_explained_0N.pdf` (N = 1–6). Accessed 2026-12-23.

**Read**: the editor's preface; §§1, 39, 227, 355, 364, 372, 381, 430, 532, 714, 724, 774, 815, 817, 847, 932, 1031, 1097. The rest was searched and counted, not read through.

## Question

*The Book That Swedenborg Could Not Finish* argues that the reading narrows at Revelation 12. Is that an impression, or can it be shown?

## Method

`scripts/count_apocalypse_explained.py`. The six volumes are joined, cut at the running chapter headings, and searched for two families of words:

- faith separated from charity: "faith alone", "solifid-", "faith separate", "separate(d) from (the) charity / life / works / good works", "without charity", "without works";
- names of confessions: Papist(s), papal, the pope, Catholic, Reformed, Protestant, Luther-, Calvin-, Melanc-.

The rate is hits per 10,000 words. The count is of the English translation.

## Result

| Chapters of Revelation | Words | Faith separated from charity | Names of confessions |
|---|---|---|---|
| 1–2 and 4–11 | 823,000 | 1.1 | 0.9 |
| 3 | 86,000 | 13.6 | 0.9 |
| 12–16 | 340,000 | 10.0 | 2.2 |
| 17–19:10 | 147,000 | 0.3 | 8.7 |

Chapter 3 is the exception. Laodicea there signifies "those who are in faith alone" (§227).

## What Swedenborg says himself

- §39: "composite numbers have a like meaning with the simple numbers from which they are produced by multiplication". Two library documents had cited this as §54; corrected 2026-12-23. The same rule is at §532; the four simple numbers two, three, five and seven are named at §430.
- §714: the dragon signifies "all who are merely natural and sensual from the love of self", who "think to be saved by knowledge alone apart from life".
- §847: six "is composed of the numbers two and three multiplied together"; "that number is tripled; and by triplication the number 666 arises. For a thing triplicated signifies completeness and fullness from beginning to end".
- §932 (chapter 15): faith separated from charity has "been treated of in the explanations of two preceding chapters (the twelfth and thirteenth)". He marks the turn at the same place as the count.

## Limits

- A count shows where a subject takes over. It does not show why. The two causes given in the thesis (no historical tier; an 18th-century formation) are interpretation.
- From chapter 15 on, articles on charity, the commandments and other subjects are appended to the explanations. They are included in the word totals.
