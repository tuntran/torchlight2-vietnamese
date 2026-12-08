"""Build the Vietnamese payload (files keyed by their DATA.PAK path) into build/payload.

The pack reuses the game's "Polski" language slot:
  MEDIA/TRANSLATIONS/POLISH.DAT                  display name -> "Tiếng Việt"
  MEDIA/TRANSLATIONS/POLISH/TRANSLATION.DAT      ORIGINAL -> Vietnamese, or English when untranslated
  MEDIA/TRANSLATIONS/POLISH/UI/*.FONT, *.TTF     fonts with Vietnamese glyphs
  MEDIA/UICONSOLE/LOCALIZATION/PL_PL.LANGUAGE    controller UI table, same rule
Source data is read from DATA.PAK through the original (backed-up) MAN.
"""
import csv, glob, os, shutil, struct, sys

sys.path.insert(0, os.path.dirname(__file__))
import tl2pak  # noqa: E402
from tl2dat import Block, build_translation, read_dat, translation_pairs, write_dat  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/Torchlight II/"
                          "Torchlight2.app/Contents/Resources/PAKS/DATA.PAK")
OUT = os.path.join(ROOT, "build", "payload")
TR = "MEDIA/TRANSLATIONS/POLISH"
DISPLAY_NAME = "Tiếng Việt"
H_DISPLAY = 2200927350
H_PATHMAP = 0x8F298003
H_FROM = 374716928

# English .FONT definition -> replacement font file inside the Polish UI folder.
FONT_FILES = {
    "media/ui/slingbold.ttf": ("SLINGBOLD.TTF", "fonts/Bitter-Bold.ttf"),
    "media/ui/andrewbecker-heavy.ttf": ("HUGE.TTF", "fonts/AlegreyaSC-ExtraBold.ttf"),
    "media/ui/huge.ttf": ("HUGE.TTF", "fonts/AlegreyaSC-ExtraBold.ttf"),
    "media/ui/edo.ttf": (None, "media/UIConsole/Fonts/Bangers-Regular.ttf"),
}


def load_translations():
    vi = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "translations", "vi", "*.csv"))):
        for row in csv.DictReader(open(path, encoding="utf-8")):
            if row["vietnamese"].strip():
                vi[row["english"]] = row["vietnamese"]
    return vi


class Pak:
    def __init__(self, pak):
        man = os.path.join(ROOT, "backup", "DATA.PAK.MAN.orig")
        if not os.path.exists(man):
            man = pak + ".MAN"
        self.f = open(pak, "rb")
        self.idx = {e[0].upper(): e for e in tl2pak.read_man(man)}

    def read(self, path):
        _, _, off, size, _ = self.idx[path.upper()]
        return tl2pak.read_entry(self.f, off, size)


def put(path, data):
    dst = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "wb").write(data)


def language_table(raw, vi, name, code):
    p = 0

    def u():
        nonlocal p
        p += 4
        return struct.unpack_from("<I", raw, p - 4)[0]

    def s():
        n = u()
        nonlocal p
        p += 2 * n
        return raw[p - 2 * n:p].decode("utf-16-le")

    version, _, _, n = u(), s(), s(), u()
    pairs = [(s(), s()) for _ in range(n)]

    def ws(x):
        e = x.encode("utf-16-le")
        return struct.pack("<I", len(e) // 2) + e

    out = bytearray(struct.pack("<I", version) + ws(name) + ws(code) + struct.pack("<I", n))
    for o, _ in pairs:
        out += ws(o) + ws(vi.get(o, o))
    return bytes(out), sum(1 for o, _ in pairs if o in vi)


def main():
    pak = sys.argv[1] if len(sys.argv) > 1 else GAME
    shutil.rmtree(OUT, ignore_errors=True)
    vi = load_translations()
    src = Pak(pak)
    tmp = os.path.join(ROOT, "build", "tmp.dat")
    os.makedirs(os.path.dirname(tmp), exist_ok=True)

    open(tmp, "wb").write(src.read(TR + "/TRANSLATION.DAT"))
    pairs = translation_pairs(read_dat(tmp))
    write_dat(tmp, build_translation([(o, vi.get(o, o)) for o, _ in pairs]))
    put(TR + "/TRANSLATION.DAT", open(tmp, "rb").read())
    used = sum(1 for o, _ in pairs if o in vi)

    open(tmp, "wb").write(src.read("MEDIA/TRANSLATIONS/POLISH.DAT"))
    lang = read_dat(tmp)
    lang.props = [(k, t, DISPLAY_NAME if k == H_DISPLAY else v) for k, t, v in lang.props]
    # keep only the UI folder remap (fonts); random names stay English
    lang.children = [c for c in lang.children if c.get(H_FROM) == "MEDIA/UI/"]
    write_dat(tmp, lang)
    put("MEDIA/TRANSLATIONS/POLISH.DAT", open(tmp, "rb").read())
    os.remove(tmp)

    for key in sorted(src.idx):
        if not (key.startswith("MEDIA/UI/") and key.endswith(".FONT") and key.count("/") == 2):
            continue
        name = key.split("/")[-1]
        if TR.upper() + "/UI/" + name not in src.idx:
            continue
        xml = src.read(key).decode("utf-8")
        low = xml.lower()
        for eng, (slot, repl) in FONT_FILES.items():
            if f'filename="{eng}"' in low:
                target = f"media/translations/polish/ui/{slot.lower()}" if slot else repl
                i = low.index(f'filename="{eng}"') + len('filename="')
                xml = xml[:i] + target + xml[i + len(eng):]
                if slot:
                    put(f"{TR}/UI/{slot}", open(os.path.join(ROOT, repl), "rb").read())
        put(f"{TR}/UI/{name}", xml.encode("utf-8"))

    data, n = language_table(src.read("MEDIA/UICONSOLE/LOCALIZATION/PL_PL.LANGUAGE"), vi, "POLISH", "PL_PL")
    put("MEDIA/UICONSOLE/LOCALIZATION/PL_PL.LANGUAGE", data)
    print(f"translations loaded: {len(vi)}; used in TRANSLATION.DAT: {used}/{len(pairs)}; "
          f"controller UI table: {n}")
    print(f"payload: {OUT}")


if __name__ == "__main__":
    main()
