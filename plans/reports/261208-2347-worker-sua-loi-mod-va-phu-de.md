# Sửa 3 lỗi tên đồ và dịch phụ đề phim

## Kết quả

Ba lỗi tên đồ đã được sửa và phụ đề 4 phim cốt truyện đã được dịch. Bản dịch đã build lại (14.338/14.338 câu), commit và đóng thành `dist/TIENG_VIET.MOD` (35 file, qua mọi bước kiểm tra). **Mod mới chưa được cài**: Torchlight II (pid 61224, mở lúc 20:44 qua ModLauncher pid 61084) vẫn chạy suốt 3 tiếng chờ, từ khoảng 20:47 đến 23:47. Theo chỉ thị, tôi không tắt game của chủ và không cài, cũng chưa test trong game.

Khi game đã tắt, chạy lệnh sau để cài:

```sh
cd ~/orca/workspaces/torchlight2-vietnamese/zoanthid && scripts/install-mod
```

## Ba lỗi tên đồ

1. **Hậu tố affix "of Remedy".**
   - Tôi rà toàn bộ 205 tên affix trong `MEDIA/AFFIXES/*.DAT` (thuộc tính tên, kiểu chuỗi dịch được). Cả 205 tên đều đã có bản dịch, kể cả `[ITEM] of Remedy` → `[ITEM] Phương Thuốc`, và có mặt trong TRANSLATION.DAT.
   - Trật tự đã đúng kiểu tiếng Việt: tên đồ đứng trước, tính từ hoặc bổ ngữ đứng sau.
   - Vì bản dịch có sẵn mà món đồ cũ vẫn hiện tiếng Anh, tôi nghi tên hậu tố được lưu cùng món đồ lúc nó rơi ra. Điều này chưa được xác minh, vì tôi chưa tìm thấy file save trên máy và chưa vào được game để xem đồ mới rơi.
2. **"Hiếm Có thể khảm".**
   - Game ghép thẳng chuỗi độ hiếm có dấu cách ở cuối (`Rare `, `Unique `, `Legendary `) với tên loại đồ.
   - Tôi đổi ba chuỗi đó thành `Hiếm · `, `Độc nhất · ` và `Huyền thoại · `, nên dòng loại đồ sẽ thành "Hiếm · Có thể khảm". Font có ký tự "·".
3. **Món trong bộ đồ set thiếu tên gốc.**
   - Món thuộc bộ được đánh dấu bằng một thuộc tính SET riêng trong file item (hash 50420, ví dụ `GHASTLY`), không phải qua loại đồ, nên lần trước bỏ sót.
   - Lần này tôi quét theo thuộc tính đó, cộng thêm các item có loại UNIQUE, LEGENDARY hoặc SET, được 752 tên. Tôi đã thêm tên gốc trong ngoặc cho 207 tên còn thiếu, ví dụ "Giày ghê rợn (Ghastly Boots)".

Commit trong toadfish: `8f40935`.

## Phụ đề phim cốt truyện

- **Nguồn:** phụ đề không nằm trong `MOVIES.DAT` mà ở các file `MEDIA/UICONSOLE/STORYSUBTITLES/<LOCALE>/<PHIM>.SRT` trong DATA.PAK (định dạng SRT, UTF-8). Có 11 thư mục locale: EN_US, DE_DE, ES_ES, FR_FR, IT_IT, JA_JP, PL_PL, PT_BR, RU_RU, ZH_CN, ZH_TW.
- **Cách game chọn file:** hàm `CConsoleUIMoviePlayer::LoadSubtitles` lấy ngôn ngữ đang cài đặt, đổi sang mã locale qua `ConsoleLocalization::LocaleFor`, rồi mở `MEDIA/UICONSOLE/StorySubtitles/<locale>/<PHIM>.srt`. Bảng đổi tên ngôn ngữ sang locale là bảng cố định trong file chạy, ví dụ GERMAN → DE_DE. Bảng này không có VIETNAMESE nên sẽ dùng EN_US.
- **Cách làm:** bản tiếng Việt nằm ở `translations/vi/subtitles/` và được build ghi đè lên `EN_US/*.SRT`. Tên riêng giữ tiếng Anh. Mốc thời gian giữ nguyên bản tiếng Anh.
- **Đánh đổi:** khi bật mod mà chọn English, phụ đề phim cũng hiện tiếng Việt.
- **Font:** phụ đề có lẽ dùng font của giao diện tay cầm. AlegreyaSansSC-Bold, Bangers và Noto CJK đều đủ dấu tiếng Việt. ArchivoNarrow thì thiếu 92/98 ký tự có dấu, nhưng tên file của nó không xuất hiện trong file chạy, nên có lẽ phụ đề không dùng font này. Chưa xác nhận được trong game.
- **Cách đã kiểm tra:**
  - Đã so số cue và mốc thời gian của 4 file với bản tiếng Anh, khớp hết (7, 5, 5 và 12 cue).
  - Bước build đã đưa 4 file vào payload.
  - `scripts/build-mod` kiểm tra loại file khớp DATA.PAK.MAN.
- Commit trong toadfish: `a701060`.
- Commit trong zoanthid: `f2d2742`. `tools/tl2mod.py` chưa biết đuôi `.SRT` (trong DATA.PAK.MAN là loại 25), nên build-mod báo lỗi loại file. Tôi đã thêm một dòng ánh xạ, và test của zoanthid vẫn đạt.

## Còn lại

- Chạy `scripts/install-mod` khi game đã tắt.
- Kiểm tra trong game:
  - dòng "Hiếm · ..." trên tooltip;
  - tên món set có tên gốc trong ngoặc;
  - hậu tố trên đồ mới rơi;
  - phụ đề phim INTRO hiện tiếng Việt và có đủ dấu.
- Nếu muốn giao diện tay cầm cũng là tiếng Việt, có thể dùng cùng cách: ghi đè `EN_US.LANGUAGE`. Đổi lại, giao diện tay cầm tiếng Anh cũng bị thay khi bật mod. Việc này chưa làm.

Status: DONE_WITH_CONCERNS
Summary: Đã sửa 3 lỗi tên đồ và dịch phụ đề, build mod đạt mọi kiểm tra; chưa cài và chưa test trong game vì game của chủ chạy suốt 3 tiếng.
Concerns: Hậu tố affix trên đồ cũ có thể vẫn hiện tiếng Anh. Phụ đề tiếng Việt thay cả phụ đề English khi bật mod.

## Câu hỏi còn mở

- Có chấp nhận việc phụ đề và (nếu làm) giao diện tay cầm thay chỗ bản English khi bật mod không?
