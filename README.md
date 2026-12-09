# Torchlight II Vietnamese

Bản dịch tiếng Việt cá nhân cho Torchlight II (Steam, macOS). "Tiếng Việt" là một ngôn ngữ riêng trong game; các ngôn ngữ gốc (kể cả Polski) giữ nguyên.

Không commit file gốc của game (DATA.PAK, dữ liệu giải nén).

## Cài và gỡ

Cần thoát game trước khi chạy.

```sh
./scripts/install     # build build/payload rồi vá DATA.PAK (lần đầu tự sao lưu MAN vào backup/)
./scripts/uninstall   # trả DATA.PAK và DATA.PAK.MAN về bản gốc, kiểm tra bằng SHA-256
```

Sau khi cài, vào Settings > Game & Interface > Language, chọn "Tiếng Việt" rồi khởi động lại game khi được hỏi.

Khi Steam cập nhật game hoặc chạy "Verify integrity of game files", bản vá bị gỡ. Lúc đó xoá `backup/pak_state.json` rồi chạy lại `./scripts/install`.

## Bộ file ngôn ngữ

`python3 -I tools/build.py` xuất ra `build/payload/`, đường dẫn trong đó trùng đường dẫn trong game:

- `MEDIA/TRANSLATIONS/VIETNAMESE.DAT`: mô tả ngôn ngữ (tên hiển thị, mã, đường dẫn bản dịch, ánh xạ `MEDIA/UI/`).
- `MEDIA/TRANSLATIONS/VIETNAMESE/TRANSLATION.DAT`: bảng câu gốc sang tiếng Việt.
- `MEDIA/TRANSLATIONS/VIETNAMESE/UI/`: font có dấu và scheme giao diện.
- `MEDIA/UICONSOLE/STORYSUBTITLES/EN_US/*.SRT`: phụ đề phim cốt truyện tiếng Việt (nguồn ở `translations/vi/subtitles/`). Game chọn thư mục phụ đề theo bảng ngôn ngữ cố định, ngôn ngữ lạ rơi về `EN_US`, nên bản này thay phụ đề tiếng Anh khi bật bản Việt hoá.

Giao diện chế độ tay cầm (`MEDIA/UICONSOLE`) vẫn tiếng Anh, vì game chọn bảng đó theo danh sách ngôn ngữ cố định trong file chạy.

## Font

Mọi font thay thế đều dùng SIL Open Font License 1.1 (xem `fonts/OFL-*.txt`); bản dịch không chép font nào của game sang thư mục ngôn ngữ:

| Font gốc (thiếu dấu hoặc không được phân phối lại) | Thay bằng |
|---|---|
| Arial (`ARIAL*.FONT`) | Arimo Regular (cùng số đo với Arial) |
| Andale Mono (`SYSTEM.FONT`, console) | JetBrains Mono Regular |
| SlingBold (`SERIF`, `SERIF14`, `SERIFSMALL`) | Bitter Bold |
| Andrew Becker Heavy, Huge (`SERIF20`…`SERIFHUGE`) | Alegreya SC ExtraBold |
| Edo (`TORCHLIGHTFONT`, `COMBATTEXT`) | Bangers (game có sẵn trong `MEDIA/UIConsole/Fonts`) |

`tools/build.py` dừng build nếu còn file `.FONT` trỏ vào font trong `MEDIA/UI/` của game.

## Quy ước dịch

- Tên vùng, địa điểm và boss: "Tên Việt (English)", ví dụ "Xưởng Cưa Bỏ Hoang (Abandoned Sawmill)". Tên riêng thuần (Estherian, Ezrohir, tên người) giữ tiếng Anh.
- Số liệu kỹ năng và hiệu ứng viết tắt đơn vị: `s` (giây), `m` (mét), `/s` (mỗi giây trong chỉ số dạng "Máu/s"). Câu văn và lời thoại vẫn viết đầy đủ. HP/MP/XP giữ nguyên.
