# Rà và tối ưu bản dịch tiếng Việt

Đã sửa 259 chuỗi trong `translations/vi/` (misc 198, item_names 29, stats 7, skill_desc 6, monsters 6, ui 6, item_desc 3, world 2, quests 1, skill_names 1). `tools/check_translations.py` không còn lỗi placeholder nào. Mod được build lại thành version 3, qua `verify_mod` và unit test, đã cài lại (game không chạy) và đã cập nhật lên Workshop 3853214580. Không mở game.

## Cách rà

- Script so placeholder, mã màu, `\n`, `[...]`, `<stat:...>`, dấu câu cuối và khoảng trắng hai đầu giữa bản Anh và bản Việt. Không có lỗi mới ngoài 2 chuỗi do chính lần sửa này tạo ra, đã sửa lại.
- Script tìm từ lặp trong tên ngắn, đếm cách dịch của khoảng 45 thuật ngữ (trạng thái, chỉ số, loại đồ, nút), so tên kỹ năng và tên vùng được nhắc trong câu với bản dịch chính thức của chúng, và lọc nhãn ngắn dài hơn hẳn bản Anh.
- Đọc mẫu ui.csv, stats.csv và các nhóm bị script đánh dấu.

## Thay đổi chính

| Nhóm | Trước → Sau | Lý do |
|---|---|---|
| Tên đồ lặp từ (27) | Giáp giáp lưới của vua → Giáp lưới của vua | Tên ghép tự động từ loại đồ + chất liệu bị lặp chữ |
| | Quần lưới lưới xích → Quần lưới xích | như trên |
| | Áo giáp vải vải lanh → Áo giáp vải lanh | như trên |
| | Mũ chỏm sắt sắt rèn → Mũ chỏm sắt rèn | như trên |
| | Đao hải tặc của hải tặc → Đao hải tặc | như trên |
| | Găng tay tay chính xác (…) → Găng tay chính xác (…) | như trên |
| | Giáp tấm Jack o' rừng → Áo giáp tấm rừng | Dịch word-by-word |
| | King's Mail Cervelliere (chưa dịch) → Mũ chỏm lưới của vua | Còn sót tiếng Anh |
| Charge (46) | Mỗi \|cCharge\|u đang có… → Mỗi \|cTích lũy\|u đang có… | misc.csv để "Charge" trong khi skill_desc/stats dùng "Tích lũy"; cùng một tooltip kỹ năng hiện cả hai |
| | Hailstorm không tích Charge → Mưa đá không tạo Tích lũy | Bỏ cụm "tích Tích lũy" |
| | Thời gian trước khi Tích lũy suy giảm giảm [VALUE] s → Tích lũy bắt đầu suy giảm sớm hơn [VALUE] s | Lặp "giảm giảm" |
| Tên kỹ năng trong mô tả (10) | Overload / Raze / Eviscerate / Forcefield / Tremor… → Quá tải / San bằng / Moi ruột / Trường lực / Rung chấn… | Trùng tên đã dịch trong skill_names, trong khi Bão lửa, Tâm sấm… đã dịch |
| Knockback (11) | Kháng đẩy lùi, Tăng đẩy lùi → Kháng hất văng, Tăng hất văng | Trạng thái và mô tả quái dùng "hất văng" (25 chỗ) |
| Block (6) | Có thể chặn đòn, tỉ lệ chặn đòn bằng khiên → Có thể đỡ đòn, tỉ lệ đỡ đòn bằng khiên | Chỉ số "Tỉ lệ đỡ đòn" và sách "Đỡ đòn"; "chặn" giữ cho chặn người chơi |
| Immobilize (6) | kháng làm chậm và trói chân/giam chân → kháng làm chậm và bất động; Trực thăng trói chân → Trực thăng giam chân; Sốc "làm kẻ địch bất động" → "làm mất khả năng hành động" | Trạng thái và kháng là "Bất động", động từ là "giam chân"; Sốc không phải Bất động |
| Tên vùng (156) | Slavers' Camp → Trại Bọn Buôn Nô (Slavers' Camp) | 23 vùng còn sót tiếng Anh, chưa đúng quy ước "Tên Việt (English)" |
| | Đã khám phá\nThe Rot Gardens → Đã khám phá\nVườn Mục Rữa (The Rot Gardens) | Thông báo khám phá/vào/rời vùng |
| | Đến The Blightbogs → Đến Đầm Lầy Úa Tàn (The Blightbogs) | Nhãn cổng và lối vào dùng đúng tên đã dịch trong world.csv |
| | Bạn muốn đi tới Imperial Camp? → Bạn muốn đi tới Trại Đế Quốc (Imperial Camp)? | Hộp thoại dịch chuyển |
| Câu khác (2) | Hãy xin bạn của bạn lời mời mới → Hãy nhờ bạn bè gửi lời mời mới; Thú cưng đang ở thị trấn → Thú cưng ở thị trấn | Câu máy móc, nhãn hẹp |

Bảng đầy đủ 259 chuỗi ở cuối file.

## Những gì đã xem và giữ nguyên

- Chính tả dấu thanh đã nhất quán kiểu mới (hóa, thủy, ủy…); số "hoá" đếm được là từ "choáng", "xoáy".
- Tên cây kỹ năng (Kỹ năng Frost, Storm, Hunter…), tên riêng thuần (Gravedeep, The Embercraft, Middenmine, Jehannum, Norsk Leiren, Zeryphesh) và tên vùng trong lời thoại, mô tả nhiệm vụ giữ tiếng Anh như trước.
- Nhãn phím chuột (Chuột trái, Lăn chuột lên…) dài hơn bản Anh nhưng chưa có bằng chứng bị tràn, nên giữ.
- Engineer dùng "điện tích" trong phần giới thiệu lớp nhân vật và tên kỹ năng; giữ vì đó là nghĩa điện tích của bộ giáp, còn chữ tô màu trong tooltip đã thống nhất là "Tích lũy".
- Một số vùng không có bản dịch trong repo (Warbeast Den, Widows Veil, Drigung Grotto, Wildlands, The Enclave) nên nhãn "Đến/Vào" của chúng giữ nguyên.

## Build và phát hành

- `python3 -I tools/build.py`: 14338/14338 câu vào TRANSLATION.DAT. `scripts/build-mod`: version 3, tất cả kiểm tra của `verify_mod` đạt. Unit test: 7 test, OK (1 skip cần mod mẫu).
- `scripts/install-mod`: game không chạy; đã sao lưu save vào `backup/20261209-114732` và cài lại mod.
- `scripts/publish-workshop publish --note …`: cập nhật mục 3853214580. Steam Web API ẩn danh: `result` 1, `visibility` 0 (Public), `file_size` 1172286 khớp `dist/TIENG_VIET.MOD`, `time_updated` 2026-12-09 11:48.
- Trang Workshop (tải ẩn danh): tác giả hiện "TunTran", link `https://steamcommunity.com/id/TunTran`; `/id/tuntran` trỏ về đúng SteamID của người tạo mục.

## Chưa kiểm tra

- Chưa xem trong game các tên vùng mới trên cổng và thông báo khám phá (theo yêu cầu không mở game). Tên dài nhất mới thêm là "Lối Lên Tổ Chim U Minh (Stygian Aerie Approach)".

## Bảng đầy đủ

### thống nhất Immobilize (5)

| File | English | Trước | Sau |
|---|---|---|---|
| item_desc.csv | Right-click to feed fish to pet.\n\nThe Giant Web Fish permanently transforms your pet into a Spider that shoots immobilizing webs at foes.\n\nThis effect will last until another transforming fish is consumed. | Nhấp chuột phải để cho thú cưng ăn cá.\n\nCá mạng nhện khổng lồ biến thú cưng của bạn vĩnh viễn thành một con Nhện bắn tơ trói chân kẻ thù.\n\nHiệu ứng kéo dài cho đến khi thú cưng ăn một con cá biến hình khác. | Nhấp chuột phải để cho thú cưng ăn cá.\n\nCá mạng nhện khổng lồ biến thú cưng của bạn vĩnh viễn thành một con Nhện bắn tơ giam chân kẻ thù.\n\nHiệu ứng kéo dài cho đến khi thú cưng ăn một con cá biến hình khác. |
| item_desc.csv | Right-click to feed fish to pet.\n\nThe Web Fish transforms your pet into a Spider that shoots immobilizing webs at foes. | Nhấp chuột phải để cho thú cưng ăn cá.\n\nCá mạng nhện biến thú cưng của bạn thành một con Nhện bắn tơ trói chân kẻ thù. | Nhấp chuột phải để cho thú cưng ăn cá.\n\nCá mạng nhện biến thú cưng của bạn thành một con Nhện bắn tơ giam chân kẻ thù. |
| item_desc.csv | Training that provides a resistance to slowing and immobilizing effects. Only one rank of Willpower may be equipped at a time. | Rèn luyện giúp kháng hiệu ứng làm chậm và trói chân. Mỗi lúc chỉ trang bị được một bậc Ý chí. | Rèn luyện giúp kháng hiệu ứng làm chậm và bất động. Mỗi lúc chỉ trang bị được một bậc Ý chí. |
| misc.csv | Provides a resistance to slowing and immobilizing effects.  Only one Willpower spell may be equipped at a time. | Kháng hiệu ứng làm chậm và giam chân. Mỗi lúc chỉ trang bị được một phép Ý chí. | Kháng hiệu ứng làm chậm và bất động. Mỗi lúc chỉ trang bị được một phép Ý chí. |
| skill_names.csv | Immobilization Copter | Trực thăng trói chân | Trực thăng giam chân |

