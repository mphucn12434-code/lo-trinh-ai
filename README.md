# Lộ trình AI 15 tháng

Giáo trình tự học theo từng bài (8 khối lõi K1–K8, 7 nhánh R1–R7) và website khoá học đọc trực tiếp từ giáo trình đó.

## Xem website

Cần Python 3. Ở thư mục gốc dự án:

```
python -m http.server 8765
```

Mở http://localhost:8765/site/. Không mở `index.html` bằng cách bấm đúp, vì trình duyệt chặn đọc JSON từ `file://`.

## Thư mục

| Đường dẫn | Nội dung |
| --- | --- |
| `BRIEF.md` | Đề bài gốc |
| `CLAUDE.md`, `PROGRESS.md` | Quy tắc làm việc và trạng thái từng module |
| `SKILLS.md` | Khảo sát skill thiết kế trên GitHub |
| `BUILD_BRIEF.md` | Stack, nguyên tắc giao diện, tiêu chí nghiệm thu |
| `content/index.json` | Mục lục toàn khoá và các mốc thi |
| `content/contests.json` | Cuộc thi: khối lõi cần xong, nhánh học sâu, kênh theo dõi (trang Cuộc thi) |
| `content/guide.json` | Nội dung trang Hướng dẫn học |
| `content/modules/<id>.json` | Nội dung từng module đã soạn |
| `content/solutions/<mã bài>/` | Lời giải bài tập, kèm stdin và kết quả mong đợi nếu có |
| `site/` | Website tĩnh |
| `docs/DANG_NHAP_GOOGLE.md` | Cách bật đăng nhập Google |
| `tools/` | Script kiểm tra và dựng |

## Lệnh kiểm tra

```
python tools/validate.py            # định dạng JSON và ràng buộc của đề
python tools/run_solutions.py       # chạy lại mọi lời giải; thêm --update để ghi lại trường tested
python tools/build_index.py         # ghi lại content/index.json
python tools/check_links.py         # mở từng link (cần mạng mở)
python tools/check_design.py        # nguyên tắc giao diện trong CSS
node tools/test_store.mjs           # logic gộp tiến độ
python tools/test_site.py           # nghiệm thu trên trình duyệt headless (cần playwright và máy chủ ở cổng 8765)
python tools/test_cloud_mock.py     # đăng nhập và đồng bộ với Firebase giả lập
python tools/build_site.py          # gom site và content vào dist/ để chép lên máy chủ tĩnh
python tools/build_single.py        # gom tất cả vào một file HTML mở được bằng bấm đúp (không có đăng nhập Google)
```

Bài 25 của K1 cần `pip install matplotlib` để chạy lời giải.

## Thêm một module

Tạo `content/modules/<id>.json` theo định dạng trong `CLAUDE.md`, đặt lời giải vào `content/solutions/`, rồi chạy `python tools/build_index.py`. Website tự hiện module mới.
