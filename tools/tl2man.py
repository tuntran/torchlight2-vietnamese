"""Lossless reader/writer for Torchlight II DATA.PAK.MAN index files."""
import struct


def _s(d, p):
    n = struct.unpack_from("<H", d, p)[0]
    return d[p + 2:p + 2 + 2 * n].decode("utf-16-le"), p + 2 + 2 * n


def _ws(s):
    e = s.encode("utf-16-le")
    return struct.pack("<H", len(e) // 2) + e


def read(path):
    d = open(path, "rb").read()
    version, unk = struct.unpack_from("<HI", d, 0)
    base, p = _s(d, 6)
    total, nfolders = struct.unpack_from("<II", d, p)
    p += 8
    folders = []
    for _ in range(nfolders):
        fpath, p = _s(d, p)
        n = struct.unpack_from("<I", d, p)[0]
        p += 4
        entries = []
        for _ in range(n):
            crc, typ = struct.unpack_from("<IB", d, p)
            name, p = _s(d, p + 5)
            off, size, ts = struct.unpack_from("<IIQ", d, p)
            p += 16
            entries.append([crc, typ, name, off, size, ts])
        folders.append((fpath, entries))
    if p != len(d):
        raise ValueError(f"trailing bytes in MAN: {len(d) - p}")
    return {"version": version, "unk": unk, "base": base, "total": total, "folders": folders}


def write(path, man):
    out = bytearray(struct.pack("<HI", man["version"], man["unk"]))
    out += _ws(man["base"])
    out += struct.pack("<II", man["total"], len(man["folders"]))
    for fpath, entries in man["folders"]:
        out += _ws(fpath) + struct.pack("<I", len(entries))
        for crc, typ, name, off, size, ts in entries:
            out += struct.pack("<IB", crc, typ) + _ws(name) + struct.pack("<IIQ", off, size, ts)
    open(path, "wb").write(out)


def index(man):
    """Map upper-case full path -> entry list (mutable)."""
    return {(f + e[2]).upper(): e for f, es in man["folders"] for e in es}
