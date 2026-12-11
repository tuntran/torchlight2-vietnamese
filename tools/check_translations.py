"""Check translations/vi/*.csv: placeholders and format codes must survive.

Compares, per row, the multiset of [TOKENS], <STATn>, |cAARRGGBB, |u, %s-style
codes, {n} and literal \\n between English and Vietnamese. Keys like "s (seconds)" carry
an English-only hint in brackets: the game prints the whole translation (the hotbar
cooldown shows "12" + translation), so the hint must not be translated.
The item type line is built in the executable (CEquipment::getEquipmentType) as
T(rarity) + " " + T(type), so Vietnamese cannot put the type first: the rarity words are
labels ending in ":" ("Hiếm: Rìu"). The same words with a trailing space are item filter
column headers and stay plain. Exit 1 on mismatch.
"""
import collections, csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HINT_KEY = re.compile(r"^\S.{0,14} \((seconds|minutes|hours|quantity|skill)\)$")
RARITY_LABELS = ("Unique", "Legendary", "Rare", "Enchanted", "Unidentified")
FILTER_HEADERS = ("Unique ", "Legendary ", "Rare ")
TOKEN = re.compile(r"\[[A-Za-z0-9_ ]+\]|<[A-Za-z0-9_]+>|\|c[0-9A-Fa-f]{8}|\|u|%[0-9.]*[sdfi%]|\{[0-9]+\}|\\n")


def main():
    bad = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "translations", "vi", "*.csv"))):
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
        done = 0
        for r in rows:
            vi = r["vietnamese"]
            if not vi:
                continue
            done += 1
            if collections.Counter(TOKEN.findall(r["english"])) != collections.Counter(TOKEN.findall(vi)):
                bad += 1
                print(f"MISMATCH {os.path.basename(path)}: {r['english'][:70]!r} -> {vi[:70]!r}")
            elif HINT_KEY.match(r["english"]) and "(" in vi:
                bad += 1
                print(f"HINT KEPT {os.path.basename(path)}: {r['english']!r} -> {vi!r}")
            elif r["english"] in RARITY_LABELS and not vi.endswith(":"):
                bad += 1
                print(f"RARITY LABEL {os.path.basename(path)}: {r['english']!r} -> {vi!r} (needs trailing ':')")
            elif r["english"] in FILTER_HEADERS and (not vi.endswith(" ") or re.search(r"[:·]", vi)):
                bad += 1
                print(f"FILTER HEADER {os.path.basename(path)}: {r['english']!r} -> {vi!r}")
        print(f"{os.path.basename(path)}: {done}/{len(rows)}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
