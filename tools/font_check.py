"""Check Vietnamese glyph coverage of TTF/OTF fonts."""
import sys
from fontTools.ttLib import TTFont

LOWER = ("aàáạảãâầấậẩẫăằắặẳẵ eèéẹẻẽêềếệểễ iìíịỉĩ oòóọỏõôồốộổỗơờớợởỡ "
         "uùúụủũưừứựửữ yỳýỵỷỹ đ")
CHARS = sorted(set(LOWER.replace(" ", "") + LOWER.replace(" ", "").upper()))


def check(path):
    font = TTFont(path, fontNumber=0, lazy=True)
    cmap = font.getBestCmap() or {}
    missing = [c for c in CHARS if ord(c) not in cmap]
    name = font["name"].getDebugName(4) or path
    return name, missing


if __name__ == "__main__":
    print(f"total chars checked: {len(CHARS)}")
    for p in sys.argv[1:]:
        name, missing = check(p)
        status = "PASS" if not missing else f"FAIL ({len(missing)} missing)"
        print(f"{status:22s} {p.split('/')[-1]:36s} {name} {''.join(missing[:20])}")
