"""Reader/writer for Torchlight II .MOD files (no GUTS needed).

A .MOD is a mod-info header, a PAK data section and a manifest (same layout as
DATA.PAK.MAN), concatenated. Layout as read by CMod::initalizeByModFile in the
macOS 1.27 beta binary (and documented by the TL2-RE project for Windows):

  header   u16 format (4), u16 mod version, 4 x u16 game version,
           u32 data offset, u32 manifest offset,
           5 x wstr (title, author, description, website, download url),
           u64 mod GUID, u32 flags, u64 requirements hash,
           u16 required-mod count, per mod: wstr name, u64 guid, u16 version,
           u16 removed-file count, per file: wstr path
  data     u32 largest stored block, u32 rolling hash of the data section,
           then per file: u32 size, u32 stored size (0 = raw), zlib stream
  manifest u16 version (2), u32 hash, wstr root ("MEDIA/"), u32 record count,
           u32 dir count, per dir: wstr path, u32 n, per record:
           u32 crc32, u8 type, wstr name, u32 offset (relative to the data
           section), u32 size, u64 FILETIME. Folders are type-7 records.

wstr = u16 character count + UTF-16LE. The game recomputes the data-section
rolling hash and silently drops a mod whose hash does not match.
"""
import argparse, json, os, struct, sys, time, zlib

FORMAT = 4
MAN_VERSION = 2
FOLDER = 7
# Type codes by extension (GUTS table, plus .LANGUAGE and .SRT = 25 as in the 1.27 DATA.PAK.MAN).
TYPES = {".DAT": 0, ".TEMPLATE": 0, ".LAYOUT": 1, ".MESH": 2, ".SKELETON": 3, ".DDS": 4,
         ".PNG": 5, ".WAV": 6, ".OGG": 6, ".MATERIAL": 8, ".RAW": 9, ".UILAYOUT": 10,
         ".IMAGESET": 11, ".TTF": 12, ".TTC": 12, ".FONT": 13, ".ANIMATION": 16, ".HIE": 17,
         ".SCHEME": 19, ".LOOKNFEEL": 20, ".MPP": 21, ".BIK": 23, ".JPG": 24, ".LANGUAGE": 25,
         ".SRT": 25}
UNKNOWN_TYPE = 18
STORED_TYPES = {24}  # GUTS stores .JPG uncompressed
MAX_COMPRESS = 0x1900000


def _s32(b):
    return b - 256 if b >= 128 else b


