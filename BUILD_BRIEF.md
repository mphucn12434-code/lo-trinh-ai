# BUILD_BRIEF: website khoá học

Ngày chốt: 21/12/2026. Người dùng: một người học, giao diện tiếng Việt, dùng trên PC và máy tính bảng.

## 1. Stack

**HTML, CSS và JavaScript thuần (ES modules), không framework, không bước build bắt buộc.** Dữ liệu là các file JSON và chỉ có một người dùng, nên trình duyệt đọc thẳng JSON và dựng trang; thêm module là thêm file, không sửa mã. Site chạy trên mọi máy chủ tĩnh (kể cả `python -m http.server`) và không có phụ thuộc nào phải cài hay cập nhật.

Thay đổi so với đề gốc theo yêu cầu ngày 21/12/2026 lúc 16:55: thêm **đăng nhập Google và lưu lộ trình lên tài khoản**. Cách làm: Firebase Authentication và Firestore ở gói miễn phí, nạp từ CDN chỉ khi `site/config.js` có cấu hình. Site vẫn là site tĩnh, không có backend tự viết. Chưa đăng nhập thì tiến độ lưu ở `localStorage`.

## 2. Ý tưởng giao diện

Chủ thể là một cuốn vở học của sinh viên Việt Nam: giấy ô ly, **mực xanh** để viết, **bút đỏ** để chấm, **bút chì** cho phần còn dự kiến. "Lộ trình" được vẽ đúng nghĩa đen là một tuyến đường: nét liền là tám khối lõi, nét đứt rẽ nhánh là bảy nhánh, hình thoi đỏ là mốc thi.

- Màu (theo `anti-ai-color`): hue neo 262 lấy từ mực xanh học sinh. Posture full palette với bốn vai: `ink` (chữ), `line` (mực xanh: tuyến lõi, link, nút chính, focus), `mark` (bút đỏ: thứ đã xong, điểm số, mốc thi), `pencil` (bút chì: nhánh, phần chưa soạn). Không làm chế độ tối vì chưa được yêu cầu.
- Chữ (theo `anti-ai-type`): Archivo Variable cho tiêu đề và giao diện, dùng bản hẹp cho mã module như số tuyến trên biển chỉ đường; Literata Variable cho văn bản đọc dài; JetBrains Mono chỉ cho code. Cả ba có subset `vietnamese` và được tự host trong `site/fonts/`.

## 3. Nguyên tắc giao diện kiểm tra được

| # | Nguyên tắc | Rút từ | Cách kiểm |
| --- | --- | --- | --- |
| 1 | Chỉ ba họ font nói trên, hai độ đậm 400 và 600, không chữ nghiêng, `font-synthesis: none`. | anti-ai-type, hallmark | `tools/check_design.py`; `tools/test_site.py` |
| 2 | Mọi font có glyph tiếng Việt; chuỗi `ẶẪỄỖỢỮ ặẫễỗợữ Đđ Ưư Ơơ` không rơi về font dự phòng, dấu không chạm dòng trên. | anti-ai-type | `tools/test_site.py` và ảnh `chu-tieng-viet.png` |
| 3 | Chữ thân từ 16px, không chữ nào dưới 13px, dòng đọc 45 đến 75 ký tự. | anti-ai-type, impeccable, taste-skill | `tools/test_site.py` |
| 4 | Mọi màu là token OKLCH khai báo ở `:root`; không literal màu ngoài khối token; không trắng, đen tuyệt đối; neutral có tint. | anti-ai-color, hallmark (Floor 1) | `tools/check_design.py` |
| 5 | Màu đỏ `mark` chỉ dùng cho thứ đã chấm hoặc đã xong và mốc thi; không dùng để trang trí. | anti-ai-color (posture) | Đọc các chỗ dùng `--color-mark` trong CSS |
| 6 | Tương phản: chữ thân từ 4.5:1, chữ lớn, icon, viền ô nhập và focus từ 3:1. | anti-ai-color (sàn) | Script `oklch_check` của skill; thấp nhất đo được 5.07:1 |
| 7 | Không gradient, không bóng đổ, không blur, không thẻ trong thẻ, không thanh màu một bên; phân tách bằng đường kẻ 1px. | anti-ai-color, hallmark (Floor 11) | `tools/check_design.py` |
| 8 | Không eyebrow, không nhãn chữ hoa giãn, không tô riêng một từ trong tiêu đề, không nối siêu dữ liệu bằng dấu chấm giữa, không mũi tên gắn vào chữ của link. | frontend-design, hallmark (Floor 9, 10), taste-skill | `tools/check_design.py` và đọc mã dựng trang |
| 9 | Cấu trúc là thông tin: số thứ tự chỉ dùng cho bài học có thứ tự thật; nét liền, nét đứt và hình thoi trên tuyến mang đúng nghĩa lõi, nhánh, mốc thi. | frontend-design | Đối chiếu trang Lộ trình với `content/index.json` |
| 10 | Chuyển động chỉ đáp lại thao tác (mở gợi ý, lời giải), dưới 200ms, ease-out, chỉ `opacity` và `transform`; không hiệu ứng lúc tải trang; tắt hết khi `prefers-reduced-motion`. | emil-design-eng, hallmark (Floor 2, 7), frontend-design | `tools/check_design.py` |
| 11 | Mọi phần tử tương tác có `:focus-visible` rõ, vùng chạm từ 44px, dùng được bằng bàn phím, có link bỏ qua. | hallmark (Floor 6), frontend-design | `tools/test_site.py` |
| 12 | Câu chữ: nút nêu đúng hành động (Đánh dấu đã học, Xem lời giải, Chấm điểm); trạng thái rỗng và lỗi nói việc cần làm; không khẩu hiệu. | taste-copywriting, frontend-design | Đọc các chuỗi trong `site/js/app.js` |
| 13 | Không cuộn ngang từ 390px đến 1280px; cột đọc không rộng thêm khi màn hình rộng; selection, caret, scrollbar theo bảng màu. | hallmark (Floor 4, 14), anti-ai-color | `tools/test_site.py`, `tools/check_design.py` |

