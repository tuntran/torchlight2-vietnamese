"""Install/uninstall a payload into Torchlight II DATA.PAK without rewriting it.

install: payload files are zlib-compressed and appended to the end of DATA.PAK;
files already listed in DATA.PAK.MAN are re-pointed (offset, size, crc), new files
get new entries (and folders) in the MAN, and the PAK header checksum (verified by
the game at startup) is recomputed. Before the
first install the original MAN is copied to backup/ and the original PAK size,
header and SHA-256 are recorded, so uninstall can truncate the PAK, restore its
header and restore the MAN byte-for-byte.
"""
import argparse, hashlib, json, os, shutil, struct, sys, zlib

sys.path.insert(0, os.path.dirname(__file__))
import pakchecksum  # noqa: E402
import tl2man  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKUP = os.path.join(ROOT, "backup")
STATE = os.path.join(BACKUP, "pak_state.json")
DEFAULT_GAME = os.path.expanduser(
    "~/Library/Application Support/Steam/steamapps/common/Torchlight II/"
    "Torchlight2.app/Contents/Resources/PAKS")


def sha256(path, limit=None):
    h = hashlib.sha256()
    left = os.path.getsize(path) if limit is None else limit
    with open(path, "rb") as f:
        while left > 0:
            b = f.read(min(1 << 20, left))
            if not b:
                break
            h.update(b)
            left -= len(b)
    return h.hexdigest()


def ensure_backup(pak, man):
    os.makedirs(BACKUP, exist_ok=True)
    if os.path.exists(STATE):
        return json.load(open(STATE))
    print("first install: backing up DATA.PAK.MAN and hashing DATA.PAK ...")
    shutil.copy2(man, os.path.join(BACKUP, "DATA.PAK.MAN.orig"))
    with open(pak, "rb") as f:
        header = f.read(8).hex()
    state = {"pak_size": os.path.getsize(pak), "pak_header": header,
             "pak_sha256": sha256(pak), "man_sha256": sha256(man)}
    json.dump(state, open(STATE, "w"), indent=2)
    return state


def restore(pak, man, state):
    size = os.path.getsize(pak)
    if size < state["pak_size"]:
        sys.exit("DATA.PAK is smaller than the recorded original; refusing (verify files in Steam).")
    with open(pak, "r+b") as f:
        if size > state["pak_size"]:
            f.truncate(state["pak_size"])
        f.write(bytes.fromhex(state["pak_header"]))
    shutil.copy2(os.path.join(BACKUP, "DATA.PAK.MAN.orig"), man)


def check_original(pak, man, state):
    """After restore, both files must match the recorded originals."""
    if sha256(man) != state["man_sha256"]:
        sys.exit("DATA.PAK.MAN does not match the backup; the game may have been updated. "
                 "Verify game files in Steam, then delete backup/pak_state.json and retry.")
    if sha256(pak) != state["pak_sha256"]:
        sys.exit("DATA.PAK does not match the recorded original; the game may have been updated. "
                 "Verify game files in Steam, then delete backup/pak_state.json and retry.")


DIR_TYPE = 7


def add_entry(m, idx, key):
    """Create a MAN entry (and any missing folders) for a file new to the PAK."""
    folders = {f.upper(): es for f, es in m["folders"]}
    types = {}
    for f, es in m["folders"]:
        for e in es:
            if e[1] != DIR_TYPE:
                types.setdefault(os.path.splitext(e[2])[1].upper(), (e[1], e[5]))
    ext = os.path.splitext(key)[1].upper()
    if ext not in types:
        sys.exit(f"no known MAN file type for extension {ext!r} ({key})")
    parts = key.split("/")
    for depth in range(1, len(parts)):
        folder = "/".join(parts[:depth]) + "/"
        if folder.upper() in folders:
            continue
        parent = "/".join(parts[:depth - 1]) + "/"
        siblings = folders[parent.upper()]
        ts = max((e[5] for e in siblings), default=types[ext][1])
        siblings.append([0, DIR_TYPE, parts[depth - 1] + "/", 0, 96, ts])
        pos = max(i for i, (f, _) in enumerate(m["folders"]) if f.upper().startswith(parent.upper())) + 1
        m["folders"].insert(pos, (folder, []))
        folders[folder.upper()] = m["folders"][pos][1]
    typ, ts = types[ext]
    entry = [0, typ, parts[-1], 0, 0, ts]
    siblings = folders[("/".join(parts[:-1]) + "/").upper()]
    # files are listed before sub-folders, as in the shipped MAN
    pos = next((i for i, e in enumerate(siblings) if e[1] == DIR_TYPE), len(siblings))
    siblings.insert(pos, entry)
    m["total"] = sum(len(es) for _, es in m["folders"])
    idx[key] = entry


def install(game, payload):
    pak, man = os.path.join(game, "DATA.PAK"), os.path.join(game, "DATA.PAK.MAN")
    state = ensure_backup(pak, man)
    restore(pak, man, state)
    check_original(pak, man, state)
    m = tl2man.read(man)
    idx = tl2man.index(m)
    files = []
    n_old = 0
    for dp, _, fn in os.walk(payload):
        for f in fn:
            full = os.path.join(dp, f)
            key = os.path.relpath(full, payload).replace(os.sep, "/").upper()
            if key in idx:
                n_old += 1
            else:
                add_entry(m, idx, key)
            files.append((key, full))
    with open(pak, "r+b") as f:
        f.seek(0, 2)
        for key, full in sorted(files):
            data = open(full, "rb").read()
            comp = zlib.compress(data, 9)
            off = f.tell()
            f.write(struct.pack("<II", len(data), len(comp)) + comp)
            e = idx[key]
            e[0], e[3], e[4] = zlib.crc32(data) & 0xFFFFFFFF, off, len(data)
    pakchecksum.update_header(pak)
    tl2man.write(man, m)
    print(f"installed {len(files)} files into DATA.PAK ({len(files) - n_old} new entries)")


def uninstall(game):
    pak, man = os.path.join(game, "DATA.PAK"), os.path.join(game, "DATA.PAK.MAN")
    if not os.path.exists(STATE):
        sys.exit("nothing to uninstall (no backup/pak_state.json)")
    state = json.load(open(STATE))
    restore(pak, man, state)
    check_original(pak, man, state)
    print("restored original DATA.PAK and DATA.PAK.MAN (verified by SHA-256)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["install", "uninstall"])
    ap.add_argument("--game", default=DEFAULT_GAME, help="folder containing DATA.PAK")
    ap.add_argument("--payload", default=os.path.join(ROOT, "build", "payload"))
    a = ap.parse_args()
    install(a.game, a.payload) if a.cmd == "install" else uninstall(a.game)


if __name__ == "__main__":
    main()
