# PROGRESS

Cập nhật lần cuối: 01/01/2027, giai đoạn 5 đã xong.

## Giai đoạn

| Giai đoạn | Nội dung | Trạng thái |
| --- | --- | --- |
| 1 | Chuẩn bị, khảo sát skill thiết kế (SKILLS.md) | xong |
| 2 | content/index.json và module K1 đầy đủ | xong |
| 3 | BUILD_BRIEF.md, website với dữ liệu K1, chạy thử | xong; người dùng đã xem và yêu cầu làm tiếp (17:28) |
| 4 | K2–K8 rồi R1–R7 | đang làm, xem bảng Module |
| 5 | Kiểm tra toàn bộ, build site, REPORT.md | chưa làm |

## Quyết định của người dùng (21/12/2026)

- 16:09: không cần chờ duyệt SKILLS.md; skill thiết kế chọn theo số sao; làm tiếp tự động.
- 16:55: website phải cho đăng nhập bằng Google và lưu lộ trình học. Thay cho ràng buộc "không đăng nhập" trong BRIEF.md.
- 16:59: bài kiểm tra cuối module giữ dạng trắc nghiệm chấm tự động; bài tập từng bài là tự luận và lập trình tự chấm theo rubric. Tiếp tục theo cách đang làm.
- 17:28: làm nốt phần chưa xong; thêm mục Hướng dẫn học trên thanh trên.
- 17:33: tách nhánh cuộc thi thành một mục riêng trên thanh trên, thi cuộc nào thì vào đó học sâu; lộ trình chung phải phủ đủ kiến thức cần cho mọi cuộc thi. Dữ liệu cuộc thi lấy từ bản khảo sát của người dùng (cuộc trò chuyện "Tìm hackathon AI cho sinh viên", 21/12/2026).

## Module

| Mã | Tên | Giờ chốt | Trạng thái |
| --- | --- | --- | --- |
| K1 | Python nền tảng | 110 | xong: 27 bài, 110 giờ, 81 bài tập, 81/81 lời giải có file đã chạy đúng, quiz 10 câu |
| K2 | Dòng lệnh, Git, GitHub | 25 | xong: 9 bài, 25 giờ, 27 bài tập, 26/26 lời giải có file đã chạy đúng, quiz 10 câu |
| K3 | Dữ liệu và tư duy tính toán | 60 | xong: 15 bài, 58 giờ, 45 bài tập, 44/44 lời giải có file đã chạy đúng, quiz 10 câu |
| K4 | Dựng ứng dụng và triển khai | 70 | xong: 20 bài, 72 giờ, 60 bài tập, 38/38 lời giải có file đã chạy đúng, quiz 10 câu |
| K5 | Học máy cơ bản | 110 | xong: 27 bài, 107.5 giờ, 81 bài tập, 52/52 lời giải có file đã chạy đúng, quiz 10 câu |
| K6 | Học sâu cơ bản | 60 | xong: 14 bài, 58.5 giờ, 42 bài tập, 27/27 lời giải có file đã chạy đúng, quiz 10 câu |
| K7 | Ứng dụng LLM và AI agent | 70 | xong: 16 bài, 66.5 giờ, 48 bài tập, 30/30 lời giải có file đã chạy đúng, quiz 10 câu |
| K8 | Demo, thuyết trình, an toàn cho ứng dụng AI | 40 | xong: 11 bài, 39 giờ, 33 bài tập, 16/16 lời giải có file đã chạy đúng, quiz 10 câu |
| R1 | Dữ liệu Trái đất và khí hậu | 15 | xong: 5 bài, 15 giờ, 15 bài tập, 7/7 lời giải có file đã chạy đúng, quiz 10 câu |
| R2 | Ý tưởng, mô hình kinh doanh, hồ sơ đề xuất | 25 | xong: 7 bài, 25 giờ, 21 bài tập, 7/7 lời giải có file đã chạy đúng, quiz 10 câu |
| R3 | Fintech và trải nghiệm khách hàng ngân hàng | 20 | xong: 8 bài, 20 giờ, 24 bài tập, 10/10 lời giải có file đã chạy đúng, quiz 10 câu |
| R4 | Công cụ AI và viết prompt | 10 | xong: 3 bài, 10 giờ, 9 bài tập, 4/4 lời giải có file đã chạy đúng, quiz 10 câu |
| R5 | An ninh mạng, tấn công và phòng thủ hệ thống AI | 40 | xong: 10 bài, 40 giờ, 30 bài tập, 12/12 lời giải có file đã chạy đúng, quiz 10 câu, 2 link chưa xác minh |
| R6 | Đóng gói bằng container | 12 | xong: 5 bài, 12.5 giờ, 15 bài tập, 10/10 lời giải có file đã chạy đúng, quiz 10 câu |
| R7 | Tối ưu độ chính xác và tốc độ suy luận | 20 | xong: 7 bài, 20.5 giờ, 21 bài tập, 18/18 lời giải có file đã chạy đúng, quiz 10 câu |

