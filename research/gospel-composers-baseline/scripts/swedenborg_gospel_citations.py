"""How often does Swedenborg follow a Gospel (or Acts) citation with a signification?

Usage: python swedenborg_gospel_citations.py <folder with .txt files of the Standard Edition>
Texts: Arcana Coelestia, Apocalypse Explained, Apocalypse Revealed, Divine Providence, Four Doctrines,
True Christian Religion (pdftotext output; not committed). The Spiritual Diary is NOT included.
A citation counts as "decoded" if signif-/correspond-/represent- occurs within WINDOW characters after it.
This is a coarse proxy: it does not read the passage, and long proof-text lists lower the rate.
"""
import glob
import re
import sys

PASSAGES = {
    "Conception, Matt 1:18-25": ("Matt", 1, 18, 25), "Annunciation, Luke 1:26-38": ("Luke", 1, 26, 38),
    "Nativity, Luke 2:1-20": ("Luke", 2, 1, 20), "Magi, Matt 2:1-12": ("Matt", 2, 1, 12),
    "Flight to Egypt, Matt 2:13-23": ("Matt", 2, 13, 23), "Crucifixion, Matt 27:26-54": ("Matt", 27, 26, 54),
    "Crucifixion, John 19:1-37": ("John", 19, 1, 37), "Luke 24:36-43": ("Luke", 24, 36, 43),
    "John 21:15-23": ("John", 21, 15, 23), "Prologue, John 1:1-14": ("John", 1, 1, 14),
    "Commission, Matt 28:18-20": ("Matt", 28, 18, 20), "Parables, Matt 13": ("Matt", 13, 3, 50),
    "Samaritan, Luke 10:30-37": ("Luke", 10, 30, 37), "Virgins, Matt 25:1-13": ("Matt", 25, 1, 13),
    "Rich man, Luke 16:19-31": ("Luke", 16, 19, 31), "Tenants, Matt 21:33-44": ("Matt", 21, 33, 44),
    "Acts (any)": ("Acts", None, 0, 0),
}
CITE = re.compile(r"\b(Matt|Mark|Luke|John|Acts)(?:thew)?\.? ((?:\d+:\s?\d+[^;)A-Za-z]{0,60}[;,]?\s*)+)")
SIGN = re.compile(r"signif|correspond|represent")


def main(folder: str) -> None:
    texts = [re.sub(r"\s+", " ", open(f, errors="ignore").read()) for f in sorted(glob.glob(folder + "/*.txt"))]
    for window in (300, 700):
        print(f"window {window}")
        for name, (book, chapter, first, last) in PASSAGES.items():
            counts = []
            for text in texts:
                for m in CITE.finditer(text):
                    if m.group(1) != book:
                        continue
                    for c, vs in re.findall(r"(\d+):\s?([\d,\s–-]+)", m.group(2)):
                        verse = int(re.findall(r"\d+", vs)[0]) if re.findall(r"\d+", vs) else 0
                        if chapter is None or (int(c) == chapter and first <= verse <= last):
                            counts.append(len(SIGN.findall(text[m.end():m.end() + window])))
            n = max(1, len(counts))
            print(f"  {name:32s} n={len(counts):4d}  decoded {sum(x > 0 for x in counts) / n:4.0%}  >=3 {sum(x > 2 for x in counts) / n:4.0%}")


if __name__ == "__main__":
    main(sys.argv[1])
