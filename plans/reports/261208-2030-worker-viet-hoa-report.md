# Báo cáo Việt hoá Torchlight II (ngôn ngữ riêng "Tiếng Việt")

## Kết quả

Toàn bộ chuỗi đã được dịch, gồm 13.386 dòng dịch và 865 dòng cố ý giữ tiếng Anh. TRANSLATION.DAT dùng đủ 14.338/14.338 câu gốc của game. "Tiếng Việt" giờ là một ngôn ngữ riêng: game tự quét `MEDIA/TRANSLATIONS/*.DAT` (hàm `CLanguages::reload`), nên bản vá chỉ thêm entry mới vào PAK. `POLISH.DAT`, thư mục `POLISH/` và `PL_PL.LANGUAGE` giữ nguyên bản gốc. Bản vá đã được cài và kiểm tra trong game.

## Số chuỗi theo nhóm

| Nhóm | Tổng | Đã dịch | Giữ tiếng Anh |
|---|---|---|---|
| ui | 1788 | 1662 | 126 |
| stats | 603 | 581 | 22 |
| skill_names | 455 | 455 | 0 |
| skill_desc | 923 | 923 | 0 |
| item_names | 4709 | 4635 | 74 |
| item_desc | 1867 | 1865 | 2 |
| affixes | 215 | 215 | 0 |
| recipes | 13 | 13 | 0 |
| quests | 1125 | 1116 | 9 |
| monsters | 1229 | 910 | 319 |
| world | 330 | 175 | 155 |
| misc | 994 | 836 | 158 |

Những dòng giữ tiếng Anh là tên riêng (nhân vật, NPC, địa danh, phe phái, boss, thú cưng có tên) và chuỗi dev/test. Có 1.747 món đồ đặc biệt (legendary, unique, set) dùng dạng "Tên tiếng Việt (English Name)". Tên kỹ năng nhắc trong mô tả đã được đồng bộ theo `skill_names.csv`. `tools/check_translations.py` không báo lệch placeholder hay mã định dạng nào.

## Kiểm tra font

Bảng dưới kiểm tra toàn bộ 205 ký tự khác nhau xuất hiện trong bản dịch.

| Font | Dùng cho | Kết quả | Giấy phép |
|---|---|---|---|
| Bitter Bold (`fonts/Bitter-Bold.ttf`) | Thay SlingBold, chữ thân | Đạt, thiếu 0 | SIL OFL |
| Alegreya SC ExtraBold (`fonts/AlegreyaSC-ExtraBold.ttf`) | Thay HUGE/AndrewBecker, tiêu đề | Đạt, thiếu 0 | SIL OFL |
| Bangers (có sẵn trong PAK, `MEDIA/UICONSOLE/FONTS/BANGERS-REGULAR.TTF`) | Thay EDO, chữ chiến đấu | Đạt, thiếu 0 | SIL OFL |
| Arial (bản trong thư mục UI của Polski, chép sang `VIETNAMESE/UI/ARIAL.TTF`) | Chữ nhỏ, tooltip | Đạt, thiếu 0 | Font đi kèm game |

## Bộ file ngôn ngữ (cho worker đóng gói mod)

Chạy `python3 -I tools/build.py` sẽ xuất ra `build/payload/`. Đường dẫn trong thư mục này trùng với đường dẫn trong game (31 file):

- `MEDIA/TRANSLATIONS/VIETNAMESE.DAT`: file mô tả ngôn ngữ, gồm tên "Tiếng Việt", mã `VIETNAMESE`, id 11, đường dẫn `MEDIA/TRANSLATIONS/VIETNAMESE/TRANSLATION.dat` và ánh xạ `MEDIA/UI/` → `MEDIA/TRANSLATIONS/VIETNAMESE/UI/`.
- `MEDIA/TRANSLATIONS/VIETNAMESE/TRANSLATION.DAT`
- `MEDIA/TRANSLATIONS/VIETNAMESE/UI/`: 15 file `.FONT`, 10 file `.TTF` (ANDALE MONO, ANONYMOUS, ARIAL, BRLNSDB, CONSOLA, EDO, HUGE, MONOSPACETYPEWRITER, SLINGBOLD, TORCHLIGHT REGULAR).
- `MEDIA/TRANSLATIONS/VIETNAMESE/UI/HUD/SCHEMES/`: CEGUIWIDGETS.SCHEME, CEGUIWIDGETS.LOOKNFEEL, CEGUIWIDGET.IMAGESET, CEGUIWIDGET.DDS.

File `COMBATTEXT.FONT` và `TORCHLIGHTFONT.FONT` trỏ tới `media/UIConsole/Fonts/Bangers-Regular.ttf` có sẵn trong game, nên font này không nằm trong payload. Không có `VI_VN.LANGUAGE` vì lý do ghi ở mục Vấn đề.

