"""Torchlight II binary DAT (v2) reader/writer, focused on TRANSLATION.DAT.

Layout: u32 version(2), u32 nstrings, nstrings x (u32 id, u16 len, UTF-16LE),
then a block tree (names and keys are u32 hashes, not table ids): u32 name_hash, u32 nprops, props (u32 key_id, u32 type, value),
u32 nchildren, children...
Property value sizes by type: 1 int, 2 float, 4 uint, 5 string id, 6 bool,
8 translatable string id -> 4 bytes; 3 double, 7 int64 -> 8 bytes.
"""
import struct

EIGHT_BYTE_TYPES = {3, 7}


class Block:
    def __init__(self, name, props=None, children=None):
        self.name = name          # u32 hash of the block name
        self.props = props or []  # list of (key hash, type int, value)
        self.children = children or []

    def get(self, key):
        for k, t, v in self.props:
            if k == key:
                return v
        return None


def read_dat(path):
    d = open(path, "rb").read()
    p = 0

    def u(fmt):
        nonlocal p
        v = struct.unpack_from("<" + fmt, d, p)
        p += struct.calcsize(fmt)
        return v[0]

    version = u("I")
    if version != 2:
        raise ValueError(f"unsupported DAT version {version}")
    strings = {}
    for _ in range(u("I")):
        sid, n = u("I"), u("H")
        strings[sid] = d[p:p + 2 * n].decode("utf-16-le")
        p += 2 * n

    def block():
        name = u("I")
        props = []
        for _ in range(u("I")):
            key, typ = u("I"), u("I")
            if typ in EIGHT_BYTE_TYPES:
                raw = u("q" if typ == 7 else "d")
            else:
                raw = u("I")
            props.append((key, typ, strings[raw] if typ in (5, 8) else raw))
        children = [block() for _ in range(u("I"))]
        return Block(name, props, children)

    return block()


def write_dat(path, root):
    table, order = {}, []

    def sid(s):
        if s not in table:
            table[s] = len(order) + 1
            order.append(s)
        return table[s]

    body = bytearray()

    def block(b):
        body.extend(struct.pack("<II", b.name, len(b.props)))
        for key, typ, val in b.props:
            body.extend(struct.pack("<II", key, typ))
            if typ in (5, 8):
                body.extend(struct.pack("<I", sid(val)))
            elif typ == 7:
                body.extend(struct.pack("<q", val))
            elif typ == 3:
                body.extend(struct.pack("<d", val))
            else:
                body.extend(struct.pack("<I", val))
        body.extend(struct.pack("<I", len(b.children)))
        for c in b.children:
            block(c)

    block(root)
    out = bytearray(struct.pack("<II", 2, len(order)))
    for s in order:
        enc = s.encode("utf-16-le")
        out.extend(struct.pack("<IH", table[s], len(enc) // 2))
        out.extend(enc)
    out.extend(body)
    open(path, "wb").write(out)


# Hashes of the field names used by TRANSLATION.DAT.
H_TRANSLATION = 0x58E12ECA  # block name and the TRANSLATION property
H_ORIGINAL = 0x1655BA00
H_ROOT = 0x6C25D918


def translation_pairs(root):
    return [(c.get(H_ORIGINAL), c.get(H_TRANSLATION)) for c in root.children]


def build_translation(pairs):
    """pairs: iterable of (original, translation) -> root Block."""
    kids = [Block(H_TRANSLATION, [(H_ORIGINAL, 5, o), (H_TRANSLATION, 5, t)]) for o, t in pairs]
    return Block(H_ROOT, [], kids)
