# Bản Việt hoá dạng MOD (macOS, Steam)

`dist/TIENG_VIET.MOD` thêm một ngôn ngữ riêng "Tiếng Việt" (31 file trong `MEDIA/TRANSLATIONS/VIETNAMESE*`, kèm font có dấu, đều dùng SIL Open Font License: Arimo, JetBrains Mono, Bitter, Alegreya SC; Bangers lấy từ game). Mod không sửa `DATA.PAK` và không ghi đè file nào của game. Đã thử trong game ngày 2026-12-08 trên bản 1.27.0.1 beta; ảnh chụp ở `docs/screenshots/mod/`.

## Hướng dẫn nhanh cho chủ

**Chơi tiếng Việt (bật mod).** Mở Torchlight II từ Steam. Trong cửa sổ ModLauncher, bấm nút thứ hai (▶ + bánh răng), kiểm tra "Tieng Viet (Vietnamese)" đã được tích và đã nằm trong cột "Selected Mod Order", rồi bấm nút đỏ ở góc phải dưới. Dòng chữ dưới cùng menu chính sẽ ghi "Đang bật chế độ mod".

**Chơi bản gốc (tắt mod).** Trong ModLauncher, bấm nút thứ nhất (▶). Game chạy tiếng Anh với nhân vật trong `save/`. Không cần gỡ gì cả.

**Ngôn ngữ.** Ngôn ngữ chọn trong Settings > Trò chơi & Giao diện > Ngôn ngữ được lưu chung cho cả hai chế độ. Khi đã chọn "Tiếng Việt", bật mod sẽ ra tiếng Việt, còn tắt mod thì game tự hiện tiếng Anh vì không tìm thấy ngôn ngữ đó.

**Quay về tiếng Anh hẳn.** Có hai cách:
- Vẫn bật mod nhưng chọn "English" trong Ngôn ngữ, rồi khởi động lại game.
- Gỡ mod bằng `scripts/uninstall-mod` rồi chơi bằng nút thứ nhất.

**Nhân vật.** Chơi có mod dùng thư mục `modsave/`, chơi bản gốc dùng `save/`. Hai bản nhân vật chạy độc lập với nhau. Nhân vật đã chơi có mod sẽ cần mod này mới vào được, vì vậy đừng xoá mod nếu còn chơi nhân vật đó.

**Sau khi Steam cập nhật game.** Mod nằm ngoài thư mục Steam nên không bị xoá. Nếu bản cập nhật thêm câu chữ mới, các câu đó sẽ hiện tiếng Anh cho đến khi đóng gói lại:

```sh
# 1. Ở workspace dịch: dịch thêm nếu cần, rồi build bộ file ngôn ngữ từ DATA.PAK mới
cd ../toadfish && python3 -I tools/build.py
# 2. Ở repo này: tăng "version" trong mod/mod.json (không đổi "guid"), rồi đóng gói và tự kiểm
cd ../zoanthid && scripts/build-mod
# 3. Thoát game rồi cài (script tự sao lưu save vào backup/<thời điểm>/)
scripts/install-mod
```

Nếu ModLauncher ghi "Compiled for outdated Game version" cho mod, hãy sửa `game_version` trong `mod/mod.json` thành phiên bản hiện trong launcher rồi đóng gói lại.

## Lệnh

| Lệnh | Việc |
|---|---|
| `scripts/build-mod [thư mục payload]` | Đóng gói payload (mặc định `../toadfish/build/payload`, hoặc lấy từ `$TL2_VI_PAYLOAD`) thành `dist/TIENG_VIET.MOD`, rồi tự kiểm |
| `scripts/install-mod` | Sao lưu `save/`, `modsave/`, `modlauncher.sch` và `local_settings.txt`, chép mod vào `mods/` và tích sẵn mod trong ModLauncher |
| `scripts/uninstall-mod` | Xoá mod khỏi `mods/` và bỏ tích; không đụng vào save |
| `scripts/publish-workshop check\|publish [--note …]` | Kiểm tra, đăng hoặc cập nhật mod trên Steam Workshop (xem mục bên dưới) |
| `scripts/publish-workshop visibility public\|friends\|private` | Đổi chế độ hiển thị của mục Workshop (giá trị `visibility` trong `workshop/item.json` chỉ dùng khi tạo mục mới) |

Đường dẫn mặc định (đổi bằng biến môi trường):

| Biến | Mặc định | Nội dung |
|---|---|---|
| `TL2_APPDATA` | `~/Library/Application Support/Runic Games/Torchlight 2` | `mods/`, `modlauncher.sch`, `local_settings.txt`, `logs/`, `ogre.log` |
| `TL2_SAVES` | `<Steam>/steamapps/common/Torchlight II/my games/runic games/torchlight 2` | `save/` (chơi thường, kèm `settings_sdl2.txt` dùng chung), `modsave/` (chơi có mod) |

Không đổi `guid` trong `mod/mod.json`, vì nhân vật nhớ GUID của mod đã dùng. Giữ `title` và `description` không dấu: ModLauncher (FLTK) để trống chuỗi có dấu.

## Đưa nhân vật sẵn có sang chế độ mod

