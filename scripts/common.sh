# Shared paths for the mod scripts (sourced, not run). Override with env vars.
TL2_APPDATA="${TL2_APPDATA:-$HOME/Library/Application Support/Runic Games/Torchlight 2}"
TL2_SAVES="${TL2_SAVES:-$HOME/Library/Application Support/Steam/steamapps/common/Torchlight II/my games/runic games/torchlight 2}"
MOD_FILE="$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["file"])' mod/mod.json)"
MOD_GUID="$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["guid"])' mod/mod.json)"
MODS_DIR="$TL2_APPDATA/mods"
SCHEME="$TL2_APPDATA/modlauncher.sch"

require_game_closed() {
  if pgrep -x Torchlight2 >/dev/null || pgrep -x ModLauncher >/dev/null; then
    echo "Torchlight II hoặc ModLauncher đang chạy; hãy thoát game trước." >&2
    exit 1
  fi
}
