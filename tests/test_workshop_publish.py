"""Tests for tools/workshop_publish.py that need no Steam client.

Run: python3 -m unittest discover -s tests -v
"""
import ctypes, json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import workshop_publish as wp  # noqa: E402


class Layout(unittest.TestCase):
    def test_callback_structs_match_macos_steam_headers(self):
        # Steam packs callback structs to 4 bytes on macOS/Linux.
        self.assertEqual(ctypes.sizeof(wp.CallCompleted), 16)
        self.assertEqual(ctypes.sizeof(wp.PublishResult), 16)
        self.assertEqual(wp.PublishResult.file_id.offset, 4)
        self.assertEqual(wp.PublishResult.needs_legal.offset, 12)


class Config(unittest.TestCase):
    def test_remote_names_follow_guts_layout(self):
        cfg = wp.load_config()
        mod_file = json.load(open(os.path.join(ROOT, "mod", "mod.json"), encoding="utf-8"))["file"]
        self.assertEqual(cfg["remote_file"], "mods/%s/%s" % (cfg["remote_dir"], mod_file))
        self.assertTrue(cfg["remote_preview"].startswith("mods/%s/" % cfg["remote_dir"]))
        self.assertEqual(int(cfg["visibility"]), 2, "new items must start private")
        self.assertLessEqual(os.path.getsize(cfg["preview_path"]), wp.MAX_PREVIEW)
        self.assertTrue(cfg["description"])


if __name__ == "__main__":
    unittest.main()
