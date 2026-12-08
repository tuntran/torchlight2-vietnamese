"""Tests for tools/tl2mod.py. Run: python3 -m unittest discover -s tests -v

Set TL2_SAMPLE_MODS to a folder of real GUTS-built .MOD files to also check
that re-packing their contents reproduces GUTS's manifest tree.
"""
import glob, os, struct, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import tl2mod  # noqa: E402

META = {"title": "Tiếng Việt", "author": "a", "description": "mô tả", "website": "", "download": "",
        "guid": 3063284591369478807, "version": 3, "game_version": [1, 25, 9, 5]}


def tree(man):
    return [(d["path"], [(r["type"], r["name"]) for r in d["records"]]) for d in man["dirs"]]


class RoundTrip(unittest.TestCase):
    def test_pack_unpack_identical(self):
        files = {"MEDIA/TRANSLATIONS/POLISH.DAT": b"x" * 100,
                 "MEDIA/TRANSLATIONS/POLISH/UI/ARIAL.FONT": "<Font/> đ".encode(),
                 "MEDIA/UI/IMG.JPG": bytes(range(256)),
                 "MEDIA/UICONSOLE/LOCALIZATION/PL_PL.LANGUAGE": b"\0" * 10}
        blob = tl2mod.pack(files, META, mtime=0)
        meta, out = tl2mod.unpack(blob)
        self.assertEqual(out, files)
        self.assertTrue(meta["rolling_hash_ok"] and meta["manifest_hash_ok"])
        for k in ("title", "description", "guid", "version", "game_version"):
            self.assertEqual(meta[k], META[k])
        _, man, data = tl2mod.parse(blob)
        types = {d["path"] + r["name"]: r["type"] for d in man["dirs"] for r in d["records"]}
        self.assertEqual(types["MEDIA/UICONSOLE/LOCALIZATION/PL_PL.LANGUAGE"], 25)
        self.assertEqual(types["MEDIA/TRANSLATIONS/POLISH/UI/ARIAL.FONT"], 13)
        jpg = [r for d in man["dirs"] for r in d["records"] if r["name"] == "IMG.JPG"][0]
        self.assertEqual(struct.unpack_from("<I", data, jpg["offset"] + 4)[0], 0, "JPG stored raw")

    def test_lowercase_paths_are_uppercased(self):
        _, out = tl2mod.unpack(tl2mod.pack({"media/ui/a.ttf": b"1"}, META))
        self.assertEqual(list(out), ["MEDIA/UI/A.TTF"])

    def test_rejects_paths_outside_media(self):
        with self.assertRaises(ValueError):
            tl2mod.pack({"OTHER/A.DAT": b""}, META)

    def test_corruption_detected(self):
        blob = bytearray(tl2mod.pack({"MEDIA/A.DAT": b"hello" * 50}, META))
        meta, _, _ = tl2mod.parse(bytes(blob))
        blob[meta["data_offset"] + 20] ^= 0xFF
        with self.assertRaises(Exception):
            tl2mod.unpack(bytes(blob))


@unittest.skipUnless(os.environ.get("TL2_SAMPLE_MODS"), "TL2_SAMPLE_MODS not set")
class RealMods(unittest.TestCase):
    def test_repack_matches_guts_tree(self):
        paths = glob.glob(os.path.join(os.environ["TL2_SAMPLE_MODS"], "*.[mM][oO][dD]"))
        self.assertTrue(paths)
        for p in paths:
            with open(p, "rb") as f:
                blob = f.read()
            meta, files = tl2mod.unpack(blob)
            self.assertTrue(meta["rolling_hash_ok"], p)
            _, guts_man, _ = tl2mod.parse(blob)
            names = [d["path"] + r["name"] for d in guts_man["dirs"] for r in d["records"] if r["type"] != 7]
            if len(names) != len(set(names)):
                continue  # GUTS sometimes lists a file twice; nothing to compare
            _, ours, _ = tl2mod.parse(tl2mod.pack(files, meta))
            sort = lambda t: [(d, sorted(r)) for d, r in t]  # noqa: E731
            self.assertEqual(sort(tree(ours)), sort(tree(guts_man)), p)


if __name__ == "__main__":
    unittest.main()