def rolling_hash(data):
    """Hash stored at bytes 4..7 of a PAK data section (also DATA.PAK's header)."""
    n = len(data)
    if n <= 8:
        return 0
    divisor = 25 + ((0x29777B41 * n) & 0xFFFFFFFF) % 51
    stride = max(2, n // divisor)
    h = n & 0xFFFFFFFF
    for k in range(8, n, stride):
        h = (_s32(data[k]) + 33 * h) & 0xFFFFFFFF
    return (_s32(data[n - 1]) + 33 * h) & 0xFFFFFFFF


def rolling_hash_file(f, length):
    """rolling_hash() over the first `length` bytes of an open file, by sampling."""
    divisor = 25 + ((0x29777B41 * length) & 0xFFFFFFFF) % 51
    stride = max(2, length // divisor)
    h = length & 0xFFFFFFFF
    for k in list(range(8, length, stride)) + [length - 1]:
        f.seek(k)
        h = (_s32(f.read(1)[0]) + 33 * h) & 0xFFFFFFFF
    return h


def manifest_hash(man):
    """u32 at offset 2 of a manifest. Reproduces DATA.PAK.MAN; the game does not check it."""
    n = len(man)
    stride = 15 + ((0x29777B41 * n) & 0xFFFFFFFF) % 11
    h = 8234
    for k in range(0, n, stride):
        h = (_s32(man[k]) + 33 * h) & 0xFFFFFFFF
    return h


def _ws(s):
    e = s.encode("utf-16-le")
    return struct.pack("<H", len(e) // 2) + e


class _R:
    def __init__(self, d, p=0):
        self.d, self.p = d, p

    def u(self, fmt):
        v = struct.unpack_from("<" + fmt, self.d, self.p)
        self.p += struct.calcsize("<" + fmt)
        return v[0] if len(v) == 1 else v

    def s(self):
        n = self.u("H")
        v = self.d[self.p:self.p + 2 * n].decode("utf-16-le")
        self.p += 2 * n
        return v


def file_type(name):
    return TYPES.get(os.path.splitext(name)[1].upper(), UNKNOWN_TYPE)


def filetime(t):
    return int((t + 11644473600) * 10 ** 7)


def pack(files, meta, mtime=None):
    """files: {"MEDIA/...": bytes}; meta: dict with title, author, description,
    website, download, guid, version, game_version (4 ints). Returns .MOD bytes."""
    ft = filetime(time.time() if mtime is None else mtime)
    norm = {}
    for path, blob in files.items():
        key = path.replace("\\", "/").upper()
        if not key.startswith("MEDIA/") or key.endswith("/"):
            raise ValueError("mod files must live under MEDIA/: " + path)
        if key in norm:
            raise ValueError("duplicate path (case-insensitive): " + path)
        norm[key] = blob

    # Manifest order as written by GUTS: dir "" holding the MEDIA/ folder record,
    # then every dir that holds files (sorted), then every dir that holds
    # sub-folders (sorted). A dir holding both appears in both groups.
    file_dirs, sub_dirs = {}, {}
    for key in norm:
        parts = key.split("/")
        file_dirs.setdefault("/".join(parts[:-1]) + "/", []).append(parts[-1])
        for i in range(1, len(parts) - 1):
            sub_dirs.setdefault("/".join(parts[:i]) + "/", set()).add(parts[i] + "/")

    data = bytearray(8)
    records = [("", [(0, FOLDER, "MEDIA/", 0, 0, 0)])]
    max_stored = 0
    for d in sorted(file_dirs):
        recs = []
        for name in sorted(file_dirs[d]):
            blob = norm[d + name]
            typ = file_type(name)
            off = len(data)
            if typ in STORED_TYPES or len(blob) >= MAX_COMPRESS:
                stored, csize = blob, 0
            else:
                stored = zlib.compress(blob, 6)
                csize = len(stored)
            data += struct.pack("<II", len(blob), csize) + stored
            max_stored = max(max_stored, len(stored))
            recs.append((zlib.crc32(blob) & 0xFFFFFFFF, typ, name, off, len(blob), ft))
        records.append((d, recs))
    for d in sorted(sub_dirs):
        records.append((d, [(0, FOLDER, sub, 0, 0, 0) for sub in sorted(sub_dirs[d])]))
    struct.pack_into("<I", data, 0, max_stored)
    struct.pack_into("<I", data, 4, rolling_hash(data))

    man = bytearray(struct.pack("<HI", MAN_VERSION, 0) + _ws("MEDIA/"))
    man += struct.pack("<II", sum(len(r) for _, r in records), len(records))
    for d, recs in records:
        man += _ws(d) + struct.pack("<I", len(recs))
        for crc, typ, name, off, size, t in recs:
            man += struct.pack("<IB", crc, typ) + _ws(name) + struct.pack("<IIQ", off, size, t)
    struct.pack_into("<I", man, 2, manifest_hash(man))

    strings = b"".join(_ws(meta.get(k, "")) for k in
                       ("title", "author", "description", "website", "download"))
    # guid, flags, requirements hash (0 = no required mods), 0 required mods, 0 removed files
    tail = struct.pack("<qIQHH", int(meta["guid"]), 0, 0, 0, 0)
    head_len = 2 + 2 + 8 + 8 + len(strings) + len(tail)
    data_off, man_off = head_len, head_len + len(data)
    head = struct.pack("<HH4HII", FORMAT, int(meta["version"]), *meta["game_version"],
                       data_off, man_off) + strings + tail
    assert len(head) == data_off
    return bytes(head) + bytes(data) + bytes(man)


def parse(blob):
    """Return (meta, manifest, data_section_bytes) without decompressing files."""
    r = _R(blob)
    fmt, version = r.u("H"), r.u("H")
    if fmt < 4:
        raise ValueError("unsupported .MOD format %d" % fmt)
    game_version = r.u("4H")
    data_off, man_off = r.u("I"), r.u("I")
    meta = {"format": fmt, "version": version, "game_version": list(game_version),
            "data_offset": data_off, "manifest_offset": man_off}
    for k in ("title", "author", "description", "website", "download"):
        meta[k] = r.s()
    meta["guid"], meta["flags"], meta["requirements_hash"] = r.u("q"), r.u("I"), r.u("Q")
    meta["required"] = []
    for _ in range(r.u("H")):
        meta["required"].append({"name": r.s(), "guid": r.u("q"), "version": r.u("H")})
    meta["removed"] = [r.s() for _ in range(r.u("H"))]
    meta["header_end"] = r.p
    if not (r.p <= data_off <= man_off <= len(blob)):
        raise ValueError("bad section offsets")

    return meta, parse_manifest(blob, man_off), blob[data_off:man_off]


def parse_manifest(buf, pos=0):
    """Parse a manifest (inside a .MOD, or a whole DATA.PAK.MAN)."""
    m = _R(buf, pos)
    man = {"version": m.u("H"), "hash": m.u("I"), "root": m.s(), "records": m.u("I"), "dirs": []}
    if man["version"] > MAN_VERSION:
        raise ValueError("unsupported manifest version %d" % man["version"])
    for _ in range(m.u("I")):
        d, recs = m.s(), []
        for _ in range(m.u("I")):
            crc, typ = m.u("I"), m.u("B")
            name = m.s()
            off, size, t = m.u("I"), m.u("I"), m.u("Q")
            recs.append({"crc": crc, "type": typ, "name": name, "offset": off, "size": size, "time": t})
        man["dirs"].append({"path": d, "records": recs})
    if m.p != len(buf):
        raise ValueError("trailing bytes after manifest: %d" % (len(buf) - m.p))
    return man


def unpack(blob):
    """Return (meta, {"MEDIA/...": bytes}). Checks sizes, CRCs and the rolling hash."""
    meta, man, data = parse(blob)
    stored_hash = struct.unpack_from("<I", data, 4)[0]
    meta["rolling_hash_ok"] = stored_hash == rolling_hash(data)
    meta["manifest_hash_ok"] = man["hash"] == manifest_hash(blob[meta["manifest_offset"]:])
    files = {}
    for d in man["dirs"]:
        for rec in d["records"]:
            if rec["type"] == FOLDER:
                continue
            size, csize = struct.unpack_from("<II", data, rec["offset"])
            start = rec["offset"] + 8
            raw = data[start:start + size] if csize == 0 else zlib.decompress(data[start:start + csize])
            if len(raw) != size or size != rec["size"] or (zlib.crc32(raw) & 0xFFFFFFFF) != rec["crc"]:
                raise ValueError("corrupt entry " + d["path"] + rec["name"])
            files[d["path"] + rec["name"]] = raw
    return meta, files


def read_tree(root):
    files = {}
    for dp, _, fn in os.walk(root):
        for f in fn:
            if f.startswith("."):
                continue
            full = os.path.join(dp, f)
            files[os.path.relpath(full, root).replace(os.sep, "/")] = open(full, "rb").read()
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("info", help="print header and manifest summary")
    p.add_argument("mod")
    p = sub.add_parser("unpack", help="extract files into a directory")
    p.add_argument("mod")
    p.add_argument("-o", "--out", required=True)
    a = ap.parse_args()
    blob = open(a.mod, "rb").read()
    meta, files = unpack(blob)
    if a.cmd == "info":
        print(json.dumps(meta, ensure_ascii=False, indent=1))
        for path in sorted(files):
            print("%10d  %s" % (len(files[path]), path))
        return
    for path, raw in files.items():
        dst = os.path.join(a.out, *path.split("/"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(raw)
    print("extracted %d files to %s" % (len(files), a.out), file=sys.stderr)


if __name__ == "__main__":
    main()
