"""Publish or update the .MOD on the Torchlight II Steam Workshop from macOS, without GUTS.

Usage: python3 tools/workshop_publish.py check
       python3 tools/workshop_publish.py publish [--note "change note"]
       python3 tools/workshop_publish.py visibility public|friends|private

Why not `steamcmd +workshop_build_item`: that creates an ISteamUGC item (a folder,
no file name, no file URL). The Torchlight II ModLauncher only reads legacy
ISteamRemoteStorage items: CSplashDialog::OnGetUserSubscribedFileDetails builds the
target path from the item's m_pchFileName under the app-data folder and calls
UGCDownload(m_hFile). GUTS items look like that (filename "mods/<dir>/<file>.mod").
So this tool does what GUTS does, through the game's own libsteam_api.dylib:
FileWrite the .MOD and preview into Steam Cloud, then PublishWorkshopFile (first
time) or CreatePublishedFileUpdateRequest + CommitPublishedFileUpdate (later).

It uses the Steam client that is already running and logged in; it never asks for
a password. Settings live in workshop/item.json; the description in
workshop/description.txt. New items are created with the visibility from item.json
(2 = private). Updates do not change visibility, so a choice made on the web stays;
the `visibility` command changes it (UpdatePublishedFileVisibility + commit) and records
the new value in item.json.
"""
import argparse, ctypes, json, os, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_ID = 200710
DEFAULT_LIB = os.path.expanduser(
    "~/Library/Application Support/Steam/steamapps/common/Torchlight II/"
    "Torchlight2.app/Contents/Frameworks/libsteam_api.dylib")
K_SteamAPICallCompleted = 703
K_RemoteStoragePublishFileResult = 1309
K_RemoteStorageUpdatePublishedFileResult = 1316
UPDATE_HANDLE_INVALID = 0xFFFFFFFFFFFFFFFF
MAX_PREVIEW = 1024 * 1024
VISIBILITY = {"public": 0, "friends": 1, "private": 2}  # ERemoteStoragePublishedFileVisibility
RESULT_NAMES = {1: "OK", 2: "Fail", 3: "NoConnection", 5: "InvalidPassword", 6: "LoggedInElsewhere",
                8: "InvalidParam", 9: "FileNotFound", 15: "AccessDenied", 16: "Timeout",
                21: "NotLoggedOn", 25: "LimitExceeded", 26: "Revoked", 41: "ServiceUnavailable"}


class CallbackMsg(ctypes.Structure):
    _fields_ = [("user", ctypes.c_int32), ("callback", ctypes.c_int32),
                ("param", ctypes.c_void_p), ("size", ctypes.c_int32)]


class CallCompleted(ctypes.Structure):  # SteamAPICallCompleted_t (pack 4 on macOS)
    _pack_ = 4
    _fields_ = [("call", ctypes.c_uint64), ("callback", ctypes.c_int32), ("size", ctypes.c_uint32)]


class PublishResult(ctypes.Structure):  # RemoteStorage{Publish,UpdatePublished}FileResult_t
    _pack_ = 4
    _fields_ = [("result", ctypes.c_int32), ("file_id", ctypes.c_uint64), ("needs_legal", ctypes.c_bool)]


class StringArray(ctypes.Structure):  # SteamParamStringArray_t
    _fields_ = [("strings", ctypes.POINTER(ctypes.c_char_p)), ("count", ctypes.c_int32)]


def load_config():
    path = os.path.join(ROOT, "workshop", "item.json")
    cfg = json.load(open(path, encoding="utf-8"))
    cfg["_path"] = path
    cfg["description"] = open(os.path.join(ROOT, "workshop", "description.txt"), encoding="utf-8").read().strip()
    meta = json.load(open(os.path.join(ROOT, "mod", "mod.json"), encoding="utf-8"))
    cfg["mod_path"] = os.path.join(ROOT, "dist", meta["file"])
    cfg["remote_file"] = "mods/%s/%s" % (cfg["remote_dir"], meta["file"])
    cfg["remote_preview"] = "mods/%s/%s" % (cfg["remote_dir"], os.path.basename(cfg["preview"]))
    cfg["preview_path"] = os.path.join(ROOT, cfg["preview"])
    return cfg


def check_files(cfg):
    for p in (cfg["mod_path"], cfg["preview_path"]):
        if not os.path.isfile(p):
            sys.exit("missing file: %s" % p)
    if os.path.getsize(cfg["preview_path"]) > MAX_PREVIEW:
        sys.exit("preview is over 1 MB: %s" % cfg["preview_path"])
    if not cfg["description"]:
        sys.exit("workshop/description.txt is empty")
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "verify_mod.py"), cfg["mod_path"]],
                   check=True, stdout=subprocess.DEVNULL)


