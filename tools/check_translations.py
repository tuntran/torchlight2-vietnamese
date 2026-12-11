"""Check translations/vi/*.csv: placeholders and format codes must survive.

Compares, per row, the multiset of [TOKENS], <STATn>, |cAARRGGBB, |u, %s-style
codes, {n} and literal \\n between English and Vietnamese. Keys like "s (seconds)" carry
an English-only hint in brackets: the game prints the whole translation (the hotbar
cooldown shows "12" + translation), so the hint must not be translated. Exit 1 on mismatch.
"""
import collections, csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HINT_KEY = re.compile(r"^\S.{0,14} \((seconds|minutes|hours|quantity|skill)\)$")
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
        print(f"{os.path.basename(path)}: {done}/{len(rows)}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
