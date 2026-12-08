"""Pack the built Vietnamese payload (files keyed by their DATA.PAK path) into a .MOD.

Usage: python3 tools/build_mod.py [--payload build/payload] [--out dist]
Metadata (title, stable GUID, version) comes from mod/mod.json. Keep the GUID
fixed: characters remember the GUID of every mod they were played with. Raise
"version" for each release; never lower it.
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tl2mod  # noqa: E402
import verify_mod  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--payload", default=os.path.join(ROOT, "build", "payload"))
    ap.add_argument("--meta", default=os.path.join(ROOT, "mod", "mod.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "dist"))
    a = ap.parse_args()
    if not os.path.isdir(os.path.join(a.payload, "MEDIA")):
        sys.exit("payload not found: %s (expected a MEDIA/ folder inside)" % a.payload)
    meta = json.load(open(a.meta, encoding="utf-8"))
    files = tl2mod.read_tree(a.payload)
    blob = tl2mod.pack(files, meta)
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, meta["file"])
    open(path, "wb").write(blob)
    print("wrote %s (%d bytes, %d files)" % (path, len(blob), len(files)))
    verify_mod.verify(path, a.payload, a.meta)


if __name__ == "__main__":
    main()