## Skill thiết kế

- Đã chép vào `.claude/skills/`: ui-ux-pro-max, hallmark, 7 skill của emilkowalski/skills, taste-copywriting. Xem `.claude/skills/VENDORED.md`.
- Chưa cài (có hook tự chạy hoặc tải binary): taste-skill (skill chính), impeccable. Lệnh cài ở SKILLS.md mục 6.

## Website

- Mã ở `site/`. Chạy: `python -m http.server 8765` ở gốc dự án, mở http://localhost:8765/site/.
- Có thêm trang Cuộc thi (`content/contests.json`) và Hướng dẫn học (`content/guide.json`); trang Lộ trình chỉ còn 8 khối lõi và bảng đúc kết theo cuộc thi.
- Nghiệm thu ngày 21/12/2026: `tools/test_site.py` 71/71, `tools/check_design.py` 0 lỗi, `tools/test_store.mjs` đạt, `tools/test_cloud_mock.py` đạt.
- 31/12/2026: giảm chữ trên 6 trang (bảng trước/sau ở `docs/GIAM_CHU.md`); đăng nhập bằng email và quên mật khẩu (`site/js/mat-khau.js`, nút phụ "Dùng email"); workflow GitHub Pages build `dist/index.html`; quét khoá bằng `tools/scan_secrets.sh`.
- Kiểm ngày 31/12/2026: `tools/test_site.py` 74/74, `tools/test_cloud_mock.py` 3 nhóm đạt (Firebase giả lập), `tools/check_text_rules.py` 85 trang 0 vi phạm, `tools/check_no_loss.py` 51 bài 0 thiếu, `tools/check_design.py` 0 lỗi, gitleaks 8.30.1 trên 13 commit và `dist/`: không có khoá (một báo nhầm đã ghi ở `.gitleaksignore`).
- Chưa làm: đăng nhập với Firebase thật (cần project Firebase của người dùng; `site/config.js` đang null); repo GitHub công khai và push (chờ người dùng đồng ý); thử trên máy tính bảng thật.

## Giả định và giới hạn đã biết

