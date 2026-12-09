"""Torchlight II "legacy" PAK checksum, as checked by the game at startup.

Reverse-engineered from validatePak / ComputeLegacyPakChecksum: hash = len,
then for sampled bytes b (signed char) hash = hash*33 + b (uint32), sampling
offsets 8, 8+step, ... while more than `step` bytes remain, plus the last byte.
The PAK header is: u32 unknown, u32 checksum of the whole file.
"""
import os, struct


def checksum(f, length, base=0):
    if length < 8:
        raise ValueError("too short")
    m = (((length & 0xFFFFFFFF) * 0x29777B41 + (length >> 32)) & 0xFFFFFFFF) % 51 + 25
    step = length // m
    if step < 3:
        step = 2
    h = length & 0xFFFFFFFF

    def byte(off):
        f.seek(base + off)
        b = f.read(1)[0]
        return b - 256 if b >= 128 else b

    if length >= 9:
        i = 8
        while True:
            h = (h * 33 + byte(i)) & 0xFFFFFFFF
            if length - i <= step:
                break
            i += step
            if i >= length:
                break
    return (h * 33 + byte(length - 1)) & 0xFFFFFFFF


def update_header(path):
    with open(path, "r+b") as f:
        value = checksum(f, os.path.getsize(path))
        f.seek(4)
        f.write(struct.pack("<I", value))
    return value


if __name__ == "__main__":
    import sys
    with open(sys.argv[1], "rb") as f:
        hdr = struct.unpack("<II", f.read(8))
        print("header", hdr, "computed", checksum(f, os.path.getsize(sys.argv[1])))