### tên đồ lặp từ (27)

| File | English | Trước | Sau |
|---|---|---|---|
| item_names.csv | Brass-Barrel Fullbore | Súng nòng lớn nòng đồng thau | Súng nòng lớn đồng thau |
| item_names.csv | Chainmail Cervelliere | Mũ chỏm sắt lưới xích | Mũ chỏm lưới xích |
| item_names.csv | Chainmail Chausses | Quần lưới lưới xích | Quần lưới xích |
| item_names.csv | Chainmail Hauberk | Giáp lưới dài lưới xích | Giáp lưới xích dài |
| item_names.csv | Cloth Jack | Áo giáp vải vải | Áo giáp vải |
| item_names.csv | Corsair's Cutlass | Đao hải tặc của hải tặc | Đao hải tặc |
| item_names.csv | Golden Torc | Vòng cổ kim loại hoàng kim | Vòng cổ vàng |
| item_names.csv | Iron Sallet | Mũ sắt sắt | Mũ sắt |
| item_names.csv | Ironmail Cervelliere | Mũ chỏm sắt lưới sắt | Mũ chỏm lưới sắt |
| item_names.csv | Ironwrought Cervelliere | Mũ chỏm sắt sắt rèn | Mũ chỏm sắt rèn |
| item_names.csv | King's Mail Armor | Giáp giáp lưới của vua | Giáp lưới của vua |
| item_names.csv | King's Mail Aventail | Giáp lưới cổ giáp lưới của vua | Giáp lưới cổ của vua |
| item_names.csv | King's Mail Camail | Giáp lưới cổ giáp lưới của vua | Giáp lưới cổ của vua |
| item_names.csv | King's Mail Cataphract | Giáp kỵ binh giáp lưới của vua | Giáp kỵ binh lưới của vua |
| item_names.csv | King's Mail Chausses | Quần lưới giáp lưới của vua | Quần lưới của vua |
| item_names.csv | King's Mail Gauntlets | Găng giáp giáp lưới của vua | Găng giáp lưới của vua |
| item_names.csv | King's Mail Leggings | Quần giáp giáp lưới của vua | Quần giáp lưới của vua |
| item_names.csv | King's Mail Poleyns | Giáp gối giáp lưới của vua | Giáp gối lưới của vua |
| item_names.csv | King's Mail Sabatons | Giày giáp giáp lưới của vua | Giày giáp lưới của vua |
| item_names.csv | King's Mail Shoulders | Giáp vai giáp lưới của vua | Giáp vai lưới của vua |
| item_names.csv | Linen Jack | Áo giáp vải vải lanh | Áo giáp vải lanh |
| item_names.csv | Mail Chausses | Quần lưới lưới | Quần lưới |
| item_names.csv | Mail Hauberk | Giáp lưới dài lưới | Giáp lưới dài |
| item_names.csv | Precision Manumorphic Gloves | Găng tay tay chính xác (Precision Manumorphic Gloves) | Găng tay chính xác (Precision Manumorphic Gloves) |
| item_names.csv | Precision Scapulotic Mantle | Áo choàng vai vai chính xác (Precision Scapulotic Mantle) | Áo choàng vai chính xác (Precision Scapulotic Mantle) |
| item_names.csv | Rawhide Moccasins | Giày da mềm da sống | Giày moccasin da sống |
| item_names.csv | Snaketongue Saber | Kiếm lưỡi cong lưỡi rắn | Kiếm cong lưỡi rắn |

### dịch word-by-word (1)

| File | English | Trước | Sau |
|---|---|---|---|
| item_names.csv | Forest Jack o' Plates | Giáp tấm Jack o' rừng | Áo giáp tấm rừng |

### tên vùng theo quy ước (156)