class Steam:
    def __init__(self, lib_path):
        if not os.path.isfile(lib_path):
            sys.exit("libsteam_api.dylib not found: %s (set TL2_STEAM_API)" % lib_path)
        # steam_api reads the app id from steam_appid.txt in the working directory.
        self.tmp = tempfile.mkdtemp(prefix="tl2-workshop-")
        open(os.path.join(self.tmp, "steam_appid.txt"), "w").write(str(APP_ID))
        os.chdir(self.tmp)
        os.environ["SteamAppId"] = os.environ["SteamGameId"] = str(APP_ID)
        L = self.L = ctypes.CDLL(lib_path)
        L.SteamAPI_InitFlat.restype = ctypes.c_int
        L.SteamAPI_InitFlat.argtypes = [ctypes.c_char_p]
        err = ctypes.create_string_buffer(1024)
        rc = L.SteamAPI_InitFlat(err)
        if rc != 0:
            sys.exit("SteamAPI init failed (%d): %s. Open Steam, log in, and make sure the account owns "
                     "Torchlight II." % (rc, err.value.decode(errors="replace")))
        L.SteamAPI_ManualDispatch_Init.restype = None
        L.SteamAPI_ManualDispatch_Init()  # this steam_api build wants it after init
        L.SteamAPI_GetHSteamPipe.restype = ctypes.c_int32
        self.pipe = L.SteamAPI_GetHSteamPipe()
        L.SteamAPI_SteamRemoteStorage_v016.restype = ctypes.c_void_p
        self.rs = L.SteamAPI_SteamRemoteStorage_v016()
        if not self.rs:
            sys.exit("ISteamRemoteStorage v016 not available")
        u64, b, s, p, i32 = ctypes.c_uint64, ctypes.c_bool, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_int32
        self._sig("GetQuota", b, [ctypes.POINTER(u64), ctypes.POINTER(u64)])
        self._sig("IsCloudEnabledForAccount", b, [])
        self._sig("FileWrite", b, [s, p, i32])
        self._sig("PublishWorkshopFile", u64, [s, s, ctypes.c_uint32, s, s, i32, ctypes.POINTER(StringArray), i32])
        self._sig("CreatePublishedFileUpdateRequest", u64, [u64])
        for name in ("UpdatePublishedFileFile", "UpdatePublishedFilePreviewFile", "UpdatePublishedFileTitle",
                     "UpdatePublishedFileDescription", "UpdatePublishedFileSetChangeDescription"):
            self._sig(name, b, [u64, s])
        self._sig("UpdatePublishedFileVisibility", b, [u64, i32])
        self._sig("CommitPublishedFileUpdate", u64, [u64])
        L.SteamAPI_ManualDispatch_RunFrame.argtypes = [i32]
        L.SteamAPI_ManualDispatch_GetNextCallback.restype = b
        L.SteamAPI_ManualDispatch_GetNextCallback.argtypes = [i32, ctypes.POINTER(CallbackMsg)]
        L.SteamAPI_ManualDispatch_FreeLastCallback.argtypes = [i32]
        L.SteamAPI_ManualDispatch_GetAPICallResult.restype = b
        L.SteamAPI_ManualDispatch_GetAPICallResult.argtypes = [i32, u64, p, i32, i32, ctypes.POINTER(b)]

    def _sig(self, name, restype, argtypes):
        fn = getattr(self.L, "SteamAPI_ISteamRemoteStorage_" + name)
        fn.restype, fn.argtypes = restype, [ctypes.c_void_p] + argtypes
        setattr(self, name, lambda *a, _fn=fn: _fn(self.rs, *a))

    def wait(self, call, callback_id, out_type=PublishResult, timeout=600):
        """Pump callbacks until the API call completes; return its result struct."""
        if not call:
            sys.exit("Steam refused the request (invalid API call handle)")
        L, msg, deadline = self.L, CallbackMsg(), time.time() + timeout
        while time.time() < deadline:
            L.SteamAPI_ManualDispatch_RunFrame(self.pipe)
            while L.SteamAPI_ManualDispatch_GetNextCallback(self.pipe, ctypes.byref(msg)):
                try:
                    if msg.callback == K_SteamAPICallCompleted:
                        done = CallCompleted.from_address(msg.param)
                        if done.call == call:
                            out, failed = out_type(), ctypes.c_bool()
                            ok = L.SteamAPI_ManualDispatch_GetAPICallResult(
                                self.pipe, call, ctypes.byref(out), ctypes.sizeof(out), callback_id,
                                ctypes.byref(failed))
                            if not ok or failed.value:
                                sys.exit("Steam API call failed (IO failure)")
                            return out
                finally:
                    L.SteamAPI_ManualDispatch_FreeLastCallback(self.pipe)
            time.sleep(0.1)
        sys.exit("timed out waiting for Steam")

    def write(self, remote, local):
        data = open(local, "rb").read()
        if not self.FileWrite(remote.encode(), data, len(data)):
            sys.exit("FileWrite failed for %s (Steam Cloud off for this account, or quota full?)" % remote)
        print("uploaded to Steam Cloud: %s (%d bytes)" % (remote, len(data)))

    def shutdown(self):
        self.L.SteamAPI_Shutdown()