- Thư mục dự án nằm trong workspace đám mây của phiên làm việc, chưa nằm trên máy người dùng.
- Workspace chặn các tên miền ngoài GitHub và kho gói, nên `tools/check_links.py` chưa chạy được ở đây. Link của K1 được mở từng cái bằng công cụ đọc web ngày 21/12/2026. Các trang 6.100L được mở qua địa chỉ `www.ocw.mit.edu`, trong JSON ghi địa chỉ chuẩn `ocw.mit.edu` cùng đường dẫn.
- Bốn trang lecture của 6.100L (5, 6, 14, 20) và trang lecture 25: bản đọc được không liệt kê video; đã ghi ở trường `note`.
- Kaggle Learn Python (nguồn phụ của K1) xuất hiện ở ba bài với `verified: false`, vì trang Kaggle dựng bằng JavaScript nên chưa đọc được danh sách bài.
- Mục Readings của 6.100L là sách trả phí nên không dùng.
- `content/index.json` cho K2 đến R7 là dàn bài dự kiến dựng từ mục lục nguồn; mục `outline_note` của từng module ghi phần chưa xác minh.
- `for_contests` của mọi module do `tools/build_index.py` suy ra từ `content/contests.json`. Trong file đó, 6 link kênh theo dõi để `verified: false` vì không mở được bằng công cụ đọc web; ba cuộc thi (Vietnam AI Innovation Challenge, ActInSpace Việt Nam, FPT Automotive Hackathon) chưa có kênh theo dõi và thiếu dữ kiện về mùa thi.
- K2: lời giải shell và git chạy bằng bash trên Linux (git 2.43); trên Windows 11 phải chạy trong WSL. Bài K2-B03 cần Vim và pyflakes. Trang Learn Git Branching mở được nhưng không đọc được danh sách bài nên không đưa vào.
- BUILD_BRIEF.md được ghi ra file sau khi mã site đã viết; nội dung là các quyết định đã chốt trước khi viết mã.
- K4 (31/12/2026): xét nguồn MIT trước theo yêu cầu người dùng; 6.102 Reading 2, 4, 13 (công khai, CC BY-SA) làm nguồn chính cho bài 1, 17, 18; video Missing Semester về debugging ở đọc mở rộng; 6.1040 bỏ vì PDF không mở được. Lời giải FastAPI kiểm bằng TestClient, Streamlit kiểm bằng AppTest, không cần trình duyệt; cần cài fastapi, httpx, python-multipart, sqlmodel, pyjwt, pwdlib[argon2], streamlit, pytest. Bài 20 đánh dấu requires_account vì Community Cloud cần tài khoản miễn phí.
- K5 (31/12/2026): nguồn MIT trước: 18.05 Class 1–6 (Calendar và hai bài đọc PDF mở được; trang Classes không mở được nên bài đọc Class 4–6 chưa có link riêng), 6.036 tuần 1–7 trên Open Learning Library (video YouTube nhúng, mã đọc từ trang; Exercises, Lab, Homework cần tài khoản miễn phí), course notes 6.390; 10 bài ML Crash Course của Google. Lời giải dùng numpy, scipy, pandas, scikit-learn; không dùng Keras hay TensorFlow nên Programming exercise của Google chỉ dẫn link Colab.
- K6 (31/12/2026): toàn bộ nguồn MIT: 6.S191 bản 2026 (6 video bài giảng nhúng, slide PDF; bản 2027 chưa có video), 3 Software Lab từ repo GitHub (đọc bằng git clone vì trang web chặn công cụ đọc; không chạy gì trong repo), 6.036 tuần 8–11 trên Open Learning Library. Thứ tự bài xếp theo kiến thức (CNN trước thị giác, RNN trước attention). Lời giải chạy PyTorch 2.16 CPU trong workspace (cài từ PyPI); không có torchvision, không tải bộ dữ liệu ngoài nên dữ liệu ảnh và văn bản đều sinh giả lập.
- K7 (31/12/2026): xét MIT trước: MIT không có khoá công khai miễn phí về LLM ứng dụng và agent nên chỉ lấy chương Transformers của 6.390 notes làm bài 1; 7 bài theo Hugging Face LLM Course chương 1–4 (mở không cần tài khoản), 7 bài theo Agents Course Unit 1–4 (quiz, notebook Colab và nộp Space cần tài khoản miễn phí, ghi requires_account), 1 bài Gemini API quickstart (cần khoá API; hạng Free dùng dữ liệu để cải thiện sản phẩm theo trang Pricing). Workspace không tải được mô hình từ Hugging Face Hub nên lời giải dùng mô hình khởi tạo ngẫu nhiên cỡ nhỏ (transformers 5.27, torch CPU), TF-IDF thay embedding, và máy chủ giả lập bằng httpx.MockTransport thay API thật; người học chạy phần mô hình thật trên máy mình.
- K8 (31/12/2026): xét MIT trước: 3 trang của RES.16-9960 (địa chỉ đúng là …/res-16-9960-the-engineering-students-guide-to-effective-technical-communication-spring-2026/; video YouTube nhúng, mã kiểm bằng oEmbed; phiếu hoạt động PDF và DOCX). MIT không có khoá công khai về an toàn ứng dụng LLM nên dùng OWASP Top 10 for LLM 2025 (10 trang, gộp thành 5 bài) và PortSwigger Web LLM attacks (lý thuyết mở; 3 lab đánh dấu requires_account). Lời giải là mô phỏng cục bộ bằng FastAPI TestClient, LLM giả theo luật, sklearn, matplotlib; không có mã tấn công hệ thống thật.
- R1 (31/12/2026): xét MIT trước: MIT Climate Primer (climateprimer.mit.edu, 4 phần) và 2 Explainer của MIT Climate Portal làm nền khoa học; dữ liệu dùng NASA Earthdata (trang climate.mit.edu/climate-primer và bản www của bài Remote Sensing không mở được bằng công cụ đọc web, đã thay bằng địa chỉ mở được) và earthaccess (MIT license). Tải dữ liệu thật cần Earthdata Login; lời giải dùng NetCDF tự sinh (đã cài xarray, netCDF4, h5py, earthaccess).
- R2 (31/12/2026): toàn bộ nguồn MIT 15.390 (12 video tutorial, Lecture Notes, Assignments); Lecture 8, 9, 10 lưu trên archive.org nên không nhúng được, chỉ dẫn link trang OCW. Lời giải là công cụ tính với số liệu minh hoạ.
- R3 (31/12/2026): toàn bộ nguồn MIT 15.S08 (7 class có video nhúng; trang video gallery không mở được nên mã YouTube đọc từ từng trang class). Người dùng xác nhận giữ R3 theo BRIEF (23:25 ngày 31/12/2026) dù nó chỉ phục vụ ba cuộc thi ngân hàng. Bộ phân loại ý định đạt khoảng 0,8 với 80 câu mẫu; ghi rõ cần thêm dữ liệu thật.
- R4 (31/12/2026): MIT không có khoá về viết prompt nên dùng Google ML Crash Course (module LLM) và tài liệu Gemini API (quickstart, Prompt design strategies, Pricing); lời giải dùng LLM giả lập, có nhánh gọi Gemini thật khi có khoá trong biến môi trường.
- R6 (31/12/2026, soạn trước R5 và R7): xét MIT trước: Packaging and Shipping Code của The Missing Semester 2026 làm bài mở đầu; phần còn lại theo learning path của Docker và trang Docker của FastAPI. Mười lời giải có file, trong đó 8 file .sh chạy bằng Docker 29 thật trên Linux; `run_solutions.py R6` cần Docker đang chạy. Trong workspace, image python:3.12-slim được thêm chứng chỉ của proxy để pip tải được gói; Dockerfile của lời giải không phụ thuộc việc này. Chưa thử trên Windows với Docker Desktop.
- R5 (01/01/2027): xét MIT trước: 5 bài giảng 6.858 Fall 2014 (video nhúng); picoPrimer đọc được toàn bộ; picoGym không mở được bằng công cụ đọc web (verified false, cần tài khoản); PortSwigger lab cần tài khoản. Lời giải là mã phòng thủ và kiểm tra, không có mã khai thác; thực hành tấn công chỉ trên nền tảng cho phép. Hai cảnh báo mới của validate là hai link picoGym verified false (đã ghi lý do trong note).
- R7 (31/12/2026): xét MIT trước: 6.5940 (Lecture 3, 5, 9, 13) cho phần tốc độ suy luận, thay cho 6.S191 Lecture 6 (chuyển thành đọc mở rộng vì đã học ở K6-B12); giữ 6.036 Week 7 và Kaggle Intermediate Machine Learning. Bảy bài thay vì sáu, 20.5 giờ. Tên video Lecture 5, 9, 13 kiểm bằng oEmbed; Lecture 3 đọc từ trang khoá nhưng oEmbed bị giới hạn lượt nên chưa kiểm chéo. Lời giải chạy trên CPU (torch, onnxruntime, scikit-learn); số mili giây trong lời giải tuỳ máy, phần kiểm tự động không dựa vào thời gian.
- File `tools/authoring/K1/*.py` chỉ dùng để tạo K1 lần đầu. Từ nay `content/modules/K1.json` và `content/solutions/` là nguồn chính.

