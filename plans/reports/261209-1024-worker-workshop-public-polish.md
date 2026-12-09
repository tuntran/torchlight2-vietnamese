# Hoàn thiện mod trước khi công khai trên Workshop

Mục Workshop 3853214580 đã được cập nhật bản mới (mod.json version 2) và đã chuyển sang Public. Steam Web API gọi ẩn danh (`GetPublishedFileDetails`) trả `result` 1, `visibility` 0 và `filename` là `mods/tieng_viet/TIENG_VIET.MOD`.

## Font và license

Mọi font trong mod đều dùng SIL Open Font License 1.1. Mod không còn chép font nào của game (Arial, Andale Mono, Consolas…); `tools/build.py` dừng build nếu còn file `.FONT` trỏ vào `MEDIA/UI/*.TTF` của game.

| Font gốc | Thay bằng |
|---|---|
| Arial (ARIAL, ARIALSMALL, ARIALSMALLBOLD) | Arimo Regular 1.341 |
| Andale Mono (SYSTEM: console, khung chat) | JetBrains Mono Regular 2.211 |
| SlingBold (SERIF, SERIF14, SERIFSMALL) | Bitter Bold |
| Andrew Becker Heavy, Huge (SERIF20…SERIFHUGE) | Alegreya SC ExtraBold |
| Edo (TORCHLIGHTFONT, COMBATTEXT) | Bangers có sẵn trong `MEDIA/UIConsole/Fonts` của game |

Cả năm font đã được kiểm tra bằng fontTools: có đủ 134 ký tự tiếng Việt có dấu (thường và hoa). Berlin Sans (BRLNSDB), Consolas, Torchlight Regular, Anonymous và MonospaceTypewriter không được file `.FONT` nào dùng, nên không cần thay. License nằm ở `toadfish/fonts/OFL-*.txt`; dòng copyright của Arimo đã sửa thành 2020 cho khớp với font.

## Tên "Tên Việt (English)"

Có 269 chuỗi đổi sang kiểu này: 221 tên vùng và địa điểm trong `world.csv`, 40 tên boss trong `monsters.csv`, cộng thêm 8 chuỗi trong `misc.csv`, `quests.csv` và `ui.csv`. Tên riêng thuần (Estherian, Ezrohir, Jehannum, Middenmine…) và các phòng thử nghiệm của nhà phát triển (Test Room, QA Arena) giữ tiếng Anh. Bản dịch là bản tự dịch, không lấy từ VietHoaTL2.

## Viết tắt

- `s` thay cho "giây" trong số liệu kỹ năng và hiệu ứng ("trong 2 s", "<STAT1> s").
- `m` thay cho "mét" ("phạm vi 10 m").
- `/s` thay cho "/giây" trong chỉ số ("Máu/s", "<STAT1>%/s", "byte/s").

HP/MP/XP giữ nguyên. Câu văn, lời thoại và những dòng như "Hồi [VALUE] máu mỗi giây" vẫn viết đầy đủ.

## Ảnh chụp

Theo lệnh dừng mở game, tôi đã thoát game lúc 10:27 và không mở lại; bước test trong game thay bằng kiểm tra glyph và `verify_mod`. Trước khi thoát đã chụp được:

- Trước (bản cũ): `docs/screenshots/publish-polish/before/01-main-menu.jpg`, `02-hud-zone-name.jpg`, `03-inventory-tooltip.jpg`, `04-character-stats.jpg`, `05-skill-tree-tooltip.jpg`.
- Sau (bản mới): `docs/screenshots/publish-polish/after/01-main-menu.jpg`, `02-play-menu-zone-name.jpg` (menu Chơi, thẻ nhân vật ghi "Đèo Vọng Âm (Echo Pass)"), `03-hud-zone-name.jpg`, `04-inventory-tooltip.jpg` (tooltip "Trường kiếm", "Tốc độ đánh trung bình (1.08 s)").

Chữ có dấu hiển thị đúng ở mọi màn hình đã chụp. Chưa chụp được cây kỹ năng, bản đồ lớn, cổng dịch chuyển và console với font mới.

## Tràn chữ

Ở những chỗ đã thấy, chữ không bị tràn: tên vùng trên HUD góc phải, thẻ nhân vật và tooltip. Tên dài nhất là "Trùm Phòng Thí Nghiệm Lãng Quên (Forgotten Labs Boss)" (53 ký tự), dài khoảng gấp đôi tên đã chụp. Tôi chưa xem tên này trên bản đồ hay cổng dịch chuyển, vì vậy chưa rút gọn.

## Thay đổi khác

- `scripts/publish-workshop visibility public|friends|private`: gọi `UpdatePublishedFileVisibility` rồi `CommitPublishedFileUpdate`. Giá trị `visibility` trong `workshop/item.json` vẫn là 2, vì nó chỉ dùng khi tạo mục mới.
- `workshop/description.txt`: thêm ghi chú không bật chung với mod Việt hoá khác (cùng mã VIETNAMESE), ghi chú về kiểu tên, đơn vị viết tắt và font.
- `docs/mod.md`, `toadfish/README.md`: thêm lệnh visibility, bảng font và quy ước dịch.

## Câu hỏi còn mở

- Có cần mở game lần nữa để xem tên vùng dài trên bản đồ và cổng dịch chuyển, cùng cây kỹ năng và console không?
