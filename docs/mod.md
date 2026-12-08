# Bản Việt hoá dạng MOD (macOS, Steam)

Gói các file tiếng Việt đã build (ô ngôn ngữ Polski) thành `dist/TIENG_VIET.MOD`, không sửa `DATA.PAK`.

## Dùng

```sh
# 1. Lấy file đã build từ workspace dịch (MEDIA/TRANSLATIONS/POLISH*, PL_PL.LANGUAGE, font)
rsync -a --delete <workspace-dịch>/build/payload/ build/payload/
# 2. Đóng gói và tự kiểm
scripts/build-mod
# 3. Cài (thoát game trước). Sao lưu save vào backup/<thời điểm>/
scripts/install-mod
# Gỡ
scripts/uninstall-mod
```

Đường dẫn mặc định (đổi bằng biến môi trường):

| Biến | Mặc định | Nội dung |
|---|---|---|
| `TL2_APPDATA` | `~/Library/Application Support/Runic Games/Torchlight 2` | `mods/`, `modlauncher.sch`, `local_settings.txt` |
| `TL2_SAVES` | `<Steam>/steamapps/common/Torchlight II/my games/runic games/torchlight 2` | `save/` (chơi thường), `modsave/` (chơi có mod) |

Mỗi lần phát hành bản mới: tăng `version` trong `mod/mod.json`, **không đổi `guid`** (nhân vật nhớ GUID của mod đã dùng).

## Đưa nhân vật sẵn có sang chế độ mod

Thoát game, sao lưu cả `save/` và `modsave/`, rồi chép mọi file (trừ `steam_autocloud.vdf`) từ `save/<steamid>/` sang `modsave/<steamid>/`. Không cần sửa file: nhân vật chơi thường không ghi mod nào, và game tự gắn cờ "đã dùng mod" ở lần lưu đầu tiên trong chế độ mod. Từ lúc đó hai bản nhân vật tách riêng. Bản trong `modsave/` không dùng được khi chơi không mod, còn bản gốc trong `save/` vẫn chơi thường được. Đã làm việc này ngày 2026-12-08; bản sao lưu nằm trong `backup/20261208-201544-before-copy-to-modsave/`, kèm `SHA256SUMS`.

## Game nạp mod thế nào (bằng chứng từ binary 1.27.0.1 beta)

- `Info.plist` có `CFBundleExecutable = ModLauncher`: Steam mở ModLauncher trước, có nút "Play Torchlight II" và "Mods".
- `FILESYSTEM::GetAppDataPath` gọi `SDL_GetPrefPath("Runic Games", "Torchlight 2")`. `OpenModsFolder` ghép thêm `mods/`, `readModSchemeFile`/`writeModSchemeFile` dùng `modlauncher.sch` ở cùng chỗ.
- `CModLauncherApp::playGame` chạy game với tham số `MODSCHEME=<file>`. Game (`CModManager::loadMods`) đọc danh sách GUID từ file đó rồi gọi `activateMods`.
- Mod bật **toàn cục cho lần chạy đó** (tối đa 10), không bật riêng từng nhân vật. Khi có mod, game dùng thư mục save riêng `modsave/` ("Mod Mode Active - Using Mod Save Folder"). Mỗi nhân vật ghi lại các mod đã dùng; thiếu mod thì báo "Character is un-playable because it was created with an unknown mod".
- `CMod::initalizeByModFile` đọc header đúng như `tools/tl2mod.py` mô tả (format 4, 4×u16 phiên bản game, u32 data/manifest offset, 5 chuỗi, GUID, flags, requirements hash, danh sách mod yêu cầu và file bị xoá).

## Định dạng và kiểm chứng

Định dạng nằm trong docstring của `tools/tl2mod.py`. Tham khảo: tài liệu đảo ngược TL2-RE (github.com/heiybb/TL2-RE) và bản mod Việt hoá cho Windows (github.com/ducdt1298/Torchlight_2_Vietnamese_Mod). Không chép code từ hai repo này vì chúng không ghi license.

`scripts/build-mod` chạy `tools/verify_mod.py`. Script này unpack lại mod và so từng byte với payload, kiểm tra rolling hash và manifest hash, kiểm tra quy tắc sắp xếp manifest của GUTS, so mã loại file với `DATA.PAK.MAN` của game, và xác nhận thuật toán hash tái tạo đúng header của `DATA.PAK`. Có thể thêm `--sample <file .MOD thật>` để so cấu trúc.

Unit test: `TL2_SAMPLE_MODS=<thư mục .MOD thật> python3 -m unittest discover -s tests -v`. Test này đóng gói lại nội dung của mod thật và so cây manifest với bản do GUTS tạo.

## Giới hạn đã biết

- Mod chỉ ghi đè file theo đường dẫn. Khi bản cập nhật game đổi `TRANSLATION.DAT`, `POLISH.DAT`, các `.FONT` hay định dạng `.LANGUAGE`, mod vẫn dùng bản cũ: chuỗi mới sẽ hiện tiếng Anh, còn nếu định dạng đổi thì có thể lỗi. Khi đó cần build lại payload từ `DATA.PAK` mới và tăng `version`.
- Chơi có mod và chơi không mod là hai bộ save riêng; nhân vật trong `save/` không hiện khi chơi có mod.
- Ngôn ngữ được lưu trong `save/<steamid>/settings_sdl2.txt` (`LANGUAGE :POLISH`). Nhiều khả năng chế độ mod có file settings riêng trong `modsave/` (chưa kiểm chứng), nên lần đầu chơi có mod có thể phải chọn lại "Tiếng Việt".