- Picks (01/01/2027): 207/207 mục `source_exercises` của 15 module có bài chọn lọc hiện trên trang. Nguồn đọc được để tóm tắt: OCW 6.100L, 6.102, 18.05 (PDF pset), 15.390, 15.S08, RES.16-9960 (PDF phiếu), Missing Semester, FastAPI, Streamlit, Docker, OWASP, PortSwigger (trang đường học), HF quiz (số câu và chủ đề), notebook 6.S191 và Google MLCC, Kaggle (notebook từ repo learntools; lesson 1–4 Pandas kiểm trên trình duyệt đám mây). Nguồn không đọc được: 6.036 trên Open Learning Library (cần đăng nhập; picks chỉ ghi phạm vi tuần và nhắc đăng nhập), picoGym và Challenge Library (cần tài khoản), 6.0002 pset (ZIP; viết theo hiểu biết, đã ghi chú trong part), 6.5940 lab Colab (cần tài khoản Google; picks viết theo chủ đề lab ghi trên trang khoá). Sửa: 6.390 chương Transformers và MIT Climate Primer không có "câu hỏi tự kiểm" như part cũ ghi (đã sửa part); PortSwigger đường học đã đổi cấu trúc nên part K8-B10 ghi tên ba lab thay vì số mục.

## Đăng nhập Google (01/01/2027)

