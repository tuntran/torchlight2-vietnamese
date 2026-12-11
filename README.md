# Torchlight II Tiếng Việt

Bản dịch tiếng Việt **không chính thức** cho Torchlight II, do người chơi làm. Dự án không liên quan và không được Runic Games hay chủ sở hữu bản quyền Torchlight II xác nhận.

"Tiếng Việt" là một ngôn ngữ riêng trong game: menu, túi đồ, kỹ năng, nhiệm vụ, hội thoại và phụ đề phim cốt truyện. Các ngôn ngữ gốc của game giữ nguyên.

## Cài đặt

### Cách 1: Steam Workshop (khuyên dùng)

1. Mở trang mod: https://steamcommunity.com/sharedfiles/filedetails/?id=3853214580 và bấm **Subscribe**.
2. Mở Torchlight II từ Steam. ModLauncher sẽ tải mod về.
3. Trong ModLauncher, bấm nút thứ hai (▶ + bánh răng), tích "Tieng Viet (Vietnamese)", rồi bấm nút đỏ ở góc phải dưới.
4. Trong game: Settings > Game & Interface > Language, chọn "Tiếng Việt", rồi khởi động lại game khi được hỏi.

Lưu ý:
- Chơi có mod dùng thư mục lưu riêng (`modsave`), nên nhân vật chơi không mod sẽ không hiện ở đây.
- Không bật chung với mod Việt hoá khác, vì các mod đó dùng cùng mã ngôn ngữ `VIETNAMESE`.

### Cách 2: Tự build mod từ mã nguồn (macOS)

Cần Python 3 và Torchlight II bản Steam. Thoát game trước khi chạy.

```sh
python3 -I tools/build.py   # đọc DATA.PAK của game, xuất bộ file ngôn ngữ ra build/payload/
scripts/build-mod           # đóng gói thành dist/TIENG_VIET.MOD và tự kiểm
scripts/install-mod         # chép mod vào thư mục mods/ của game và tích sẵn trong ModLauncher
```

Chi tiết (gỡ mod, cập nhật khi game đổi phiên bản, đăng lên Workshop): [docs/mod.md](docs/mod.md).

### Cách 3: Vá thẳng DATA.PAK (không dùng mod)

```sh
./scripts/install     # build build/payload rồi vá DATA.PAK (lần đầu tự sao lưu MAN vào backup/)
./scripts/uninstall   # trả DATA.PAK và DATA.PAK.MAN về bản gốc, kiểm tra bằng SHA-256
```

Khi Steam cập nhật game hoặc chạy "Verify integrity of game files", bản vá bị gỡ. Lúc đó xoá `backup/pak_state.json` rồi chạy lại `./scripts/install`.

Repo không chứa file gốc của game (DATA.PAK, dữ liệu giải nén) hay file `.MOD` build sẵn; mọi thứ được build từ bản game bạn đã cài.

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
- Khoá có chú thích trong ngoặc như `s (seconds)`, `All (quantity)` chỉ dịch phần trước ngoặc, vì game in nguyên bản dịch. Đồng hồ hồi chiêu trên ô kỹ năng dùng `s` (giây), `p` (phút), `h` (giờ). `tools/check_translations.py` báo lỗi nếu bản dịch còn giữ ngoặc.

## License

- Mã nguồn và bản dịch tiếng Việt trong repo: MIT, xem [LICENSE](LICENSE). Câu gốc tiếng Anh, hình ảnh và dữ liệu của Torchlight II thuộc về chủ sở hữu bản quyền của game.
- Font trong `fonts/`: SIL Open Font License 1.1, mỗi font kèm file license riêng (`fonts/OFL-*.txt`): Arimo, JetBrains Mono, Bitter, Alegreya SC, Bangers.