Thoát game, sao lưu cả `save/` và `modsave/`, rồi chép mọi file (trừ `steam_autocloud.vdf`) từ `save/<steamid>/` sang `modsave/<steamid>/`. Không cần sửa file: nhân vật chơi thường không ghi mod nào, và game tự gắn cờ "đã dùng mod" ở lần lưu đầu tiên trong chế độ mod. Từ lúc đó hai bản nhân vật tách riêng. Bản trong `modsave/` không dùng được khi chơi không mod, còn bản gốc trong `save/` vẫn chơi thường được. Đã làm việc này ngày 2026-12-08; bản sao lưu nằm trong `backup/20261208-201544-before-copy-to-modsave/`, kèm `SHA256SUMS`.

## Đăng lên Steam Workshop (từ Mac, không cần GUTS)

`scripts/publish-workshop` đăng `dist/TIENG_VIET.MOD` lên Workshop của Torchlight II qua Steam đang mở sẵn trên máy. Script không hỏi mật khẩu. Lần đầu chạy, script tạo mục ở chế độ **ẩn (private)**.

**Vì sao không dùng `steamcmd +workshop_build_item`.** Lệnh đó tạo mục kiểu ISteamUGC: một thư mục, không có tên file và không có link tải (`filename` và `file_url` rỗng). ModLauncher chỉ đọc mục kiểu cũ. Hàm `CSplashDialog::OnGetUserSubscribedFileDetails` lấy `m_pchFileName` ghép vào thư mục app data làm chỗ lưu, rồi gọi `UGCDownload(m_hFile)`. Mọi mod GUTS trên Workshop đều có dạng đó, ví dụ `filename = "mods/traducaoptbr/TraducaoPTBR.mod"`, `creator_app_id = 223070` (GUTS). Có mục đăng kiểu cũ bằng app 200710 (id 3840921717), nên đăng không qua GUTS vẫn được Steam nhận. Vì vậy `tools/workshop_publish.py` làm đúng như GUTS: dùng `libsteam_api.dylib` của game, `FileWrite` file `.MOD` và ảnh vào Steam Cloud dưới tên `mods/tieng_viet/…`, rồi gọi `PublishWorkshopFile` (lần đầu) hoặc `CommitPublishedFileUpdate` (các lần sau). steamcmd đã được cài ngoài repo ở `~/Developer/tools/steamcmd` để thử, nhưng quy trình này không dùng đến nó.

Người đăng ký mod sẽ được ModLauncher tải file về `~/Library/Application Support/Runic Games/Torchlight 2/mods/tieng_viet/TIENG_VIET.MOD` trên Mac (trên Windows là thư mục mods tương ứng). Font có dấu nằm sẵn trong file `.MOD` (`MEDIA/TRANSLATIONS/VIETNAMESE/UI/*.TTF`), nên máy khác không cần cài thêm gì.

**Các bước cho chủ:**

1. Mở Steam và đăng nhập (tài khoản có Torchlight II). Thoát game.
2. Kiểm tra (không ghi gì): `scripts/publish-workshop check`. Kết quả cần có "Steam API OK", Steam Cloud bật và còn đủ chỗ.
3. Sửa nếu muốn: tiêu đề trong `workshop/item.json`, mô tả song ngữ (BBCode của Steam) trong `workshop/description.txt`, ảnh `workshop/preview.jpg` (dưới 1 MB).
4. Đăng: `scripts/publish-workshop publish`. Script in ra link trang mục và ghi id vào `workshop/item.json`. Hãy commit file đó để các lần sau là cập nhật, không phải tạo mục mới.
5. Mở link. Nếu Steam yêu cầu, đồng ý Workshop Legal Agreement. Mục vẫn đang ẩn.
6. Thử như người chơi: chạy `scripts/uninstall-mod` (để không có hai bản cùng GUID), bấm Subscribe trên trang mục, mở game từ Steam. ModLauncher phải báo tải mod về. Bấm "Mods", tích "Tieng Viet (Vietnamese)", vào game, kiểm tra tiếng Việt.
7. Khi đã ổn, đổi sang Public bằng `scripts/publish-workshop visibility public` (hoặc ngay trên trang mục). Lệnh `publish` không đổi visibility khi cập nhật. Kiểm tra ẩn danh: `GetPublishedFileDetails` của Steam Web API trả `result` 1 và `visibility` 0.

Mục hiện tại: https://steamcommunity.com/sharedfiles/filedetails/?id=3853214580 (Public từ 2026-12-09).

**Cập nhật bản mới:** build lại như mục "Sau khi Steam cập nhật game", rồi chạy `scripts/publish-workshop publish --note "Mô tả thay đổi"`.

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

- Bảng dịch được dựng từ câu gốc của một phiên bản game. Câu mới trong bản cập nhật sẽ hiện tiếng Anh cho đến khi build lại; nếu định dạng file `.FONT` hoặc `.DAT` đổi thì mod có thể lỗi.
- Chơi có mod và chơi không mod là hai bộ nhân vật riêng.
- Cài đặt (kể cả ngôn ngữ) luôn nằm ở `save/<steamid>/settings_sdl2.txt`, cả khi chạy chế độ mod. Bản `settings_sdl2.txt` đã chép sang `modsave/` không được dùng.