def describe(res):
    return "%d %s" % (res.result, RESULT_NAMES.get(res.result, ""))


def cmd_check(cfg, steam):
    total, avail = ctypes.c_uint64(), ctypes.c_uint64()
    steam.GetQuota(ctypes.byref(total), ctypes.byref(avail))
    need = os.path.getsize(cfg["mod_path"]) + os.path.getsize(cfg["preview_path"])
    print("Steam API OK (app %d). Cloud enabled for account: %s" % (APP_ID, steam.IsCloudEnabledForAccount()))
    print("Cloud quota: %d bytes free of %d; need %d" % (avail.value, total.value, need))
    print("Workshop item: %s" % (int(cfg["publishedfileid"]) or "not created yet (publish will create it, private)"))
    print("Remote file name: %s" % cfg["remote_file"])
    if avail.value < need:
        sys.exit("not enough Steam Cloud space")


def cmd_publish(cfg, steam, note):
    steam.write(cfg["remote_file"], cfg["mod_path"])
    steam.write(cfg["remote_preview"], cfg["preview_path"])
    title, desc = cfg["title"].encode(), cfg["description"].encode()
    file_id = int(cfg["publishedfileid"] or 0)
    if not file_id:
        tags = StringArray(None, 0)
        call = steam.PublishWorkshopFile(cfg["remote_file"].encode(), cfg["remote_preview"].encode(), APP_ID,
                                         title, desc, int(cfg["visibility"]), ctypes.byref(tags), 0)
        res = steam.wait(call, K_RemoteStoragePublishFileResult)
        if res.result != 1:
            sys.exit("PublishWorkshopFile failed: %s" % describe(res))
        file_id = res.file_id
        raw = json.load(open(cfg["_path"], encoding="utf-8"))
        raw["publishedfileid"] = str(file_id)
        with open(cfg["_path"], "w", encoding="utf-8") as f:
            json.dump(raw, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("created Workshop item %d (saved to workshop/item.json)" % file_id)
    else:
        h = steam.CreatePublishedFileUpdateRequest(file_id)
        if h == UPDATE_HANDLE_INVALID:
            sys.exit("CreatePublishedFileUpdateRequest failed")
        ok = (steam.UpdatePublishedFileFile(h, cfg["remote_file"].encode())
              and steam.UpdatePublishedFilePreviewFile(h, cfg["remote_preview"].encode())
              and steam.UpdatePublishedFileTitle(h, title)
              and steam.UpdatePublishedFileDescription(h, desc)
              and steam.UpdatePublishedFileSetChangeDescription(h, (note or "").encode()))
        if not ok:
            sys.exit("could not prepare the update")
        res = steam.wait(steam.CommitPublishedFileUpdate(h), K_RemoteStorageUpdatePublishedFileResult)
        if res.result != 1:
            sys.exit("CommitPublishedFileUpdate failed: %s" % describe(res))
        print("updated Workshop item %d" % file_id)
    if res.needs_legal:
        print("Steam says you still need to accept the Workshop legal agreement on the item page.")
    print("Item page: https://steamcommunity.com/sharedfiles/filedetails/?id=%d" % file_id)


def cmd_visibility(cfg, steam, name):
    file_id = int(cfg["publishedfileid"] or 0)
    if not file_id:
        sys.exit("no Workshop item yet; run publish first")
    h = steam.CreatePublishedFileUpdateRequest(file_id)
    if h == UPDATE_HANDLE_INVALID or not steam.UpdatePublishedFileVisibility(h, VISIBILITY[name]):
        sys.exit("could not prepare the visibility change")
    res = steam.wait(steam.CommitPublishedFileUpdate(h), K_RemoteStorageUpdatePublishedFileResult)
    if res.result != 1:
        sys.exit("CommitPublishedFileUpdate failed: %s" % describe(res))
    raw = json.load(open(cfg["_path"], encoding="utf-8"))
    raw["visibility"] = VISIBILITY[name]
    with open(cfg["_path"], "w", encoding="utf-8") as f:
        json.dump(raw, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("Workshop item %d is now %s (saved to workshop/item.json)" % (file_id, name))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["check", "publish", "visibility"])
    ap.add_argument("value", nargs="?", choices=sorted(VISIBILITY), help="for visibility: the new value")
    ap.add_argument("--note", default="", help="change note for an update")
    a = ap.parse_args()
    if (a.command == "visibility") != bool(a.value):
        ap.error("visibility needs public, friends or private (and only visibility takes one)")
    cfg = load_config()
    check_files(cfg)
    steam = Steam(os.environ.get("TL2_STEAM_API", DEFAULT_LIB))
    try:
        if a.command == "check":
            cmd_check(cfg, steam)
        elif a.command == "publish":
            cmd_publish(cfg, steam, a.note)
        else:
            cmd_visibility(cfg, steam, a.value)
    finally:
        steam.shutdown()


if __name__ == "__main__":
    main()