Chỗ không theo skill, có lý do: dữ liệu font và màu theo ngành của `ui-ux-pro-max` không được dùng vì trái với `anti-ai-type` và `anti-ai-color`; `hallmark` yêu cầu chạy `sloplint.mjs` nhưng script đó chưa được rà từng dòng nên chưa chạy.

## 4. Trang và chức năng

| Trang | Địa chỉ | Nội dung |
| --- | --- | --- |
| Lộ trình | `#/` | Lộ trình chung: tuyến 8 khối lõi và 4 mốc thi theo thời gian; phần trăm hoàn thành; nút Học tiếp; bảng đúc kết khối nào dùng cho cuộc thi nào (thay đổi 21/12/2026: nhánh chuyển sang mục Cuộc thi) |
| Cuộc thi | `#/cuoc-thi`, `#/cuoc-thi/<id>` | Danh sách cuộc thi theo nhóm định kỳ và bất thường, mỗi dòng là link rõ màu kèm mức, thời điểm, mã nhánh, phần trăm; trang riêng từng cuộc: nhánh cần học thêm với ô "Học nhánh này", bảng bài của từng nhánh hiện sẵn, điều đã biết, kênh theo dõi; nút chọn dự cuộc thi. Không liệt kê khối lõi vì mọi khối lõi đều bắt buộc (01/01/2027) |
| Hướng dẫn học | `#/huong-dan` | Cách học một bài, kết thúc module, nhịp giờ mỗi tuần tính từ `index.json`, cách dùng nhánh cuộc thi; nội dung ở `content/guide.json` |
| Module | `#/module/K1` | Mục tiêu, thông tin, sản phẩm, rubric, danh sách bài, bài kiểm tra 10 câu chấm ngay. Module chưa soạn hiện dàn bài dự kiến |
| Bài học | `#/bai/K1-B01` | Ý cần học, nguồn chính, đọc mở rộng, bài tập của nguồn, bài tập tự soạn (gợi ý và lời giải ẩn), tự kiểm tra, đánh dấu đã học, bài kế tiếp |
| Tiến độ | `#/tien-do` | Tổng và từng module, điểm kiểm tra, tài khoản, tải và nạp bản sao lưu |
| Tìm | `#/tim?q=...` | Tìm không dấu trong tên bài, mục tiêu, ý cần học; lọc theo khối lõi, nhánh hoặc từng module |

## 5. Tiêu chí nghiệm thu

Kết quả chạy ngày 21/12/2026: `tools/test_site.py` 48/48, `tools/check_design.py` 0 lỗi, `tools/test_store.mjs` đạt, `tools/test_cloud_mock.py` đạt.

- [x] Lộ trình chung hiện đủ 8 khối và 4 mốc thi đúng thứ tự thời gian; mục Cuộc thi hiện đủ 7 nhánh và mọi cuộc thi trong `content/contests.json`.
- [x] Thanh trên có mục Hướng dẫn học và mục Cuộc thi; mỗi cuộc thi có trang riêng.
- [x] Đánh dấu hoàn thành bài và bài tập; tải lại trang vẫn còn.
- [x] Nút bài kế tiếp; bài cuối dẫn tới bài kiểm tra.
- [x] Nhánh tách riêng ở mục Cuộc thi, gom theo cuộc thi; tìm kiếm; lọc kết quả theo khối lõi, nhánh hoặc module.
- [x] Phần trăm hoàn thành tính theo giờ, trên khối lõi và các nhánh đã chọn.
- [x] Link nguồn mở tab mới; có nhãn cho nguồn cần tài khoản và link chưa xác minh.
- [x] Gợi ý và lời giải ẩn mặc định, bấm mới hiện; mã lời giải đọc từ `content/solutions/`.
- [x] Bài kiểm tra cuối module chấm ngay, có giải thích từng câu.
- [x] Dữ liệu đọc từ JSON; thêm một module bằng file JSON thì trang hiện module đó mà không sửa mã site.
- [x] Site tĩnh; font đủ dấu tiếng Việt; không cuộn ngang ở 390, 768, 820, 1280px.
- [x] Gộp tiến độ giữa hai máy: mục sửa sau cùng thắng (kiểm thử bằng Node).
- [x] Luồng đăng nhập, kéo về, gộp, đẩy lên, đăng xuất chạy đúng với Firebase giả lập.
- [ ] Đăng nhập Google thật và đồng bộ qua Firestore thật: **chưa thử**, cần project Firebase của người dùng (xem `docs/DANG_NHAP_GOOGLE.md`).
- [ ] Chạy thử trên máy tính bảng thật: chưa làm, mới thử ở khung nhìn 820 × 1180 trên trình duyệt headless.
