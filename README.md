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

Bitter, Alegreya SC và Bangers dùng giấy phép SIL Open Font License (xem `fonts/OFL-*.txt`).
