"""Extract every translatable English string into translations/vi/*.csv.

Reads files previously unpacked by tl2pak.py into extracted/. The source list is
the ORIGINAL side of the Polish TRANSLATION.DAT (the slot we reuse). Each string
lands in the first category that uses it, in CATEGORIES order; whatever no data
file claims goes to misc.csv. Existing Vietnamese translations are preserved.
A Vietnamese value equal to the English one marks a name kept on purpose.
"""
import csv, os, re, struct, sys

sys.path.insert(0, os.path.dirname(__file__))
from tl2dat import read_dat, translation_pairs  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA = os.path.join(ROOT, "extracted", "MEDIA")
OUT = os.path.join(ROOT, "translations", "vi")
H_NAME, H_DESC, H_UNID_NAME, H_DEV_NOTE = 0x832F7C76, 0x13B3DCA2, 0xB9F80B70, 0x69A1DC40
TYPE_TRANSLATE = 8
CATEGORIES = ["ui", "stats", "skill_names", "skill_desc", "item_names", "affixes", "recipes",
              "quests", "item_desc", "monsters", "world", "misc"]


def dat_strings(folder, pick):
    found = {}
    for dp, _, fn in os.walk(os.path.join(MEDIA, folder)):
        for f in sorted(fn):
            if not f.endswith(".DAT"):
                continue
            try:
                root = read_dat(os.path.join(dp, f))
            except Exception:
                continue
            stack = [root]
            while stack:
                b = stack.pop()
                for k, t, v in b.props:
                    if t == TYPE_TRANSLATE and isinstance(v, str):
                        c = pick(k)
                        if c:
                            found.setdefault(v, c)
                stack.extend(b.children)
    return found


def prefixed_utf16(data, wanted, lens):
    """Find u16-length-prefixed UTF-16 strings (binary layouts)."""
    hits = set()
    for i in range(len(data) - 4):
        n = data[i] | data[i + 1] << 8
        if n in lens and i + 2 + 2 * n <= len(data):
            try:
                s = data[i + 2:i + 2 + 2 * n].decode("utf-16-le")
            except UnicodeDecodeError:
                continue
            if s in wanted:
                hits.add(s)
    return hits


def exe_strings(exe, wanted):
    data = open(exe, "rb").read()
    return {m.group().decode("utf-32-le") for m in re.finditer(rb"(?:[\x09\x0a\x20-\x7e]\x00\x00\x00){2,}", data)} & wanted


def main():
    exe = sys.argv[1]
    pairs = translation_pairs(read_dat(os.path.join(MEDIA, "TRANSLATIONS", "POLISH", "TRANSLATION.DAT")))
    wanted = {o for o, _ in pairs}
    cat = {}

    def add(strings, c):
        for s in strings:
            if s in wanted and s not in cat:
                cat[s] = c

    # UI first so shared strings land in ui.csv
    lens = {len(s) for s in wanted}
    ui = set()
    for dp, _, fn in os.walk(os.path.join(MEDIA, "UI")):
        for f in fn:
            if f.upper().endswith((".LAYOUT", ".DAT", ".IMAGESET")):
                ui |= prefixed_utf16(open(os.path.join(dp, f), "rb").read(), wanted, lens)
    ui |= exe_strings(exe, wanted)
    ui |= set(dat_strings("KEYMAPPING", lambda k: "ui"))
    add(sorted(ui), "ui")
    eff = read_dat(os.path.join(MEDIA, "EFFECTSLIST.DAT"))
    stack, stats = [eff], []
    while stack:
        b = stack.pop()
        stats += [v for k, t, v in b.props if t == TYPE_TRANSLATE]
        stack.extend(b.children)
    add(sorted(set(stats)), "stats")
    add(sorted(dat_strings("STATS", lambda k: "stats")), "stats")
    add(sorted(dat_strings("SKILLS", lambda k: "skill_names" if k == H_NAME else None)), "skill_names")
    add(sorted(dat_strings("SKILLS", lambda k: None if k in (H_NAME, H_DEV_NOTE) else "skill_desc")), "skill_desc")
    add(sorted(dat_strings("UNITS/ITEMS", lambda k: "x" if k in (H_NAME, H_UNID_NAME) else None)), "item_names")
    add(sorted(dat_strings("SETS", lambda k: "x" if k == H_NAME else None)), "item_names")
    add(sorted(dat_strings("AFFIXES", lambda k: "x")), "affixes")
    add(sorted(dat_strings("RECIPES", lambda k: "x")), "recipes")
    add(sorted(dat_strings("SKILLS", lambda k: None if k == H_DEV_NOTE else "x")), "skill_desc")
    add(sorted(dat_strings("QUESTS", lambda k: "x")), "quests")
    add(sorted(dat_strings("UNITS/ITEMS", lambda k: "x")), "item_desc")
    add(sorted(dat_strings("UNITS", lambda k: "x")), "monsters")
    for folder in ("DUNGEONS", "WAYPOINTS", "TRIGGERABLES", "LAYOUTS", "LEVELSETS", "MOVIES"):
        add(sorted(dat_strings(folder, lambda k: "x")), "world")
    add(sorted(wanted), "misc")

    os.makedirs(OUT, exist_ok=True)
    for c in CATEGORIES:
        path = os.path.join(OUT, c + ".csv")
        old = {}
        if os.path.exists(path):
            old = {r["english"]: r["vietnamese"] for r in csv.DictReader(open(path, encoding="utf-8"))}
        rows = sorted(s for s, k in cat.items() if k == c)
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["english", "vietnamese"])
            for s in rows:
                w.writerow([s, old.get(s, "")])
        print(f"{c}: {len(rows)} strings")


if __name__ == "__main__":
    main()
