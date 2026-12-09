"""Check a built .MOD: unpack it and compare with the payload, check hashes and
manifest layout, compare file types with the game's DATA.PAK.MAN, and compare
the container structure with real GUTS-built .MOD files given with --sample.

Usage: python3 tools/verify_mod.py dist/TIENG_VIET.MOD [--payload <dir>]
                                   [--sample OTHER.MOD ...]
Exits non-zero on the first failed check. Opens game files read-only.
"""
import argparse, json, os, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tl2mod  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAKS = os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/Torchlight II/"
                          "Torchlight2.app/Contents/Resources/PAKS")


def check(ok, msg):
    print(("ok    " if ok else "FAIL  ") + msg)
    if not ok:
        sys.exit(1)


def layout_problems(man, data):
    """Structural rules every GUTS-built .MOD follows."""
    errs = []
    dirs = man["dirs"]
    if man["root"] != "MEDIA/":
        errs.append("root is %r" % man["root"])
    if not dirs or dirs[0]["path"] != "" or [(r["type"], r["name"]) for r in dirs[0]["records"]] != [(7, "MEDIA/")]:
        errs.append("first dir is not '' -> MEDIA/")
    file_dirs = [d["path"] for d in dirs[1:] if any(r["type"] != 7 for r in d["records"])]
    sub_dirs = [d["path"] for d in dirs[1:] if all(r["type"] == 7 for r in d["records"])]
    if [d["path"] for d in dirs[1:]] != file_dirs + sub_dirs:
        errs.append("dirs holding files and dirs holding folders are interleaved")
    if file_dirs != sorted(file_dirs) or sub_dirs != sorted(sub_dirs):
        errs.append("dirs not sorted")
    max_stored = struct.unpack_from("<I", data, 0)[0]
    for d in dirs:
        for r in d["records"]:
            if r["name"] != r["name"].upper():
                errs.append("lower-case name " + d["path"] + r["name"])
            if r["type"] == 7:
                continue
            if r["offset"] + 8 > len(data):
                errs.append("offset outside data section: " + d["path"] + r["name"])
                continue
            size, csize = struct.unpack_from("<II", data, r["offset"])
            if (csize or size) > max_stored:
                errs.append("block larger than max stored size: " + d["path"] + r["name"])
    return errs


def game_types():
    """Map path -> type code from the game's DATA.PAK.MAN (a PAK patch keeps types)."""
    man = os.path.join(PAKS, "DATA.PAK.MAN")
    if not os.path.exists(man):
        return None, {}
    m = tl2mod.parse_manifest(open(man, "rb").read())
    return man, {d["path"] + r["name"]: r["type"] for d in m["dirs"] for r in d["records"]}


def verify(path, payload, meta_path, samples=()):
    blob = open(path, "rb").read()
    meta, man, data = tl2mod.parse(blob)
    _, files = tl2mod.unpack(blob)
    want = json.load(open(meta_path, encoding="utf-8"))

    check(meta["format"] == 4 and man["version"] == 2, "container format 4, manifest version 2")
    for k in ("title", "description", "guid", "version", "game_version"):
        check(meta[k] == want[k], "header %s = %r" % (k, meta[k]))
    check(meta["header_end"] == meta["data_offset"], "header ends exactly at the data section")
    check(struct.unpack_from("<I", data, 4)[0] == tl2mod.rolling_hash(data), "data-section rolling hash")
    check(man["hash"] == tl2mod.manifest_hash(blob[meta["manifest_offset"]:]), "manifest hash")
    errs = layout_problems(man, data)
    check(not errs, "manifest layout matches GUTS rules" + ("" if not errs else ": " + "; ".join(errs[:5])))

    if payload:
        src = {k.upper(): v for k, v in tl2mod.read_tree(payload).items()}
        check(sorted(files) == sorted(src), "same %d paths as the payload" % len(src))
        diff = [k for k in src if files[k] != src[k]]
        check(not diff, "unpacked bytes identical to the payload" + ("" if not diff else ": " + diff[0]))

    man_path, types = game_types()
    if types:
        types_by_path = {d["path"] + r["name"]: r["type"] for d in man["dirs"] for r in d["records"] if r["type"] != 7}
        overrides = [k for k in types_by_path if k in types]
        bad = [k for k in overrides if types[k] != types_by_path[k]]
        check(not bad, "file types match %s" % os.path.basename(man_path) + ("" if not bad else ": " + bad[0]))
        print("info  %d of %d files replace base-game files; new files: %s"
              % (len(overrides), len(types_by_path), sorted(set(types_by_path) - set(overrides)) or "none"))

    pak = os.path.join(PAKS, "DATA.PAK")
    if os.path.exists(pak):
        with open(pak, "rb") as f:
            stored = struct.unpack("<II", f.read(8))[1]
            ok = stored == tl2mod.rolling_hash_file(f, os.path.getsize(pak))
        check(ok, "rolling-hash algorithm reproduces the header of the game's DATA.PAK")

    for s in samples:
        sb = open(s, "rb").read()
        smeta, sman, sdata = tl2mod.parse(sb)
        same = (smeta["format"], sman["version"], sman["root"]) == (meta["format"], man["version"], man["root"])
        rh = struct.unpack_from("<I", sdata, 4)[0] == tl2mod.rolling_hash(sdata)
        errs = layout_problems(sman, sdata)
        check(same and rh and not errs and smeta["header_end"] == smeta["data_offset"],
              "sample %s: same format/manifest/root, header length, hash and layout rules"
              % os.path.basename(s) + ("" if not errs else ": " + "; ".join(errs[:3])))
    print("all checks passed: %s" % path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mod")
    ap.add_argument("--payload", help="folder the mod was built from; compared byte for byte")
    ap.add_argument("--meta", default=os.path.join(ROOT, "mod", "mod.json"))
    ap.add_argument("--sample", nargs="*", default=[])
    a = ap.parse_args()
    verify(a.mod, a.payload, a.meta, a.sample)


if __name__ == "__main__":
    main()