- Đã gắn firebaseConfig của project `lo-trinh-hackathon` vào `site/config.js`. Người dùng đã bật Google, thêm domain GitHub Pages, tạo Firestore (asia-southeast1) và publish Rules.
- Còn chờ: người dùng bấm Đăng nhập thật trên trang công khai.
- Bỏ đăng nhập bằng email (xoá `site/js/mat-khau.js`), chỉ còn Google.
- `test_site.py` và hai bài thử trong `test_cloud_mock.py` giả `config.js` rỗng để không phụ thuộc Firebase thật.

## Việc kế tiếp

1. Giai đoạn 4 xong: K1 đến K8 và R1 đến R7 đã soạn và push (R6, R7 do một phiên khác soạn song song đêm 31/12/2026, xem ghi chú ở trên).
2. Cách soạn một module: mở từng link bằng công cụ đọc web; viết `tools/authoring/<id>/` dùng `tools/authoring/common.py` (xem K2 làm mẫu); chạy `python3 tools/authoring/<id>/build.py`.
3. Sau mỗi module: `tools/build_index.py`, `tools/validate.py`, `tools/run_solutions.py <id>`, `tools/test_site.py` (cần máy chủ tĩnh cổng 8765), `tools/progress_table.py`, commit.
4. Giai đoạn 5 đã xong (01/01/2027): kiểm tra toàn bộ (validate 0 lỗi, test_site 74/74, test_cloud_mock đạt, 374/382 lời giải chạy lại được trong phiên này, 8 lời giải Docker của R6 chỉ chạy được nơi có Docker Hub), build dist/ và dist/index.html, ghi REPORT.md. Việc còn lại chỉ là phần cần người dùng ở mục 5.
5. Việc cần người dùng: đồng ý tạo repo công khai và push (cho biết tên tài khoản GitHub, tên repo); tạo project Firebase (hoặc cho phép tạo hộ qua công cụ Firebase trên máy) để bật đăng nhập Google thật; thêm một thư mục trên máy để chép dự án về.
