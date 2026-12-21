# PROGRESS

Cập nhật lần cuối: 21/12/2026, cuối giai đoạn 3.

## Giai đoạn

| Giai đoạn | Nội dung | Trạng thái |
| --- | --- | --- |
| 1 | Chuẩn bị, khảo sát skill thiết kế (SKILLS.md) | xong |
| 2 | content/index.json và module K1 đầy đủ | xong |
| 3 | BUILD_BRIEF.md, website với dữ liệu K1, chạy thử | xong, đang chờ người dùng xem |
| 4 | K2–K8 rồi R1–R7 | chưa làm |
| 5 | Kiểm tra toàn bộ, build site, REPORT.md | chưa làm |

## Quyết định của người dùng (21/12/2026)

- 16:09: không cần chờ duyệt SKILLS.md; skill thiết kế chọn theo số sao; làm tiếp tự động.
- 16:55: website phải cho đăng nhập bằng Google và lưu lộ trình học. Thay cho ràng buộc "không đăng nhập" trong BRIEF.md.
- 16:59: bài kiểm tra cuối module giữ dạng trắc nghiệm chấm tự động; bài tập từng bài là tự luận và lập trình tự chấm theo rubric. Tiếp tục theo cách đang làm.

## Module

| Mã | Tên | Giờ chốt | Trạng thái |
| --- | --- | --- | --- |
| K1 | Python nền tảng | 110 | xong: 27 bài, 110 giờ, 81 bài tập, 81 lời giải đã chạy đúng, quiz 10 câu |
| K2 | Dòng lệnh, Git, GitHub | 25 | chưa làm (đã có dàn bài 9 bài trong index.json) |
| K3 | Dữ liệu và tư duy tính toán | 60 | chưa làm (dàn bài 15 bài) |
| K4 | Dựng ứng dụng và triển khai | 70 | chưa làm (dàn bài 20 bài) |
| K5 | Học máy cơ bản | 110 | chưa làm (dàn bài 27 bài) |
| K6 | Học sâu cơ bản | 60 | chưa làm (dàn bài 14 bài) |
| K7 | Ứng dụng LLM và AI agent | 70 | chưa làm (dàn bài 16 bài) |
| K8 | Demo, thuyết trình, an toàn cho ứng dụng AI | 40 | chưa làm (dàn bài 11 bài) |
| R1 | Dữ liệu Trái đất và khí hậu | 15 | chưa làm (dàn bài 5 bài) |
| R2 | Ý tưởng, mô hình kinh doanh, hồ sơ đề xuất | 25 | chưa làm (dàn bài 7 bài) |
| R3 | Fintech và trải nghiệm khách hàng ngân hàng | 20 | chưa làm (dàn bài 8 bài) |
| R4 | Công cụ AI và viết prompt | 10 | chưa làm (dàn bài 3 bài) |
| R5 | An ninh mạng, tấn công và phòng thủ hệ thống AI | 40 | chưa làm (dàn bài 10 bài) |
| R6 | Đóng gói bằng container | 12 | chưa làm (dàn bài 5 bài) |
| R7 | Tối ưu độ chính xác và tốc độ suy luận | 20 | chưa làm (dàn bài 6 bài) |

## Skill thiết kế

- Đã chép vào `.claude/skills/`: ui-ux-pro-max, hallmark, 7 skill của emilkowalski/skills, taste-copywriting. Xem `.claude/skills/VENDORED.md`.
- Chưa cài (có hook tự chạy hoặc tải binary): taste-skill (skill chính), impeccable. Lệnh cài ở SKILLS.md mục 6.

## Website

- Mã ở `site/`. Chạy: `python -m http.server 8765` ở gốc dự án, mở http://localhost:8765/site/.
- Nghiệm thu ngày 21/12/2026: `tools/test_site.py` 48/48, `tools/check_design.py` 0 lỗi, `tools/test_store.mjs` đạt, `tools/test_cloud_mock.py` đạt.
- Chưa làm: đăng nhập Google với Firebase thật (cần người dùng tạo project theo `docs/DANG_NHAP_GOOGLE.md`); thử trên máy tính bảng thật; triển khai lên mạng (chưa được yêu cầu).

## Giả định và giới hạn đã biết

- Thư mục dự án nằm trong workspace đám mây của phiên làm việc, chưa nằm trên máy người dùng.
- Workspace chặn các tên miền ngoài GitHub và kho gói, nên `tools/check_links.py` chưa chạy được ở đây. Link của K1 được mở từng cái bằng công cụ đọc web ngày 21/12/2026. Các trang 6.100L được mở qua địa chỉ `www.ocw.mit.edu`, trong JSON ghi địa chỉ chuẩn `ocw.mit.edu` cùng đường dẫn.
- Bốn trang lecture của 6.100L (5, 6, 14, 20) và trang lecture 25: bản đọc được không liệt kê video; đã ghi ở trường `note`.
- Kaggle Learn Python (nguồn phụ của K1) xuất hiện ở ba bài với `verified: false`, vì trang Kaggle dựng bằng JavaScript nên chưa đọc được danh sách bài.
- Mục Readings của 6.100L là sách trả phí nên không dùng.
- `content/index.json` cho K2 đến R7 là dàn bài dự kiến dựng từ mục lục nguồn; mục `outline_note` của từng module ghi phần chưa xác minh.
- `for_contests` của các nhánh R2 đến R7 là mô tả loại cuộc thi do người soạn đặt, đề gốc không nêu.
- BUILD_BRIEF.md được ghi ra file sau khi mã site đã viết; nội dung là các quyết định đã chốt trước khi viết mã.
- File `tools/authoring/K1/*.py` chỉ dùng để tạo K1 lần đầu. Từ nay `content/modules/K1.json` và `content/solutions/` là nguồn chính.

## Việc kế tiếp

1. Chờ người dùng xem website (điểm dừng cuối giai đoạn 3).
2. Giai đoạn 4: soạn K2, bắt đầu bằng việc mở từng trang của The Missing Semester 2026 (bài 1 đến 5) và Pro Git chương 1 đến 3. Sau mỗi module: `tools/validate.py`, `tools/run_solutions.py --update`, `tools/build_index.py`, commit, cập nhật file này.
