# REPORT

Báo cáo nghiệm thu giai đoạn 5, ghi ngày 01/01/2027. Mọi con số dưới đây lấy từ dữ liệu trong `content/` và kết quả chạy script trong `tools/` ở lần kiểm cuối (01/01/2027).

## 1. Khối lượng đã soạn

| Chỉ số | Số |
|---|---|
| Module | 15 (8 khối lõi K1–K8, 7 nhánh R1–R7) |
| Bài học | 184 |
| Tổng giờ học theo kế hoạch | 679,5 giờ (BRIEF: 675 giờ) |
| Bài tập tự soạn | 552 (mỗi bài 3 đến 5, đủ ba mức nhận biết, vận dụng, mở rộng) |
| Bài tập dạng mã có lời giải chạy được | 382 tệp lời giải (K1 81, K2 26, K3 44, K4 38, K5 52, K6 27, K7 30, K8 16, R1 7, R2 7, R3 10, R4 4, R5 12, R6 10, R7 18) |
| Câu trắc nghiệm cuối module | 150 (10 câu mỗi module, chấm trên trang) |
| Link nguồn trong module (nguồn chính và đọc mở rộng) | 454 |
| Bài có video YouTube nhúng | 80 |
| Nguồn cần tài khoản miễn phí | 31 bài (ghi `requires_account: true`, có nhãn trên trang) |

Bảng từng module: chạy `python3 tools/progress_table.py` hoặc xem PROGRESS.md.

## 2. Link không mở được

- Quét lại ngày 01/01/2027 bằng trình duyệt trên máy người dùng (378 link khác nhau trong module và kênh cuộc thi) và trình duyệt đám mây: picoCTF đã đổi tên thành CyLab Security Academy (08/05/2026) và các địa chỉ picoctf.org không còn mở được, nên R5 đổi sang `primer.cylabacademy.org` (CTF Primer, đọc mở) và `learn.cylabacademy.org/library` (Challenge Library, cần tài khoản miễn phí); hai link docs.github.com đổi theo địa chỉ chuyển hướng mới. Sau đó kiểm lại từng tên miền bằng cách mở trang thật trong trình duyệt trên máy người dùng (63 tên miền): earthdata.nasa.gov (6 link của R1) trả 403 CloudFront từ Việt Nam và gnu.org (1 link của K2) không phản hồi, nên R1-B01 đổi nguồn chính sang video ARSET trên kênh NASA Video (YouTube, nhúng được), đọc thêm sang Earth Observatory trên science.nasa.gov, NSIDC DAAC và Earthdata Cloud Cookbook, bài tập sang search.earthdata.nasa.gov; K2 dẫn bash(1) trên man7.org. 80 video nhúng phát thẳng trên trang (đã bấm phát thử trên máy người dùng cho từng kênh nguồn).
- Trong `content/contests.json`, 6 trong 14 link kênh theo dõi cuộc thi chưa xác minh (gdgochackathon.com, trang Facebook GDGoC, trang hackathon của Swinburne VN, hackaithon.vsds.vn ×3); đây là dữ liệu từ bản khảo sát cuộc thi của người dùng ngày 21/12/2026, công cụ đọc web không mở được.
- `tools/check_links.py` chưa chạy được trong workspace vì mạng chỉ mở cho GitHub và kho gói; mọi link còn lại được mở từng cái bằng công cụ đọc web khi soạn (ngày mở ghi trong `note` của từng nguồn).
- Các trang không mở được và đã thay bằng địa chỉ khác hoặc ghi chú: trang Classes của 18.05 (K5), PDF của 6.1040 (K4), trang video gallery của 15.S08 (R3, đọc mã video từ từng trang class), `climate.mit.edu/climate-primer` (R1, dùng `climateprimer.mit.edu`), bản `www` của bài Remote Sensing trên Earthdata (R1, dùng bản không `www`), trang Kaggle Learn dựng bằng JavaScript (không đọc được danh sách bài).

## 3. Bài tập chưa chạy thử

- 0 bài tập dạng mã chưa chạy thử: 382/382 tệp lời giải đã chạy đúng ít nhất một lần (`tested: true`). Lần kiểm cuối 01/01/2027 trong phiên này: 374/382 chạy đúng; 8 tệp `.sh` của R6 cần Docker kéo image `python:3.12-slim` và `redis:7-alpine` từ Docker Hub, phiên này bị chặn mạng tới Docker Hub nên không chạy lại được; phiên soạn R6 (31/12/2026) đã chạy 10/10 với Docker 29 thật và ghi trong PROGRESS.md.
- Bài tập lý thuyết và tính toán (170 bài) có lời giải mẫu và rubric để tự chấm, không có tệp chạy.
- Lời giải chạy trong workspace Linux, Python 3.13, CPU; với K6, K7, R7 dùng PyTorch CPU và mô hình khởi tạo ngẫu nhiên hoặc dữ liệu tổng hợp vì workspace không tải được mô hình và bộ dữ liệu ngoài. Trên máy người học (Windows 11, RTX 5070) cần chạy lại với mô hình thật; `run_solutions.py` của K2 và R6 cần bash (WSL trên Windows).

