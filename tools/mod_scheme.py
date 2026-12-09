"""Add or remove a mod GUID in ModLauncher's selection file (modlauncher.sch).

The file lives in the game's app-data folder (SDL pref path "Runic Games/Torchlight 2")
and is read by ModLauncher at start-up to pre-tick mods; the launcher rewrites it
from its check boxes when "Play with mods" is pressed. Format (UTF-16LE with BOM,
like local_settings.txt):
  [MODS]
  \t<INTEGER64>MODGUID:<guid>
  [/MODS]
Other mods already in the file are kept, in order.

Usage: python3 tools/mod_scheme.py add|remove <modlauncher.sch> <guid>
"""
import os, re, sys

KEY = "<INTEGER64>MODGUID:"


def read_guids(path):
    if not os.path.exists(path):
        return []
    raw = open(path, "rb").read()
    text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
    return [int(m) for m in re.findall(re.escape(KEY) + r"\s*(-?\d+)", text)]


def write_guids(path, guids):
    body = "[MODS]\n" + "".join("\t%s%d\n" % (KEY, g) for g in guids) + "[/MODS]\n"
    with open(path, "wb") as f:
        f.write(b"\xff\xfe" + body.encode("utf-16-le"))


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("add", "remove"):
        sys.exit(__doc__.strip().splitlines()[-1])
    cmd, path, guid = sys.argv[1], sys.argv[2], int(sys.argv[3])
    guids = [g for g in read_guids(path) if g != guid]
    if cmd == "add":
        guids.append(guid)
    write_guids(path, guids)
    print("%s: %d mod(s) selected" % (path, len(guids)))


if __name__ == "__main__":
    main()
