# Giảm chữ trên giao diện (31/12/2026)

Số từ đang hiện khi mở trang, đo bằng `tools/word_count.py` (innerText của body ở khung 1280px: không tính phần đang ẩn hay `<details>` đang gập; trang Module đo K1, trang Bài học đo K1-B01).

| Trang | Trước | Sau | Giảm | Mục tiêu |
| --- | --- | --- | --- | --- |
| Lộ trình | 904 | 317 | 65% | ≥50% đạt |
| Module | 713 | 339 | 52% | ≥50% đạt |
| Bài học | 558 | 384 | 31% | ≥30% đạt |
| Cuộc thi | 692 | 329 | 52% | ≥50% đạt |
| Hướng dẫn | 1005 | 78 | 92% | ≥50% đạt |
| Tiến độ | 363 | 178 | 51% | ≥50% đạt |

Luật đã áp: nút tối đa 3 từ, đoạn văn đang hiện tối đa 2 câu (kiểm bằng `tools/check_text_rules.py` trên 85 trang), mô tả bài tập của nguồn dài hơn 12 từ thì gập. Phần dài gập sẵn: đọc mở rộng, ghi chú nguồn, bảng khối và cuộc thi, bảng nhánh, nguồn dữ liệu cuộc thi, bài kiểm tra cuối module, yêu cầu chi tiết của sản phẩm, các mục hướng dẫn, nhánh chưa chọn ở trang Tiến độ. Gợi ý và lời giải vẫn ẩn sau nút như trước.

Không xoá kiến thức: `tools/check_no_loss.py` mở mọi khối gập ở 51 trang bài học và tìm đủ mục tiêu, ý cần học, phần cần học, ghi chú nguồn, đọc mở rộng, bài tập của nguồn, đề bài tập và câu tự kiểm tra. Đề bài có ý (a), (b), (c) được tách thành danh sách, chữ giữ nguyên.