## Cài, gỡ và trạng thái PAK cuối cùng

- Cài: `./scripts/install`. Lệnh này build payload, khôi phục PAK gốc, nối 31 file vào cuối `DATA.PAK`, thêm entry mới vào `DATA.PAK.MAN` rồi tính lại checksum header.
- Gỡ: `./scripts/uninstall` (tương đương `python3 -I tools/pakpatch.py uninstall`). Lệnh này cắt `DATA.PAK` về 993.167.301 byte, trả lại header gốc, chép `backup/DATA.PAK.MAN.orig` về chỗ cũ và kiểm tra SHA-256 khớp bản gốc.
- Trạng thái hiện tại là **đang cài bản vá**:
  - `DATA.PAK` dài 994.568.033 byte, checksum header 1373521787 đã được kiểm tra khớp.
  - `DATA.PAK.MAN` dài 5.331.613 byte, có 74.171 entry (bản gốc có 74.136).
  - Bản gốc được ghi trong `backup/pak_state.json` và `backup/DATA.PAK.MAN.orig`.
- Worker mod nên chạy `./scripts/uninstall` trước khi chuyển sang dạng mod.
- Khi Steam cập nhật hoặc chạy verify, bản vá bị gỡ. Để cài lại, xoá `backup/pak_state.json` rồi chạy `./scripts/install`.
- Trong game, chọn Settings > Game & Interface > Language > "Tiếng Việt" rồi khởi động lại.

## Đã kiểm tra trong game

Ảnh chụp nằm trong `docs/screenshots/`:

- `language-list.jpg`: "Tiếng Việt" xuất hiện cạnh Polski trong danh sách ngôn ngữ.
- `main-menu.jpg`
- `in-game-quest-tracker.jpg`
- `inventory-tooltip.jpg`
- `quest-log.jpg`
- `skills.jpg`

Chữ có dấu hiển thị đúng ở cả tiêu đề, menu, tooltip và nhật ký nhiệm vụ. Tên riêng vẫn giữ tiếng Anh. `settings.jpg` và `character.jpg` là ảnh cũ từ thời còn mượn ô Polski. Game và Mod Launcher đã được tắt.

## Chưa kiểm tra trong game

- Hội thoại trực tiếp với NPC: nhân vật đang ở khu không có NPC. Văn bản nhiệm vụ trong nhật ký đã hiện đúng.
- Tên đồ đặc biệt có tên gốc trong ngoặc: túi đồ của nhân vật test không có món legendary, unique hay set nào. Dữ liệu đã được kiểm tra bằng script.
- Cửa hàng, cường hoá, câu cá, chơi mạng, màn hình tạo nhân vật mới.
- Giao diện chế độ tay cầm.

## Vấn đề

1. Giao diện chế độ tay cầm (`MEDIA/UICONSOLE/LOCALIZATION/*.LANGUAGE`) vẫn là tiếng Anh. File chạy chọn bảng này qua một danh sách tên cố định (`ConsoleLocalization::LocaleFor`: ENGLISH, GERMAN, POLISH, ...). Muốn có tiếng Việt ở đây thì phải vá binary, nên tôi không làm.
2. Hậu tố affix của đồ đã rơi từ trước vẫn hiện tiếng Anh. Ví dụ tooltip hiện "Khiên đinh tán of Remedy", dù `[ITEM] of Remedy` đã được dịch trong TRANSLATION.DAT. Tôi nghi tên hậu tố đã được lưu sẵn trong file save lúc đồ rơi, nhưng chưa xác minh. Đồ rơi mới cần được kiểm tra thêm.
3. Id ngôn ngữ 11 là tôi tự chọn (các ngôn ngữ gốc dùng 1 đến 10). Trường thứ hai (hash 2145839728) chép từ Polski. Game chạy ổn với cấu hình này, nhưng chưa thử chơi mạng với người dùng ngôn ngữ khác.
4. Nếu người chơi đang chọn ngôn ngữ "Tiếng Việt" mà gỡ bản vá, cần chọn lại ngôn ngữ trong Settings.

Status: DONE_WITH_CONCERNS
Summary: Đã dịch xong toàn bộ, cài "Tiếng Việt" thành ngôn ngữ riêng bằng vá PAK, kiểm tra trong game và commit.
Concerns: Giao diện tay cầm vẫn tiếng Anh do bảng cố định trong binary; hậu tố affix của đồ cũ hiện tiếng Anh; hội thoại NPC và đồ đặc biệt chưa được xem trong game.

## Câu hỏi còn mở

- Có cần kiểm tra thêm hậu tố affix trên đồ rơi mới, và kiểm tra hội thoại NPC trong thị trấn trước khi đóng gói mod không?
