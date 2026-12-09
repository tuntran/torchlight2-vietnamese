"""Build the Vietnamese payload (files keyed by their DATA.PAK path) into build/payload.

"Tiếng Việt" is a language of its own: the game lists every MEDIA/TRANSLATIONS/*.DAT
descriptor (CLanguages::reload), so the pack adds new files and leaves all shipped
languages untouched:
  MEDIA/TRANSLATIONS/VIETNAMESE.DAT                 descriptor: name, id, TRANSLATION path, MEDIA/UI/ remap
  MEDIA/TRANSLATIONS/VIETNAMESE/TRANSLATION.DAT     ORIGINAL -> Vietnamese, or English when untranslated
  MEDIA/TRANSLATIONS/VIETNAMESE/UI/...              fonts with Vietnamese glyphs and the CEGUI scheme
The UI folder mirrors the Polish one (its own Arial/HUD scheme), with paths pointing at
VIETNAMESE and the title/heading fonts replaced. The controller UI tables
(MEDIA/UICONSOLE/LOCALIZATION/*.LANGUAGE) are chosen by a fixed name table in the
executable, so a new language cannot get one; that UI stays English. Story-movie subtitles
are picked through the same table (an unknown language falls back to EN_US), so the
Vietnamese subtitles replace MEDIA/UICONSOLE/STORYSUBTITLES/EN_US/*.SRT.
Source data is read from DATA.PAK through the original (backed-up) MAN.
"""
import csv, glob, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(__file__))
import tl2pak  # noqa: E402
from tl2dat import build_translation, read_dat, translation_pairs, write_dat  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/Torchlight II/"
                          "Torchlight2.app/Contents/Resources/PAKS/DATA.PAK")
OUT = os.path.join(ROOT, "build", "payload")
LANG = "VIETNAMESE"
TR = "MEDIA/TRANSLATIONS/" + LANG
TEMPLATE = "MEDIA/TRANSLATIONS/POLISH"      # language whose descriptor and UI folder are copied
DISPLAY_NAME = "Tiếng Việt"
LANG_ID = 11                                # shipped languages use 1..10
H_DISPLAY = 2200927350
H_NAME = 6688229
H_ID = 356
H_FILE = 3968304087
H_FROM = 374716928
H_TO = 583207167
SUBTITLES = "MEDIA/UICONSOLE/STORYSUBTITLES/EN_US"
TEXT_EXT = (".FONT", ".SCHEME", ".LOOKNFEEL", ".IMAGESET")

# English .FONT definition -> replacement font file inside the Vietnamese UI folder, or a
# Vietnamese-capable font the game already ships (slot None). Every replacement is under the
# SIL Open Font License; the game's own TTFs (Arial, Andale Mono, ...) are never copied.
FONT_FILES = {
    "media/ui/slingbold.ttf": ("BITTER-BOLD.TTF", "fonts/Bitter-Bold.ttf"),
    "media/ui/andrewbecker-heavy.ttf": ("ALEGREYASC-EXTRABOLD.TTF", "fonts/AlegreyaSC-ExtraBold.ttf"),
    "media/ui/huge.ttf": ("ALEGREYASC-EXTRABOLD.TTF", "fonts/AlegreyaSC-ExtraBold.ttf"),
    "media/ui/arial.ttf": ("ARIMO-REGULAR.TTF", "fonts/Arimo-Regular.ttf"),
    "media/ui/andale mono.ttf": ("JETBRAINSMONO-REGULAR.TTF", "fonts/JetBrainsMono-Regular.ttf"),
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


def retarget(text):
    return re.sub(re.escape(TEMPLATE), TR, text, flags=re.I)


def main():
    pak = sys.argv[1] if len(sys.argv) > 1 else GAME
    shutil.rmtree(OUT, ignore_errors=True)
    vi = load_translations()
    src = Pak(pak)
    tmp = os.path.join(ROOT, "build", "tmp.dat")
    os.makedirs(os.path.dirname(tmp), exist_ok=True)

    open(tmp, "wb").write(src.read(TEMPLATE + "/TRANSLATION.DAT"))
    pairs = translation_pairs(read_dat(tmp))
    write_dat(tmp, build_translation([(o, vi.get(o, o)) for o, _ in pairs]))
    put(TR + "/TRANSLATION.DAT", open(tmp, "rb").read())
    used = sum(1 for o, _ in pairs if o in vi)

    open(tmp, "wb").write(src.read(TEMPLATE + ".DAT"))
    lang = read_dat(tmp)
    values = {H_DISPLAY: DISPLAY_NAME, H_NAME: LANG, H_ID: LANG_ID, H_FILE: TR + "/TRANSLATION.dat"}
    lang.props = [(k, t, values.get(k, v)) for k, t, v in lang.props]
    # keep only the UI folder remap (fonts); random names stay English
    lang.children = [c for c in lang.children if c.get(H_FROM) == "MEDIA/UI/"]
    for c in lang.children:
        c.props = [(k, t, TR + "/UI/" if k == H_TO else v) for k, t, v in c.props]
    write_dat(tmp, lang)
    put(TR + ".DAT", open(tmp, "rb").read())
    os.remove(tmp)

    # mirror the template UI folder (HUD scheme), pointing its paths at our folder; its TTFs
    # are the game's own fonts without Vietnamese glyphs and are replaced below
    for key in sorted(src.idx):
        if key.startswith(TEMPLATE + "/UI/") and not key.endswith(("/", ".TTF")):
            data = src.read(key)
            if key.endswith(TEXT_EXT):
                data = retarget(data.decode("utf-8")).encode("utf-8")
            put(TR + key[len(TEMPLATE):], data)

    # English font definitions, with the title/heading fonts swapped for Vietnamese-capable ones
    for key in sorted(src.idx):
        if not (key.startswith("MEDIA/UI/") and key.endswith(".FONT") and key.count("/") == 2):
            continue
        name = key.split("/")[-1]
        if TEMPLATE + "/UI/" + name not in src.idx:
            continue
        xml = src.read(key).decode("utf-8")
        low = xml.lower()
        for eng, (slot, repl) in FONT_FILES.items():
            if f'filename="{eng}"' in low:
                target = f"{TR.lower()}/ui/{slot.lower()}" if slot else repl
                i = low.index(f'filename="{eng}"') + len('filename="')
                xml = xml[:i] + target + xml[i + len(eng):]
                if slot:
                    put(f"{TR}/UI/{slot}", open(os.path.join(ROOT, repl), "rb").read())
        if re.search(r'filename="media/ui/', xml, re.I):
            sys.exit(f"{name} still points at a game font in MEDIA/UI/; add it to FONT_FILES")
        put(f"{TR}/UI/{name}", xml.encode("utf-8"))

    for path in sorted(glob.glob(os.path.join(ROOT, "translations", "vi", "subtitles", "*.SRT"))):
        name = os.path.basename(path).upper()
        if f"{SUBTITLES}/{name}" not in src.idx:
            sys.exit(f"no story subtitle {SUBTITLES}/{name} in DATA.PAK")
        put(f"{SUBTITLES}/{name}", open(path, "rb").read())

    print(f"translations loaded: {len(vi)}; used in TRANSLATION.DAT: {used}/{len(pairs)}")
    print(f"payload: {OUT}")


if __name__ == "__main__":
    main()
