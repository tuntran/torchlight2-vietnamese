"""Torchlight II PAK/MAN reader.

MAN layout: u16 version, u32 unknown, str basepath, u32 total_files, u32 n_folders,
then per folder: str path, u32 n_entries, entries of
(u32 crc, u8 type, str name, u32 offset, u32 size, u64 timestamp).
Strings are u16 length + UTF-16LE chars.
PAK entry at offset: u32 decompressed size, u32 compressed size, zlib data
(compressed size 0 means stored raw).
"""
import argparse, fnmatch, os, struct, sys, zlib


class Reader:
    def __init__(self, data):
        self.d, self.p = data, 0

    def u(self, fmt):
        v = struct.unpack_from("<" + fmt, self.d, self.p)
        self.p += struct.calcsize(fmt)
        return v[0]

    def s(self):
        n = self.u("H")
        v = self.d[self.p:self.p + 2 * n].decode("utf-16-le")
        self.p += 2 * n
        return v


def read_man(path):
    r = Reader(open(path, "rb").read())
    version = r.u("H")
    r.u("I")
    base = r.s()
    total = r.u("I")
    nfolders = r.u("I")
    entries = []
    for _ in range(nfolders):
        folder = r.s()
        for _ in range(r.u("I")):
            crc, typ, name = r.u("I"), r.u("B"), r.s()
            off, size, ts = r.u("I"), r.u("I"), r.u("Q")
            if name:
                entries.append((folder + name, typ, off, size, crc))
    return entries


def read_entry(pak, off, size):
    pak.seek(off)
    dsize, csize = struct.unpack("<II", pak.read(8))
    if csize == 0:
        return pak.read(dsize)
    return zlib.decompress(pak.read(csize))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pak")
    ap.add_argument("cmd", choices=["list", "extract"])
    ap.add_argument("patterns", nargs="*", default=["*"])
    ap.add_argument("-o", "--out", default="extracted")
    a = ap.parse_args()
    entries = read_man(a.pak + ".MAN")
    sel = [e for e in entries if any(fnmatch.fnmatch(e[0].upper(), p.upper()) for p in a.patterns)]
    if a.cmd == "list":
        for name, typ, off, size, crc in sel:
            print(f"{size:10d} {typ:3d} {name}")
        return
    with open(a.pak, "rb") as pak:
        for name, typ, off, size, crc in sel:
            if name.endswith("/"):
                continue
            dst = os.path.join(a.out, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as f:
                f.write(read_entry(pak, off, size))
    print(f"extracted {len(sel)} entries", file=sys.stderr)


if __name__ == "__main__":
    main()