| File | English | Trước | Sau |
|---|---|---|---|
| item_names.csv | Wicker Grove | Wicker Grove | Rừng Mây Đan (Wicker Grove) |
| misc.csv | Discovered\nEmberscratch Minehead | Đã khám phá\nEmberscratch Minehead | Đã khám phá\nCửa Mỏ Emberscratch (Emberscratch Minehead) |
| misc.csv | Discovered\nEstherian Refuge | Đã khám phá\nEstherian Refuge | Đã khám phá\nChốn Nương Náu Estherian (Estherian Refuge) |
| misc.csv | Discovered\nForsaken Gate | Đã khám phá\nForsaken Gate | Đã khám phá\nCổng Hoang Phế (Forsaken Gate) |
| misc.csv | Discovered\nPrison Caravan | Đã khám phá\nPrison Caravan | Đã khám phá\nĐoàn Xe Tù (Prison Caravan) |
| misc.csv | Discovered\nSadwa Mesa | Đã khám phá\nSadwa Mesa | Đã khám phá\nCao Nguyên Sadwa (Sadwa Mesa) |
| misc.csv | Discovered\nSkull Hollow | Đã khám phá\nSkull Hollow | Đã khám phá\nHõm Đầu Lâu (Skull Hollow) |
| misc.csv | Discovered\nSlavers' Camp | Đã khám phá\nSlavers' Camp | Đã khám phá\nTrại Bọn Buôn Nô (Slavers' Camp) |
| misc.csv | Discovered\nStygian Aerie Approach | Đã khám phá\nStygian Aerie Approach | Đã khám phá\nLối Lên Tổ Chim U Minh (Stygian Aerie Approach) |
| misc.csv | Discovered\nThe Beast Warrens | Đã khám phá\nThe Beast Warrens | Đã khám phá\nHang Ổ Quái Thú (The Beast Warrens) |
| misc.csv | Discovered\nThe Bone Clutch | Đã khám phá\nThe Bone Clutch | Đã khám phá\nỔ Xương (The Bone Clutch) |
| misc.csv | Discovered\nThe Cairn Pit | Đã khám phá\nThe Cairn Pit | Đã khám phá\nHố Mộ Đá (The Cairn Pit) |
| misc.csv | Discovered\nThe Downfalls | Đã khám phá\nThe Downfalls | Đã khám phá\nThác Đổ (The Downfalls) |
| misc.csv | Discovered\nThe Lost Hold | Đã khám phá\nThe Lost Hold | Đã khám phá\nPháo Đài Thất Lạc (The Lost Hold) |
| misc.csv | Discovered\nThe Rot Gardens | Đã khám phá\nThe Rot Gardens | Đã khám phá\nVườn Mục Rữa (The Rot Gardens) |
| misc.csv | Discovered\nThe Ship Graveyard | Đã khám phá\nThe Ship Graveyard | Đã khám phá\nNghĩa Địa Tàu (The Ship Graveyard) |
| misc.csv | Discovered\nThe Swarmstacks | Đã khám phá\nThe Swarmstacks | Đã khám phá\nTổ Bầy Đàn (The Swarmstacks) |
| misc.csv | Discovered\nTower of the Moon | Đã khám phá\nTower of the Moon | Đã khám phá\nTháp Mặt Trăng (Tower of the Moon) |
| misc.csv | Discovered\nWatchweald Approach | Đã khám phá\nWatchweald Approach | Đã khám phá\nLối Vào Watchweald (Watchweald Approach) |
| misc.csv | Discovered\nWellspring Approach | Đã khám phá\nWellspring Approach | Đã khám phá\nLối Vào Nguồn Suối (Wellspring Approach) |
| misc.csv | Discovered\nWicker Grove | Đã khám phá\nWicker Grove | Đã khám phá\nRừng Mây Đan (Wicker Grove) |
| misc.csv | Discovered\nWidowmaker Woods | Đã khám phá\nWidowmaker Woods | Đã khám phá\nRừng Góa Phụ (Widowmaker Woods) |
| misc.csv | Emberscratch Minehead | Emberscratch Minehead | Cửa Mỏ Emberscratch (Emberscratch Minehead) |
| misc.csv | Emberworks | Emberworks | Xưởng Ember (The Emberworks) |
| misc.csv | Enter Haunted Quarter | Vào Haunted Quarter | Vào Khu Phố Ma Ám (Haunted Quarter) |
| misc.csv | Enter Ice Labs | Vào Ice Labs | Vào Phòng Thí Nghiệm Băng (Ice Labs) |
| misc.csv | Enter Icedeep Caverns | Vào Icedeep Caverns | Vào Động Băng Sâu (Icedeep Caverns) |
| misc.csv | Enter Korari Cave | Vào Korari Cave | Vào Hang Korari (Korari Cave) |
| misc.csv | Enter Luminous Arena | Vào Luminous Arena | Vào Đấu Trường Rực Sáng (Luminous Arena) |
| misc.csv | Enter Notch's Mine | Vào Notch's Mine | Vào Mỏ Notch (Notch's Mine) |
| misc.csv | Enter The Ancient Vaults of Chaos | Vào The Ancient Vaults of Chaos | Vào Hầm Kho Cổ Hỗn Mang (Ancient Vaults of Chaos) |
| misc.csv | Enter The Bone Gallery | Vào The Bone Gallery | Vào Hành Lang Xương (The Bone Gallery) |
| misc.csv | Enter The Burial Chambers | Vào The Burial Chambers | Vào Hầm Chôn Cất (The Burial Chambers) |
| misc.csv | Enter The Catacombs | Vào The Catacombs | Vào Hầm Mộ Ngầm (Catacombs) |
| misc.csv | Enter The Caves | Vào The Caves | Vào Hang Động (Caves) |
| misc.csv | Enter The Corrupted Crypt | Vào The Corrupted Crypt | Vào Hầm Mộ Tha Hóa (The Corrupted Crypt) |
| misc.csv | Enter The Forgotten Halls | Vào The Forgotten Halls | Vào Đại Sảnh Lãng Quên (Forgotten Halls) |
| misc.csv | Enter The Foul Cave of Shadows | Vào The Foul Cave of Shadows | Vào Hang Bóng Tối Hôi Thối (Foul Cave of Shadows) |
| misc.csv | Enter The Fungal Caves | Vào The Fungal Caves | Vào Hang Nấm (Fungal Caves) |
| misc.csv | Enter The Howling Cave of Doom | Vào The Howling Cave of Doom | Vào Hang Gào Thét Diệt Vong (Howling Cave of Doom) |
| misc.csv | Enter The Ice Caves | Vào The Ice Caves | Vào Hang Băng (Ice Caves) |
| misc.csv | Enter The Lost Hold | Vào The Lost Hold | Vào Pháo Đài Thất Lạc (The Lost Hold) |
| misc.csv | Enter The Lost Okwari Caves | Vào The Lost Okwari Caves | Vào Hang Okwari Thất Lạc (The Lost Okwari Caves) |
| misc.csv | Enter The Shadowy Crevasse | Vào The Shadowy Crevasse | Vào Kẽ Nứt U Tối (Shadowy Crevasse) |
| misc.csv | Enter The Wellspring Temple | Vào The Wellspring Temple | Vào Đền Nguồn Suối (Wellspring Temple) |
| misc.csv | Enter The Whispering Cave | Vào The Whispering Cave | Vào Hang Thì Thầm (Whispering Cave) |
| misc.csv | Enter the Watchweald Temple | Vào the Watchweald Temple | Vào Đền Watchweald (Watchweald Temple) |
| misc.csv | Entered\nEmberscratch Minehead | Đã vào\nEmberscratch Minehead | Đã vào\nCửa Mỏ Emberscratch (Emberscratch Minehead) |
| misc.csv | Entered\nEstherian Refuge | Đã vào\nEstherian Refuge | Đã vào\nChốn Nương Náu Estherian (Estherian Refuge) |
| misc.csv | Entered\nForsaken Gate | Đã vào\nForsaken Gate | Đã vào\nCổng Hoang Phế (Forsaken Gate) |
| misc.csv | Entered\nPrison Caravan | Đã vào\nPrison Caravan | Đã vào\nĐoàn Xe Tù (Prison Caravan) |
| misc.csv | Entered\nSadwa Mesa | Đã vào\nSadwa Mesa | Đã vào\nCao Nguyên Sadwa (Sadwa Mesa) |
| misc.csv | Entered\nSkull Hollow | Đã vào\nSkull Hollow | Đã vào\nHõm Đầu Lâu (Skull Hollow) |
| misc.csv | Entered\nSlavers' Camp | Đã vào\nSlavers' Camp | Đã vào\nTrại Bọn Buôn Nô (Slavers' Camp) |
| misc.csv | Entered\nStorm Armory | Đã vào\nStorm Armory | Đã vào\nKho Vũ Khí Bão Tố (Storm Armory) |
| misc.csv | Entered\nStygian Aerie Approach | Đã vào\nStygian Aerie Approach | Đã vào\nLối Lên Tổ Chim U Minh (Stygian Aerie Approach) |
| misc.csv | Entered\nThe Beast Warrens | Đã vào\nThe Beast Warrens | Đã vào\nHang Ổ Quái Thú (The Beast Warrens) |
| misc.csv | Entered\nThe Bone Clutch | Đã vào\nThe Bone Clutch | Đã vào\nỔ Xương (The Bone Clutch) |
| misc.csv | Entered\nThe Cairn Pit | Đã vào\nThe Cairn Pit | Đã vào\nHố Mộ Đá (The Cairn Pit) |
| misc.csv | Entered\nThe Downfalls | Đã vào\nThe Downfalls | Đã vào\nThác Đổ (The Downfalls) |
| misc.csv | Entered\nThe Lost Hold | Đã vào\nThe Lost Hold | Đã vào\nPháo Đài Thất Lạc (The Lost Hold) |
| misc.csv | Entered\nThe Rot Gardens | Đã vào\nThe Rot Gardens | Đã vào\nVườn Mục Rữa (The Rot Gardens) |
| misc.csv | Entered\nThe Ship Graveyard | Đã vào\nThe Ship Graveyard | Đã vào\nNghĩa Địa Tàu (The Ship Graveyard) |
| misc.csv | Entered\nThe Swarmstacks | Đã vào\nThe Swarmstacks | Đã vào\nTổ Bầy Đàn (The Swarmstacks) |
| misc.csv | Entered\nWatchweald Approach | Đã vào\nWatchweald Approach | Đã vào\nLối Vào Watchweald (Watchweald Approach) |
| misc.csv | Entered\nWellspring Approach | Đã vào\nWellspring Approach | Đã vào\nLối Vào Nguồn Suối (Wellspring Approach) |
| misc.csv | Entered\nWicker Grove | Đã vào\nWicker Grove | Đã vào\nRừng Mây Đan (Wicker Grove) |
| misc.csv | Entered\nWidowmaker Woods | Đã vào\nWidowmaker Woods | Đã vào\nRừng Góa Phụ (Widowmaker Woods) |
| misc.csv | Estherian Refuge | Estherian Refuge | Chốn Nương Náu Estherian (Estherian Refuge) |
| misc.csv | Exit Luminous Arena | Rời Luminous Arena | Rời Đấu Trường Rực Sáng (Luminous Arena) |
| misc.csv | Exit to Salt Barrens | Ra Salt Barrens | Ra Đồng Muối Hoang (The Salt Barrens) |
| misc.csv | Forsaken Gate | Forsaken Gate | Cổng Hoang Phế (Forsaken Gate) |
| misc.csv | Ice Caves | Hang băng | Hang Băng (Ice Caves) |
| misc.csv | Leaving\nEmberscratch Minehead | Đang rời\nEmberscratch Minehead | Đang rời\nCửa Mỏ Emberscratch (Emberscratch Minehead) |
| misc.csv | Leaving\nEstherian Refuge | Đang rời\nEstherian Refuge | Đang rời\nChốn Nương Náu Estherian (Estherian Refuge) |
| misc.csv | Leaving\nForsaken Gate | Đang rời\nForsaken Gate | Đang rời\nCổng Hoang Phế (Forsaken Gate) |
| misc.csv | Leaving\nPrison Caravan | Đang rời\nPrison Caravan | Đang rời\nĐoàn Xe Tù (Prison Caravan) |
| misc.csv | Leaving\nSadwa Mesa | Đang rời\nSadwa Mesa | Đang rời\nCao Nguyên Sadwa (Sadwa Mesa) |
| misc.csv | Leaving\nSkull Hollow | Đang rời\nSkull Hollow | Đang rời\nHõm Đầu Lâu (Skull Hollow) |
| misc.csv | Leaving\nSlavers' Camp | Đang rời\nSlavers' Camp | Đang rời\nTrại Bọn Buôn Nô (Slavers' Camp) |
| misc.csv | Leaving\nStorm Armory | Đang rời\nStorm Armory | Đang rời\nKho Vũ Khí Bão Tố (Storm Armory) |
| misc.csv | Leaving\nStygian Aerie Approach | Đang rời\nStygian Aerie Approach | Đang rời\nLối Lên Tổ Chim U Minh (Stygian Aerie Approach) |
| misc.csv | Leaving\nThe Beast Warrens | Đang rời\nThe Beast Warrens | Đang rời\nHang Ổ Quái Thú (The Beast Warrens) |
| misc.csv | Leaving\nThe Bone Clutch | Đang rời\nThe Bone Clutch | Đang rời\nỔ Xương (The Bone Clutch) |
| misc.csv | Leaving\nThe Cairn Pit | Đang rời\nThe Cairn Pit | Đang rời\nHố Mộ Đá (The Cairn Pit) |
| misc.csv | Leaving\nThe Downfalls | Đang rời\nThe Downfalls | Đang rời\nThác Đổ (The Downfalls) |
| misc.csv | Leaving\nThe Lost Hold | Đang rời\nThe Lost Hold | Đang rời\nPháo Đài Thất Lạc (The Lost Hold) |
| misc.csv | Leaving\nThe Rot Gardens | Đang rời\nThe Rot Gardens | Đang rời\nVườn Mục Rữa (The Rot Gardens) |
| misc.csv | Leaving\nThe Ship Graveyard | Đang rời\nThe Ship Graveyard | Đang rời\nNghĩa Địa Tàu (The Ship Graveyard) |
| misc.csv | Leaving\nThe Swarmstacks | Đang rời\nThe Swarmstacks | Đang rời\nTổ Bầy Đàn (The Swarmstacks) |
| misc.csv | Leaving\nWatchweald Approach | Đang rời\nWatchweald Approach | Đang rời\nLối Vào Watchweald (Watchweald Approach) |
| misc.csv | Leaving\nWellspring Approach | Đang rời\nWellspring Approach | Đang rời\nLối Vào Nguồn Suối (Wellspring Approach) |
| misc.csv | Leaving\nWicker Grove | Đang rời\nWicker Grove | Đang rời\nRừng Mây Đan (Wicker Grove) |
| misc.csv | Leaving\nWidowmaker Woods | Đang rời\nWidowmaker Woods | Đang rời\nRừng Góa Phụ (Widowmaker Woods) |
| misc.csv | Prison Caravan | Prison Caravan | Đoàn Xe Tù (Prison Caravan) |
| misc.csv | Return to Blightbogs | Quay lại Blightbogs | Quay lại Đầm Lầy Úa Tàn (The Blightbogs) |
| misc.csv | Return to The Blightbogs | Quay lại The Blightbogs | Quay lại Đầm Lầy Úa Tàn (The Blightbogs) |
| misc.csv | Sadwa Mesa | Sadwa Mesa | Cao Nguyên Sadwa (Sadwa Mesa) |
| misc.csv | Skull Hollow | Skull Hollow | Hõm Đầu Lâu (Skull Hollow) |
| misc.csv | Slavers Den | Hang của bọn buôn nô lệ | Hang Bọn Buôn Nô (Slavers Den) |
| misc.csv | Slavers' Camp | Slavers' Camp | Trại Bọn Buôn Nô (Slavers' Camp) |
| misc.csv | Storm Armory | Kho vũ khí Bão tố | Kho Vũ Khí Bão Tố (Storm Armory) |
| misc.csv | Stygian Aerie Approach | Stygian Aerie Approach | Lối Lên Tổ Chim U Minh (Stygian Aerie Approach) |
| misc.csv | The Beast Warrens | The Beast Warrens | Hang Ổ Quái Thú (The Beast Warrens) |
| misc.csv | The Bone Clutch | The Bone Clutch | Ổ Xương (The Bone Clutch) |
| misc.csv | The Cairn Pit | The Cairn Pit | Hố Mộ Đá (The Cairn Pit) |
| misc.csv | The Downfalls | The Downfalls | Thác Đổ (The Downfalls) |
| misc.csv | The Empty Quarter | The Empty Quarter | Khu Hoang Vắng (The Empty Quarter) |
| misc.csv | The Forgotten Halls | The Forgotten Halls | Đại Sảnh Lãng Quên (Forgotten Halls) |
| misc.csv | The Haunted Quarter | The Haunted Quarter | Khu Phố Ma Ám (Haunted Quarter) |
| misc.csv | The Luminous Arena | The Luminous Arena | Đấu Trường Rực Sáng (Luminous Arena) |
| misc.csv | The Rot Gardens | The Rot Gardens | Vườn Mục Rữa (The Rot Gardens) |
| misc.csv | The Ship Graveyard | The Ship Graveyard | Nghĩa Địa Tàu (The Ship Graveyard) |
| misc.csv | The Swarmstacks | The Swarmstacks | Tổ Bầy Đàn (The Swarmstacks) |
| misc.csv | The Temple Steppes\nvia\nThe Path of the Honored Dead | The Temple Steppes\nqua\nThe Path of the Honored Dead | Thảo Nguyên Đền Thờ (The Temple Steppes)\nqua\nLối Tử Sĩ Vinh Danh (Path of the Honored Dead) |
| misc.csv | To Crows Pass | Đến Crows Pass | Đến Đèo Quạ (Crows Pass) |
| misc.csv | To Echo Pass | Đến Echo Pass | Đến Đèo Vọng Âm (Echo Pass) |
| misc.csv | To Frosted Hills\nvia\nCrows Pass | Đến Frosted Hills\nqua\nCrows Pass | Đến Đồi Sương Giá (Frosted Hills)\nqua\nĐèo Quạ (Crows Pass) |
| misc.csv | To Haunted Quarter | Đến Haunted Quarter | Đến Khu Phố Ma Ám (Haunted Quarter) |
| misc.csv | To Imperial Camp | Đến Imperial Camp | Đến Trại Đế Quốc (Imperial Camp) |
| misc.csv | To Mapworks | Đến Mapworks | Đến Xưởng Bản Đồ (Mapworks) |
| misc.csv | To Ossean Wastes | Đến Ossean Wastes | Đến Hoang Mạc Ossean (Ossean Wastes) |
| misc.csv | To Path of the Honored Dead | Đến Path of the Honored Dead | Đến Lối Tử Sĩ Vinh Danh (Path of the Honored Dead) |
| misc.csv | To Plunder Cove | Đến Plunder Cove | Đến Vịnh Cướp Bóc (Plunder Cove) |
| misc.csv | To Rivenskull Gorge | Đến Rivenskull Gorge | Đến Hẻm Núi Sọ Vỡ (Rivenskull Gorge) |
| misc.csv | To Salt Barrens | Đến Salt Barrens | Đến Đồng Muối Hoang (The Salt Barrens) |
| misc.csv | To Sundered Battlefield | Đến Sundered Battlefield | Đến Chiến Trường Tan Vỡ (Sundered Battlefield) |
| misc.csv | To Swarm Point | Đến Swarm Point | Đến Ổ Bầy Đàn (Swarm Point) |
| misc.csv | To Tarroch's Rift | Đến Tarroch's Rift | Đến Khe Nứt Tarroch (Tarroch's Rift) |
| misc.csv | To Tarroch's Tomb | Đến Tarroch's Tomb | Đến Mộ Tarroch (Tarroch's Tomb) |
| misc.csv | To The Blightbogs | Đến The Blightbogs | Đến Đầm Lầy Úa Tàn (The Blightbogs) |
| misc.csv | To The Broken Mines | Đến The Broken Mines | Đến Khu Mỏ Vỡ Nát (The Broken Mines) |
| misc.csv | To The Broken Mines\nvia\nThe Minehead | Đến The Broken Mines\nqua\nThe Minehead | Đến Khu Mỏ Vỡ Nát (The Broken Mines)\nqua\nCửa Mỏ (The Minehead) |
| misc.csv | To The Emberscratch Mines | Đến The Emberscratch Mines | Đến Mỏ Emberscratch (The Emberscratch Mines) |
| misc.csv | To The Emberworks | Đến The Emberworks | Đến Xưởng Ember (The Emberworks) |
| misc.csv | To The Empty Quarter | Đến The Empty Quarter | Đến Khu Hoang Vắng (The Empty Quarter) |
| misc.csv | To The Forsaken Vaults | Đến The Forsaken Vaults | Đến Hầm Kho Bị Bỏ Rơi (The Forsaken Vaults) |
| misc.csv | To The Frosted Hills | Đến The Frosted Hills | Đến Đồi Sương Giá (The Frosted Hills) |
| misc.csv | To The Rotting Crypt of Madness | Đến The Rotting Crypt of Madness | Đến Hầm Mộ Mục Rữa Điên Loạn (Rotting Crypt of Madness) |
| misc.csv | To The Salt Barrens\nvia\nThe Empty Quarter | Đến The Salt Barrens\nqua\nThe Empty Quarter | Đến Đồng Muối Hoang (The Salt Barrens)\nqua\nKhu Hoang Vắng (The Empty Quarter) |
| misc.csv | To The Stygian Aerie | Đến The Stygian Aerie | Đến Tổ Chim U Minh (The Stygian Aerie) |
| misc.csv | To The Temple Steppes | Đến The Temple Steppes | Đến Thảo Nguyên Đền Thờ (The Temple Steppes) |
| misc.csv | To The Undercurrents | Đến The Undercurrents | Đến Dòng Chảy Ngầm (The Undercurrents) |
| misc.csv | To The Witherways | Đến The Witherways | Đến Lối Héo Tàn (The Witherways) |
| misc.csv | To Tower of the Moon | Đến Tower of the Moon | Đến Tháp Mặt Trăng (Tower of the Moon) |
| misc.csv | To Wellspring Treasury | Đến Wellspring Treasury | Đến Ngân Khố Nguồn Suối (The Wellspring Treasury) |
| misc.csv | Watchweald Approach | Watchweald Approach | Lối Vào Watchweald (Watchweald Approach) |
| misc.csv | Wellspring Approach | Wellspring Approach | Lối Vào Nguồn Suối (Wellspring Approach) |
| misc.csv | Widowmaker Woods | Widowmaker Woods | Rừng Góa Phụ (Widowmaker Woods) |
| monsters.csv | Embercraft Foreman\nTravel To Imperial Camp\n | Đốc công Embercraft\nĐi đến Imperial Camp\n | Đốc công Embercraft\nĐi đến Trại Đế Quốc (Imperial Camp)\n |
| monsters.csv | Embercraft Foreman\nTravel To The Estherian Enclave\n | Đốc công Embercraft\nĐi đến Estherian Enclave\n | Đốc công Embercraft\nĐi đến Thánh Địa Estherian (Estherian Enclave)\n |
| quests.csv | Enter the Emberworks | Vào Emberworks | Vào Xưởng Ember (The Emberworks) |
| ui.csv | Do you wish to travel to Cacklespit's Realm? | Bạn muốn đi tới Cacklespit's Realm? | Bạn muốn đi tới Cõi Cacklespit (Cacklespit's Realm)? |
| ui.csv | Do you wish to travel to The Blightbogs? | Bạn muốn đi tới The Blightbogs? | Bạn muốn đi tới Đầm Lầy Úa Tàn (The Blightbogs)? |
| ui.csv | Do you wish to travel to the Estherian Enclave? | Bạn muốn đi tới Estherian Enclave? | Bạn muốn đi tới Thánh Địa Estherian (Estherian Enclave)? |
| ui.csv | Do you wish to travel to the Imperial Camp? | Bạn muốn đi tới Imperial Camp? | Bạn muốn đi tới Trại Đế Quốc (Imperial Camp)? |

### Charge → Tích lũy (42)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | A focused surge of energy draws a foe into striking range. You gain a 20% chance to stun for 3 seconds for every \|c00ff9933Charge\|u you have, but the skill itself neither gains nor expends \|c00ff9933Charge\|u.  | Một luồng năng lượng tập trung kéo kẻ địch vào tầm đánh. Bạn được thêm 20% cơ hội choáng trong 3 s cho mỗi \|c00ff9933Charge\|u đang có, nhưng bản thân kỹ năng không tích cũng không tiêu \|c00ff9933Charge\|u.  | Một luồng năng lượng tập trung kéo kẻ địch vào tầm đánh. Bạn được thêm 20% cơ hội choáng trong 3 s cho mỗi \|c00ff9933Tích lũy\|u đang có, nhưng bản thân kỹ năng không tạo cũng không tiêu \|c00ff9933Tích lũy\|u.  |
| misc.csv | Discharging the energy from your suit into the earth causes a massive shockwave to expand outward, knocking back and weakening foes within 24 meters. \|cFFFF0000Tremor only does the listed damage when it uses one\|u \|c00ff9933Charge\|u. | Xả năng lượng từ bộ giáp xuống đất tạo ra sóng chấn động cực mạnh lan ra, hất văng và làm suy yếu kẻ địch trong 24 m. \|cFFFF0000Tremor chỉ gây sát thương ghi trên khi dùng một\|u \|c00ff9933Charge\|u. | Xả năng lượng từ bộ giáp xuống đất tạo ra sóng chấn động cực mạnh lan ra, hất văng và làm suy yếu kẻ địch trong 24 m. \|cFFFF0000Rung chấn chỉ gây sát thương ghi trên khi dùng một\|u \|c00ff9933Tích lũy\|u. |
| misc.csv | Enrage, dealing only critical strikes until charge bar is emptied. | Nổi cơn thịnh nộ, chỉ đánh chí mạng cho đến khi thanh charge cạn. | Nổi cơn thịnh nộ, chỉ đánh chí mạng cho đến khi thanh tích lũy cạn. |
| misc.csv | Enter a berserk state, always critting and dealign bonus crit damage. Each crit consumes some charge until the bar is empty | Vào trạng thái cuồng nộ, luôn chí mạng và gây thêm sát thương chí mạng. Mỗi đòn chí mạng tiêu một ít charge cho đến khi thanh cạn | Vào trạng thái cuồng nộ, luôn chí mạng và gây thêm sát thương chí mạng. Mỗi đòn chí mạng tiêu một ít tích lũy cho đến khi thanh cạn |
| misc.csv | Intense focus allows you to master your Charge, and channel it immediately into your Health and Mana pools, while conferring additional resistances to elemental damage. Bonuses are proportional to the amount of Charge consumed. | Sự tập trung cao độ giúp bạn làm chủ Charge, dồn ngay vào Máu và Mana, đồng thời tăng kháng sát thương nguyên tố. Phần thưởng tỉ lệ với lượng Charge đã tiêu. | Sự tập trung cao độ giúp bạn làm chủ Tích lũy, dồn ngay vào Máu và Mana, đồng thời tăng kháng sát thương nguyên tố. Phần thưởng tỉ lệ với lượng Tích lũy đã tiêu. |
| misc.csv | Lob a sticky bomb that adheres to an enemy, detonating on death.  The weight of the bomb slightly reduces attack and casting speeds.\n 1 Charge: 50% increased damage | Ném một quả bom dính bám vào kẻ địch, phát nổ khi nó chết. Sức nặng của bom làm giảm nhẹ tốc đánh và tốc thi triển.\n 1 Charge: tăng 50% sát thương | Ném một quả bom dính bám vào kẻ địch, phát nổ khi nó chết. Sức nặng của bom làm giảm nhẹ tốc đánh và tốc thi triển.\n 1 Tích lũy: tăng 50% sát thương |
| misc.csv | Lob a sticky bomb that adheres to an enemy, detonating on death.  The weight of the bomb slightly reduces attack and casting speeds.\n 1 \|c00ff9933Charge\|u: 50% increased damage | Ném một quả bom dính bám vào kẻ địch, phát nổ khi nó chết. Sức nặng của bom làm giảm nhẹ tốc đánh và tốc thi triển.\n 1 \|c00ff9933Charge\|u: tăng 50% sát thương | Ném một quả bom dính bám vào kẻ địch, phát nổ khi nó chết. Sức nặng của bom làm giảm nhẹ tốc đánh và tốc thi triển.\n 1 \|c00ff9933Tích lũy\|u: tăng 50% sát thương |
| misc.csv | The Railman's armor primes its ember core to split, emitting vast amounts of energy.  Gravitational bursts are generated as a side effect.  (Channeled Spell) (Does not consume charge meter) | Giáp của Railman kích lõi ember tách ra, phóng ra lượng năng lượng khổng lồ. Các vụ nổ trọng lực xuất hiện như tác dụng phụ. (Phép vận công) (Không tiêu thanh charge) | Giáp của Railman kích lõi ember tách ra, phóng ra lượng năng lượng khổng lồ. Các vụ nổ trọng lực xuất hiện như tác dụng phụ. (Phép vận công) (Không tiêu thanh tích lũy) |
| misc.csv | The ancient standard of your tribe imbues you and your allies with increased evasion, resistance to knockback, and increased charge gain while within its 9 meter influence. | Lá cờ cổ của bộ tộc ban cho bạn và đồng minh thêm né tránh, kháng hất văng và tăng tích charge khi ở trong phạm vi ảnh hưởng 9 m. | Lá cờ cổ của bộ tộc ban cho bạn và đồng minh thêm né tránh, kháng hất văng và tích lũy nhanh hơn khi ở trong phạm vi ảnh hưởng 9 m. |
| misc.csv | When you hit foes with a melee weapon, you have a chance to direct excess energy into your weapon and then discharge it during attacks over the next 10 seconds. While supercharged you gain additional \|c00ff9933Charge\|u. | Khi đánh trúng kẻ địch bằng vũ khí cận chiến, bạn có cơ hội dồn năng lượng dư vào vũ khí rồi xả ra trong các đòn đánh trong 10 s tiếp theo. Khi siêu nạp, bạn nhận thêm \|c00ff9933Charge\|u. | Khi đánh trúng kẻ địch bằng vũ khí cận chiến, bạn có cơ hội dồn năng lượng dư vào vũ khí rồi xả ra trong các đòn đánh trong 10 s tiếp theo. Khi siêu nạp, bạn nhận thêm \|c00ff9933Tích lũy\|u. |
| misc.csv | When you slay an enemy, you have a chance to absorb enough energy to fill your \|c00ff9933Charge\|u bar. This ability cannot trigger more often than once every three seconds. | Khi hạ một kẻ địch, bạn có cơ hội hấp thụ đủ năng lượng để làm đầy thanh \|c00ff9933Charge\|u. Khả năng này không kích hoạt quá một lần mỗi ba giây. | Khi hạ một kẻ địch, bạn có cơ hội hấp thụ đủ năng lượng để làm đầy thanh \|c00ff9933Tích lũy\|u. Khả năng này không kích hoạt quá một lần mỗi ba giây. |
| misc.csv | When you use \|c00ff9933Charge\|u for skills, you regain some of your Health. | Khi dùng \|c00ff9933Charge\|u cho kỹ năng, bạn hồi lại một ít Máu. | Khi dùng \|c00ff9933Tích lũy\|u cho kỹ năng, bạn hồi lại một ít Máu. |
| misc.csv | You call down burning cinders from the sky over a 15 meter radius, setting foes alight and increasing their susceptability to fire damage. Firestorm gains no \|c00ff9933Charge\|u. | Bạn gọi than hồng cháy rực từ trời xuống trong bán kính 15 m, đốt cháy kẻ địch và khiến chúng dễ chịu sát thương lửa hơn. Bão lửa không tích \|c00ff9933Charge\|u. | Bạn gọi than hồng cháy rực từ trời xuống trong bán kính 15 m, đốt cháy kẻ địch và khiến chúng dễ chịu sát thương lửa hơn. Bão lửa không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You call down shards of ice from the sky, pummeling foes within a 15 meter radius. Hailstorm gains no \|c00ff9933Charge\|u. | Bạn gọi những mảnh băng từ trời rơi xuống, dội vào kẻ địch trong bán kính 15 m. Hailstorm không tích \|c00ff9933Charge\|u. | Bạn gọi những mảnh băng từ trời rơi xuống, dội vào kẻ địch trong bán kính 15 m. Mưa đá không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You call forth an ice shield which reflects projectile missiles back at attackers. You also have a chance to gain 10% of your \|c00ff9933Charge Bar\|u when the shield is struck. The shield lasts for 10 seconds. | Bạn triệu hồi một khiên băng phản đạn về phía kẻ tấn công. Bạn cũng có cơ hội nhận 10% \|c00ff9933thanh Charge\|u khi khiên bị đánh trúng. Khiên tồn tại 10 s. | Bạn triệu hồi một khiên băng phản đạn về phía kẻ tấn công. Bạn cũng có cơ hội nhận 10% thanh \|c00ff9933Tích lũy\|u khi khiên bị đánh trúng. Khiên tồn tại 10 s. |
| misc.csv | You channel a potent blast of energy through your shield up to 6 meters away. Damage is derived from your shield's Armor value. Initial physical damage is tripled and the blast range is increased to 9 meters with one \|c00ff9933Charge\|u.  | Bạn dồn một luồng năng lượng mạnh qua khiên, xa tối đa 6 m. Sát thương dựa trên chỉ số Giáp của khiên. Với một \|c00ff9933Charge\|u, sát thương vật lý ban đầu tăng gấp ba và tầm nổ tăng lên 9 m.  | Bạn dồn một luồng năng lượng mạnh qua khiên, xa tối đa 6 m. Sát thương dựa trên chỉ số Giáp của khiên. Với một \|c00ff9933Tích lũy\|u, sát thương vật lý ban đầu tăng gấp ba và tầm nổ tăng lên 9 m.  |
| misc.csv | You create 4 giant pillars of intense flame that seek out and immolate nearby foes. Blazing Pillar is good at building \|c00ff9933Charge\|u. | Bạn tạo ra 4 cột lửa dữ dội tự tìm và thiêu rụi kẻ địch gần đó. Blazing Pillar tích \|c00ff9933Charge\|u rất tốt. | Bạn tạo ra 4 cột lửa dữ dội tự tìm và thiêu rụi kẻ địch gần đó. Cột lửa rực cháy tạo \|c00ff9933Tích lũy\|u rất tốt. |
| misc.csv | You deliver a powerful overhand swing. With enough \|c00ff9933Charge\|u built up, Ember Hammer also increases in damage and range, at the cost of 1 \|c00ff9933Charge\|u. | Bạn tung một cú vung qua đầu cực mạnh. Khi tích đủ \|c00ff9933Charge\|u, Ember Hammer tăng thêm sát thương và tầm đánh, tiêu tốn 1 \|c00ff9933Charge\|u. | Bạn tung một cú vung qua đầu cực mạnh. Khi có đủ \|c00ff9933Tích lũy\|u, Búa Ember tăng thêm sát thương và tầm đánh, tiêu tốn 1 \|c00ff9933Tích lũy\|u. |
| misc.csv | You deliver a powerful sidelong swing which channels ember energy into a wide, 270 degree arc, destroying shields. Ember Hammer does not gain \|c00ff9933Charge\|u. | Bạn tung một cú vung ngang cực mạnh, dồn năng lượng ember thành một cung rộng 270 độ, phá hủy khiên. Ember Hammer không tích \|c00ff9933Charge\|u. | Bạn tung một cú vung ngang cực mạnh, dồn năng lượng ember thành một cung rộng 270 độ, phá hủy khiên. Búa Ember không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You hurl a throwing glaive, slicing through your target, rebounding once to strike additional foes, and generating extra \|c00ff9933Charge\|u. | Bạn ném một chiếc glaive, xẻ qua mục tiêu, nảy lại một lần để đánh thêm kẻ địch, đồng thời tạo thêm \|c00ff9933Charge\|u. | Bạn ném một chiếc glaive, xẻ qua mục tiêu, nảy lại một lần để đánh thêm kẻ địch, đồng thời tạo thêm \|c00ff9933Tích lũy\|u. |
| misc.csv | You hurl three gouts of flame that ignite the ground for 3 seconds and sometimes cause foes to stumble in panic as they burn. Firebombs gain no \|c00ff9933Charge\|u. | Bạn ném ba luồng lửa đốt cháy mặt đất trong 3 s và đôi khi khiến kẻ địch đang cháy hoảng loạn loạng choạng. Bom lửa không tích \|c00ff9933Charge\|u. | Bạn ném ba luồng lửa đốt cháy mặt đất trong 3 s và đôi khi khiến kẻ địch đang cháy hoảng loạn loạng choạng. Bom lửa không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You hurl your glaive, generating a whirlwind that cuts through foes and saps their health. The sandstorm travels 20 meters and generates 1.5% of your charge bar \|c00ff9933Charge\|u for every enemy hit. | Bạn ném glaive, tạo ra một cơn lốc cắt xuyên kẻ địch và rút máu chúng. Bão cát đi xa 20 m và tạo 1,5% thanh \|c00ff9933Charge\|u cho mỗi kẻ địch trúng đòn. | Bạn ném glaive, tạo ra một cơn lốc cắt xuyên kẻ địch và rút máu chúng. Bão cát đi xa 20 m và tạo 1,5% thanh \|c00ff9933Tích lũy\|u cho mỗi kẻ địch trúng đòn. |
| misc.csv | You leap forward, slamming your melee weapon into the ground. Foes at the point of impact are damaged and slowed significantly. Onslaught gains half of normal \|c00ff9933Charge\|u. | Bạn nhảy tới, nện vũ khí cận chiến xuống đất. Kẻ địch ở điểm va chạm bị sát thương và bị làm chậm đáng kể. Onslaught chỉ tích một nửa \|c00ff9933Charge\|u bình thường. | Bạn nhảy tới, nện vũ khí cận chiến xuống đất. Kẻ địch ở điểm va chạm bị sát thương và bị làm chậm đáng kể. Tấn công dồn dập chỉ tạo một nửa \|c00ff9933Tích lũy\|u bình thường. |
| misc.csv | You lob a Flash-Bang Grenade, blinding enermies over a large area.\n\nIf you have one or more \|c00ff9933Charges\|u, affected enemies are blinded twice as long and suffer additional damage from all attacks, at the cost of one \|c00ff9933Charge\|u. | Bạn ném một quả Lựu đạn chớp sáng, làm mù kẻ địch trên diện rộng.\n\nNếu bạn có một hoặc nhiều \|c00ff9933Charge\|u, kẻ địch bị ảnh hưởng bị mù lâu gấp đôi và chịu thêm sát thương từ mọi đòn đánh, tiêu tốn một \|c00ff9933Charge\|u. | Bạn ném một quả Lựu đạn chớp sáng, làm mù kẻ địch trên diện rộng.\n\nNếu bạn có một hoặc nhiều \|c00ff9933Tích lũy\|u, kẻ địch bị ảnh hưởng bị mù lâu gấp đôi và chịu thêm sát thương từ mọi đòn đánh, tiêu tốn một \|c00ff9933Tích lũy\|u. |
| misc.csv | You lob a concussion grenade, which detonates over a large area.\n\nIf you have one or more \|c00ff9933Charges\|u, the Force Grenade adds +50% electric damage and stuns affected foes for two seconds, at the cost of one \|c00ff9933Charge\|u. | Bạn ném một quả lựu đạn chấn động, phát nổ trên diện rộng.\n\nNếu bạn có một hoặc nhiều \|c00ff9933Charge\|u, Lựu đạn lực thêm +50% sát thương điện và làm choáng kẻ địch bị ảnh hưởng trong hai giây, tiêu tốn một \|c00ff9933Charge\|u. | Bạn ném một quả lựu đạn chấn động, phát nổ trên diện rộng.\n\nNếu bạn có một hoặc nhiều \|c00ff9933Tích lũy\|u, Lựu đạn lực thêm +50% sát thương điện và làm choáng kẻ địch bị ảnh hưởng trong hai giây, tiêu tốn một \|c00ff9933Tích lũy\|u. |
| misc.csv | You lob a grenade, which shocks and stuns enemies in a 4 meter radius. Consumes one \|c00ff9933Charge\|u for two additional grenades. | Bạn ném một quả lựu đạn gây sốc và choáng kẻ địch trong bán kính 4 m. Tiêu một \|c00ff9933Charge\|u để ném thêm hai quả. | Bạn ném một quả lựu đạn gây sốc và choáng kẻ địch trong bán kính 4 m. Tiêu một \|c00ff9933Tích lũy\|u để ném thêm hai quả. |
| misc.csv | You lob a naphtha grenade, filling a large area with fire for 5 seconds.  Enemies continue taking damage until they leave the area.\n\nIf you have one or more \|c00ff9933Charges\|u, the Fire Grenade affects a larger area and deals 50% more damage, at the cost of one \|c00ff9933Charge\|u. | Bạn ném một quả lựu đạn naphtha, phủ lửa lên một vùng rộng trong 5 s. Kẻ địch tiếp tục chịu sát thương cho đến khi rời vùng.\n\nNếu bạn có một hoặc nhiều \|c00ff9933Charge\|u, Lựu đạn lửa ảnh hưởng vùng rộng hơn và gây thêm 50% sát thương, tiêu tốn một \|c00ff9933Charge\|u. | Bạn ném một quả lựu đạn naphtha, phủ lửa lên một vùng rộng trong 5 s. Kẻ địch tiếp tục chịu sát thương cho đến khi rời vùng.\n\nNếu bạn có một hoặc nhiều \|c00ff9933Tích lũy\|u, Lựu đạn lửa ảnh hưởng vùng rộng hơn và gây thêm 50% sát thương, tiêu tốn một \|c00ff9933Tích lũy\|u. |
| misc.csv | You overload your armor's circuits to project a nova of Ember energy, electrocuting up to 5 foes in a 6 meter radius around you. Overload uses all available \|c00ff9933Charges\|u to increase its damage by 50% per \|c00ff9933Charge\|u. | Bạn làm quá tải mạch giáp để phóng ra một vụ nổ năng lượng Ember, giật điện tối đa 5 kẻ địch trong bán kính 6 m quanh bạn. Overload dùng mọi \|c00ff9933Charge\|u hiện có, tăng sát thương 50% cho mỗi \|c00ff9933Charge\|u. | Bạn làm quá tải mạch giáp để phóng ra một vụ nổ năng lượng Ember, giật điện tối đa 5 kẻ địch trong bán kính 6 m quanh bạn. Quá tải dùng mọi \|c00ff9933Tích lũy\|u hiện có, tăng sát thương 50% cho mỗi \|c00ff9933Tích lũy\|u. |
| misc.csv | You perform a devastating uppercut that inflicts heavy damage on a single target. With each successive hit, you grow in power. Raze does not generate \|c00ff9933Charge\|u. | Bạn tung một cú móc ngược hủy diệt gây sát thương nặng lên một mục tiêu. Mỗi đòn trúng liên tiếp, bạn mạnh thêm. Raze không tạo \|c00ff9933Charge\|u. | Bạn tung một cú móc ngược hủy diệt gây sát thương nặng lên một mục tiêu. Mỗi đòn trúng liên tiếp, bạn mạnh thêm. San bằng không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You share a percentage of your \|c00ff9933Charge\|u benefits with all pets and allies within 16 meters, and you gain the same percentage as an additional bonus to your own benefits. | Bạn chia sẻ một phần trăm lợi ích \|c00ff9933Charge\|u với mọi thú cưng và đồng minh trong 16 m, và bạn nhận thêm chính phần trăm đó vào lợi ích của mình. | Bạn chia sẻ một phần trăm lợi ích \|c00ff9933Tích lũy\|u với mọi thú cưng và đồng minh trong 16 m, và bạn nhận thêm chính phần trăm đó vào lợi ích của mình. |
| misc.csv | You smash enemies in front of you, stunning them, slowing their attacks and knocking them back. Damage is equal to 5 times your shield's Armor value. Each \|c00ff9933Charge\|u you currently have provides an additional 10% damage bonus.  | Bạn đập kẻ địch trước mặt, làm choáng, làm chậm đòn đánh và hất văng chúng. Sát thương bằng 5 lần chỉ số Giáp của khiên. Mỗi \|c00ff9933Charge\|u đang có cho thêm 10% sát thương. | Bạn đập kẻ địch trước mặt, làm choáng, làm chậm đòn đánh và hất văng chúng. Sát thương bằng 5 lần chỉ số Giáp của khiên. Mỗi \|c00ff9933Tích lũy\|u đang có cho thêm 10% sát thương. |
| misc.csv | You summon a concentrated thunderstorm at a target location, which blasts foes within 7 meters for the duration of its existence. Thunder Locus does not build \|c00ff9933Charge\|u. | Bạn triệu hồi một cơn giông tập trung tại vị trí mục tiêu, đánh kẻ địch trong 7 m suốt thời gian tồn tại. Tâm sấm không tích \|c00ff9933Charge\|u. | Bạn triệu hồi một cơn giông tập trung tại vị trí mục tiêu, đánh kẻ địch trong 7 m suốt thời gian tồn tại. Tâm sấm không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You summon an enormous mace of fire that channels the energy of your weapons, stunning foes in a 5 meter arc and setting them ablaze. Magma Mace does not build \|c00ff9933Charge\|u. | Bạn triệu hồi một cây chùy lửa khổng lồ dẫn năng lượng của vũ khí, làm choáng kẻ địch trong cung 5 m và đốt cháy chúng. Chùy dung nham không tích \|c00ff9933Charge\|u. | Bạn triệu hồi một cây chùy lửa khổng lồ dẫn năng lượng của vũ khí, làm choáng kẻ địch trong cung 5 m và đốt cháy chúng. Chùy dung nham không tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You sweep your glaive in a 360 degree arc, knocking back and stunning foes within 4 meters, while generating additional \|c00ff9933Charge\|u for each enemy struck. | Bạn quét glaive theo vòng 360 độ, hất văng và làm choáng kẻ địch trong 4 m, đồng thời tạo thêm \|c00ff9933Charge\|u cho mỗi kẻ địch trúng đòn. | Bạn quét glaive theo vòng 360 độ, hất văng và làm choáng kẻ địch trong 4 m, đồng thời tạo thêm \|c00ff9933Tích lũy\|u cho mỗi kẻ địch trúng đòn. |
| misc.csv | You tap into your armor's energy to project an electrical burst in a 5 meter radius. This electrical surge generates charge for each enemy that is struck, up to five per field. | Bạn khai thác năng lượng giáp để phóng ra một luồng điện bán kính 5 m. Luồng điện tạo charge cho mỗi kẻ địch trúng đòn, tối đa năm mỗi trường. | Bạn khai thác năng lượng giáp để phóng ra một luồng điện bán kính 5 m. Luồng điện tạo tích lũy cho mỗi kẻ địch trúng đòn, tối đa năm mỗi trường. |
| misc.csv | You tear into all enemies directly in front of you, leaving them bleeding for 6 seconds. Base range is 2.7 meters within a 120 degree arc. Eviscerate has a 67% \|c00ff9933Charge\|u rate penalty. | Bạn xé toạc mọi kẻ địch ngay trước mặt, khiến chúng chảy máu trong 6 s. Tầm cơ bản 2,7 m trong cung 120 độ. Eviscerate bị phạt 67% tốc độ tích \|c00ff9933Charge\|u. | Bạn xé toạc mọi kẻ địch ngay trước mặt, khiến chúng chảy máu trong 6 s. Tầm cơ bản 2,7 m trong cung 120 độ. Moi ruột bị phạt 67% tốc độ tạo \|c00ff9933Tích lũy\|u. |
| misc.csv | You tear into all enemies directly in front of you, slashing 3 times. Eviscerate attacks gain half of normal \|c00ff9933Charge\|u. | Bạn xé toạc mọi kẻ địch ngay trước mặt, chém 3 lần. Đòn Eviscerate chỉ tích một nửa \|c00ff9933Charge\|u bình thường. | Bạn xé toạc mọi kẻ địch ngay trước mặt, chém 3 lần. Đòn Moi ruột chỉ tạo một nửa \|c00ff9933Tích lũy\|u bình thường. |
| misc.csv | Your expertise with \|c00ff9933Charge\|u lets you gain it faster, and retain it longer. | Sự thành thạo \|c00ff9933Charge\|u giúp bạn tích nhanh hơn và giữ lâu hơn. | Sự thành thạo \|c00ff9933Tích lũy\|u giúp bạn tích nhanh hơn và giữ lâu hơn. |
| misc.csv | Your feral nature grows more powerful and harder to suppress, increasing the duration of your Frenzy states (acquired from filling the \|c00ff9933Charge\|u Bar). | Bản năng hoang dã của bạn mạnh hơn và khó kìm nén hơn, tăng thời gian trạng thái Cuồng nộ (có được khi làm đầy thanh \|c00ff9933Charge\|u). | Bản năng hoang dã của bạn mạnh hơn và khó kìm nén hơn, tăng thời gian trạng thái Cuồng nộ (có được khi làm đầy thanh \|c00ff9933Tích lũy\|u). |
| misc.csv | Your ferocity in combat enables you to more frequently strike with two weapons at once. When you successfully execute, you gain \|c00ff9933Charge\|u more quickly for a short period of time. | Sự hung tợn trong chiến đấu giúp bạn đánh bằng hai vũ khí cùng lúc thường xuyên hơn. Khi kết liễu thành công, bạn tích \|c00ff9933Charge\|u nhanh hơn trong thời gian ngắn. | Sự hung tợn trong chiến đấu giúp bạn đánh bằng hai vũ khí cùng lúc thường xuyên hơn. Khi kết liễu thành công, bạn tạo \|c00ff9933Tích lũy\|u nhanh hơn trong thời gian ngắn. |
| misc.csv | Your weapon crushes foes it strikes, creating 4 flaming splinters that seek out enemies within 5 meters. If available, a \|c00ff9933Charge\|u is consumed to generate two additional blasts. | Vũ khí của bạn nghiền nát kẻ địch nó đánh trúng, tạo ra 4 mảnh vụn rực lửa tự tìm kẻ địch trong 5 m. Nếu có, một \|c00ff9933Charge\|u sẽ được tiêu để tạo thêm hai vụ nổ. | Vũ khí của bạn nghiền nát kẻ địch nó đánh trúng, tạo ra 4 mảnh vụn rực lửa tự tìm kẻ địch trong 5 m. Nếu có, một \|c00ff9933Tích lũy\|u sẽ được tiêu để tạo thêm hai vụ nổ. |
| world.csv | Enter a focused state, adding further critical hit, dodge, and bonuses as long as the wanderer is fully charged | Vào trạng thái tập trung, tăng thêm chí mạng, né tránh và các phần thưởng khác chừng nào nhân vật còn đầy charge | Vào trạng thái tập trung, tăng thêm chí mạng, né tránh và các phần thưởng khác chừng nào nhân vật còn đầy tích lũy |

### lẫn với Bất động (1)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | A shock incapacitates enemies for a short time. | Một cú sốc làm kẻ địch bất động trong thời gian ngắn. | Sốc làm kẻ địch mất khả năng hành động trong thời gian ngắn. |

### Charge chưa dịch (3)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | Absorbs all nearby railman charge | Hấp thụ mọi charge railman gần đó | Hấp thụ mọi điện tích Railman gần đó |
| misc.csv | Spawn a railman charge | Tạo một charge railman | Tạo một điện tích Railman |
| world.csv | Gain Faster Charge Rate After Execute | Tích charge nhanh hơn sau khi kết liễu | Tích lũy nhanh hơn sau khi kết liễu |

### thống nhất Block (6)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | Increases the chance to block with a shield.  Only one Blocking spell may be equipped at a time. | Tăng tỉ lệ chặn đòn bằng khiên. Mỗi lúc chỉ trang bị được một phép Đỡ đòn. | Tăng tỉ lệ đỡ đòn bằng khiên. Mỗi lúc chỉ trang bị được một phép Đỡ đòn. |
| misc.csv | You route electrical energy from your armor through your shield, providing a chance to stun enemies when you block their attacks. | Bạn dẫn năng lượng điện từ giáp qua khiên, cho cơ hội làm choáng kẻ địch khi bạn chặn đòn của chúng. | Bạn dẫn năng lượng điện từ giáp qua khiên, cho cơ hội làm choáng kẻ địch khi bạn đỡ đòn của chúng. |
| monsters.csv | Armored - Blocks Until Armor Is Destroyed | Bọc giáp - Chặn đòn cho đến khi giáp bị phá | Bọc giáp - Đỡ đòn cho đến khi giáp bị phá |
| monsters.csv | Blocks Attacks until Plates are Destroyed | Chặn đòn cho đến khi giáp tấm bị phá | Đỡ đòn cho đến khi giáp tấm bị phá |
| monsters.csv | Champion Beast - Blocks Attacks until Plates are Destroyed | Quái thú tinh anh - Chặn đòn cho đến khi giáp tấm bị phá | Quái thú tinh anh - Đỡ đòn cho đến khi giáp tấm bị phá |
| monsters.csv | Crab - Can Block Attacks - Interrupt Immune - Knockback Immune | Cua - Có thể chặn đòn - Miễn ngắt đòn - Miễn hất văng | Cua - Có thể đỡ đòn - Miễn ngắt đòn - Miễn hất văng |

### chưa dịch (1)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | King's Mail Cervelliere | King's Mail Cervelliere | Mũ chỏm lưới của vua |

### tên kỹ năng chưa dịch (1)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | You have a passive 15% chance on being struck to gain a burst of speed, granting you the ability to attack faster or escape safely.  Once triggered, Adrenaline Rush has a 10 second cooldown. | Bạn có 15% cơ hội bị động khi bị đánh trúng để bộc phát tốc độ, giúp đánh nhanh hơn hoặc thoát thân an toàn. Sau khi kích hoạt, Adrenaline Rush có thời gian hồi 10 s. | Bạn có 15% cơ hội bị động khi bị đánh trúng để bộc phát tốc độ, giúp đánh nhanh hơn hoặc thoát thân an toàn. Sau khi kích hoạt, Adrenaline dâng trào có thời gian hồi 10 s. |

### Charge → Tích lũy, tên kỹ năng chưa dịch (1)

| File | English | Trước | Sau |
|---|---|---|---|
| misc.csv | Your armor projects Ember energy, creating a forcefield around you, and a half-strength forcefield around allies. Once the forcefield absorbs its maximum damage it dissipates, removing all benefits.\nForcefield uses all available \|c00ff9933Charges\|u to increase damage absorbtion by 50% per \|c00ff9933Charge\|u. | Giáp của bạn phóng năng lượng Ember, tạo một trường lực quanh bạn và một trường lực nửa sức quanh đồng minh. Khi trường lực hấp thụ đủ sát thương tối đa, nó tan biến, mất mọi lợi ích.\nForcefield dùng mọi \|c00ff9933Charge\|u hiện có, tăng khả năng hấp thụ sát thương 50% cho mỗi \|c00ff9933Charge\|u. | Giáp của bạn phóng năng lượng Ember, tạo một trường lực quanh bạn và một trường lực nửa sức quanh đồng minh. Khi trường lực hấp thụ đủ sát thương tối đa, nó tan biến, mất mọi lợi ích.\nTrường lực dùng mọi \|c00ff9933Tích lũy\|u hiện có, tăng khả năng hấp thụ sát thương 50% cho mỗi \|c00ff9933Tích lũy\|u. |

### thống nhất Knockback (11)

| File | English | Trước | Sau |
|---|---|---|---|
| skill_desc.csv | Blast radius increased to 5 meters. Increased Knockback. | Bán kính nổ tăng lên 5 m. Tăng đẩy lùi. | Bán kính nổ tăng lên 5 m. Tăng hất văng. |
| skill_desc.csv | Blast radius increased to 6 meters. Increased Knockback. | Bán kính nổ tăng lên 6 m. Tăng đẩy lùi. | Bán kính nổ tăng lên 6 m. Tăng hất văng. |
| skill_desc.csv | Blast radius increased to 7 meters. Increased Knockback. | Bán kính nổ tăng lên 7 m. Tăng đẩy lùi. | Bán kính nổ tăng lên 7 m. Tăng hất văng. |
| skill_desc.csv | Blasts all nearby foes with a shockwave that damages and knocks them back\n | Đánh mọi kẻ địch gần đó bằng sóng xung kích gây sát thương và đẩy lùi\n | Đánh mọi kẻ địch gần đó bằng sóng xung kích gây sát thương và hất văng\n |
| skill_desc.csv | Knockback added. Blindness extended to 5 seconds. Allows use of all weapon-based abilities. | Thêm đẩy lùi. Mù kéo dài tới 5 s. Cho phép dùng mọi kỹ năng dựa trên vũ khí. | Thêm hất văng. Mù kéo dài tới 5 s. Cho phép dùng mọi kỹ năng dựa trên vũ khí. |
| skill_desc.csv | You are immune to knockback and slowing effects while casting Ravage | Bạn miễn nhiễm đẩy lùi và làm chậm khi dùng Tàn phá | Bạn miễn nhiễm hất văng và làm chậm khi dùng Tàn phá |
| stats.csv | +[VALUE] Knockback | +[VALUE] Đẩy lùi | +[VALUE] Hất văng |
| stats.csv | -[VALUE]% Knock Back Resistance | -[VALUE]% Kháng đẩy lùi | -[VALUE]% Kháng hất văng |
| stats.csv | -[VALUE]% Knock Back Resistance for [DURATION] | -[VALUE]% Kháng đẩy lùi trong [DURATION] | -[VALUE]% Kháng hất văng trong [DURATION] |
| stats.csv | [VALUE]% Knock Back Resistance | [VALUE]% Kháng đẩy lùi | [VALUE]% Kháng hất văng |
| stats.csv | [VALUE]% Knock Back Resistance for [DURATION] | [VALUE]% Kháng đẩy lùi trong [DURATION] | [VALUE]% Kháng hất văng trong [DURATION] |

### lặp từ, câu máy móc (2)

| File | English | Trước | Sau |
|---|---|---|---|
| stats.csv | Time until \|c00ff9933Charge\|u decay reduced by [VALUE] seconds | Thời gian trước khi \|c00ff9933Tích lũy\|u suy giảm giảm [VALUE] s | \|c00ff9933Tích lũy\|u bắt đầu suy giảm sớm hơn [VALUE] s |
| stats.csv | Time until \|c00ff9933Charge\|u decay reduced by [VALUE] seconds for [DURATION] | Thời gian trước khi \|c00ff9933Tích lũy\|u suy giảm giảm [VALUE] s trong [DURATION] | \|c00ff9933Tích lũy\|u bắt đầu suy giảm sớm hơn [VALUE] s trong [DURATION] |

### rút gọn nhãn (1)

| File | English | Trước | Sau |
|---|---|---|---|
| ui.csv | Pet in town | Thú cưng đang ở thị trấn | Thú cưng ở thị trấn |

### câu máy móc (1)

| File | English | Trước | Sau |
|---|---|---|---|
| ui.csv | This room is no longer available. Ask your friend for a new invitation. | Phòng này không còn nữa. Hãy xin bạn của bạn lời mời mới. | Phòng này không còn nữa. Hãy nhờ bạn bè gửi lời mời mới. |