## 4. Kiểm tra website

| Kiểm tra | Kết quả |
|---|---|
| `tools/validate.py` (schema, số bài tập, mức, quiz, key_points) | 15 module, 0 lỗi, 8 cảnh báo (8 link chưa xác minh ở mục 2) |
| `tools/test_site.py` (nghiệm thu chức năng, cần máy chủ tĩnh cổng 8765) | 74/74 tiêu chí đạt |
| `tools/test_cloud_mock.py` (đăng nhập Google, email, quên mật khẩu với Firebase giả lập) | đạt; không lộ mật khẩu hay oobCode |
| `tools/check_no_loss.py` (không mất kiến thức, nguồn, bài tập, video khi rút gọn chữ) | 184 bài, 0 chỗ thiếu |
| `tools/check_text_rules.py` (nút tối đa 3 từ, đoạn tối đa 2 câu, mô tả thẻ tối đa 12 từ) | 218 trang, 0 vi phạm |
| `tools/check_design.py` | 0 lỗi |
| `tools/word_count.py` ở 1280px | Lộ trình 307, Module 339, Bài học 384, Cuộc thi 329, Hướng dẫn 78, Tiến độ 168 từ |
| `tools/scan_secrets.sh` (gitleaks 8.30.1) | không thấy khoá bí mật |
| `tools/build_site.py` | dist/: 451 tệp, 2 590 KB |
| `tools/build_single.py --out dist/index.html` | một tệp 2 852 KB nhúng 400 tệp dữ liệu |

Trang công khai: https://mphucn12434-code.github.io/lo-trinh-ai/ (GitHub Pages, build tự động từ `.github/workflows/pages.yml` sau mỗi push lên `main`).

## 5. Giả định và giới hạn

1. Nguồn học: xét MIT trước theo yêu cầu ngày 31/12/2026; khi MIT không có khoá công khai phù hợp (LLM ứng dụng, agent, viết prompt, an toàn ứng dụng LLM, dữ liệu Trái đất, Docker) dùng tài liệu chính thức hoặc nguồn uy tín miễn phí (Hugging Face, Google, OWASP, PortSwigger, NASA, Docker, picoCTF). Mục `outline_note` của từng module trong `tools/build_index.py` ghi lý do chọn.
2. Mọi nguồn miễn phí toàn bộ nội dung; 31 bài cần tài khoản miễn phí (Hugging Face, Open Learning Library, Earthdata Login, picoCTF, PortSwigger, Streamlit Community Cloud, Gemini API). Không dùng dịch vụ trả phí.
3. Mã video YouTube đọc từ chính trang nguồn, kiểm chéo bằng YouTube oEmbed khi dịch vụ không giới hạn lượt; Lecture 8, 9, 10 của 15.390 lưu trên archive.org nên không nhúng được.
4. Không chép đề, lời giải hay nội dung của nguồn; mọi mô tả, bài tập, lời giải viết mới. Lời giải R5 là mã phòng thủ và kiểm tra, không chứa mã khai thác; thực hành tấn công chỉ trên Challenge Library của CyLab Security Academy (picoGym cũ) và lab PortSwigger.
5. Đăng nhập Google và email trên trang công khai chỉ hoạt động sau khi người dùng tạo project Firebase và dán cấu hình (hộp thoại Đăng nhập hoặc `site/config.js`); hướng dẫn ở `docs/DANG_NHAP_GOOGLE.md`. Khi chưa cấu hình, tiến độ lưu trên trình duyệt (localStorage).
6. Thời lượng từng bài là ước lượng để lập lịch; số giờ thực tế tuỳ người học. Tổng 679,5 giờ so với 675 giờ của BRIEF do R6 12,5 giờ và R7 20,5 giờ.
7. R6 và R7 do một phiên khác soạn song song đêm 31/12/2026 và đã push trước; bản nháp R7 của phiên này (6 bài, 9 lời giải, cùng nguồn MIT 6.5940) không đưa vào để tránh trùng, giữ bản đã công khai.
8. Giao diện đã xem ở 390px và 1280px; bảng Cuộc thi rộng hơn màn 390px khoảng 40px (cuộn ngang). Chưa kiểm trên máy tính bảng thật.
9. Workspace soạn bài là môi trường đám mây; bản sao dự án nằm ở repo GitHub công khai `mphucn12434-code/lo-trinh-ai`; chưa chép về máy người dùng.

## 6. Việc còn lại cần người dùng

- Tạo project Firebase (Google và Email/Password, thêm `mphucn12434-code.github.io` vào Authorized domains, Firestore với rules trong docs) rồi dán cấu hình để bật đăng nhập thật.
- Chạy lại các lời giải K6, K7, R7 với mô hình thật trên máy có GPU; chạy R6 với Docker Desktop.
- Khi có mạng mở: `python3 tools/check_links.py` để kiểm lại 454 link định kỳ.
