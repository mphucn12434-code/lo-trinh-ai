# CLAUDE.md

Dự án: giáo trình tự học AI 15 tháng (khối lõi K1–K8, nhánh R1–R7) và website khoá học dựng từ chính giáo trình đó.

## Đọc trước khi làm

1. `BRIEF.md`: đề bài gốc (vai trò, bối cảnh, lộ trình đã chốt, ba nhiệm vụ, thứ tự làm việc). Không sửa file này.
2. `PROGRESS.md`: trạng thái từng module và việc kế tiếp. Ở phiên mới, làm tiếp đúng việc kế tiếp ghi ở đó.
3. Chỉ dừng hỏi ở cuối giai đoạn 1 và cuối giai đoạn 3. Cập nhật `PROGRESS.md` sau mỗi module và trước khi kết thúc phiên. Mỗi module xong là một commit.

## Quy tắc

- Chỉ đọc và ghi trong thư mục dự án này.
- Mở từng link trước khi đưa vào. Link hỏng hoặc không mở được: đặt "verified": false và ghi lý do ở "note".
- Không bịa tên bài giảng, số chương, số trang, số phút, số sao. Không tìm thấy thì ghi "không tìm thấy".
- Chỉ dùng nguồn miễn phí toàn bộ nội dung. Nguồn cần tài khoản miễn phí: "requires_account": true.
- Không chép nội dung, đề bài hay lời giải của nguồn. Mọi mô tả và bài tập viết bằng lời của bạn.
- Không dùng dịch vụ trả phí. Không triển khai website lên mạng khi tôi chưa bảo.
- Tiếng Việt, giữ nguyên thuật ngữ tiếng Anh. Không khen, không lặp lại đề.

## Định dạng dữ liệu

Mỗi module là một file `content/modules/<id>.json`. Khoá tiếng Anh, giá trị tiếng Việt, JSON hợp lệ, không chú thích.

```json
{
  "id": "K1", "type": "core | branch", "title": "", "order": 1,
  "months": "", "hours": 0, "prerequisites": [], "for_contests": [],
  "goal": "", "final_project": "", "project_rubric": [], "pass_criteria": [],
  "quiz": [{"question": "", "choices": [], "answer": "", "explanation": ""}],
  "lessons": [{
    "id": "K1-B01", "order": 1, "title": "", "hours": 0,
    "objective": "", "key_points": [],
    "primary_source": {"title": "", "provider": "", "url": "", "part": "", "language": "", "requires_account": false, "verified": true, "note": ""},
    "further_reading": [{"title": "", "url": "", "part": "", "why": "", "verified": true}],
    "source_exercises": [{"title": "", "url": "", "part": ""}],
    "exercises": [{"id": "K1-B01-E1", "level": "nhan_biet | van_dung | mo_rong", "type": "code | tinh_toan | ly_thuyet", "prompt": "", "hint": "", "solution": "", "solution_file": "", "rubric": "", "tested": false}],
    "self_check": [],
    "prerequisite_lessons": []
  }]
}
```

`content/index.json` liệt kê mọi module và mọi bài (id, title, hours, order) cùng các mốc thi.

## Thay đổi so với BRIEF.md do người dùng yêu cầu

- Không cần chờ duyệt SKILLS.md; skill thiết kế chọn theo số sao (21/12/2026).
- Website có đăng nhập Google và lưu lộ trình lên tài khoản, làm bằng Firebase ở gói miễn phí, cấu hình trong `site/config.js`. Ràng buộc "không đăng nhập" của BRIEF.md không còn áp dụng; site vẫn tĩnh, không backend tự viết.
- Bài kiểm tra cuối module là trắc nghiệm chấm tự động; bài tập từng bài tự chấm theo rubric.

- 17:28 và 17:33 ngày 21/12/2026: thanh trên có thêm hai mục. **Hướng dẫn học** (`#/huong-dan`, dữ liệu ở `content/guide.json`). **Cuộc thi** (`#/cuoc-thi`, dữ liệu ở `content/contests.json`): 7 nhánh tách khỏi trang Lộ trình, gom theo cuộc thi; mỗi cuộc có trang riêng ghi khối lõi cần xong và nhánh học sâu. Trang Lộ trình chỉ còn 8 khối lõi (lộ trình chung) kèm bảng khối nào dùng cho cuộc thi nào. Bảng đối chiếu cuộc thi, khối, nhánh lấy từ bản khảo sát cuộc thi ngày 21/12/2026 của người dùng; `for_contests` của từng module do `tools/build_index.py` suy ra từ `content/contests.json`.
- Lời giải bài tập về shell và git lưu thành `eN.sh`, `tools/run_solutions.py` chạy bằng bash với HOME tạm.

- 17:58 và 18:02 ngày 21/12/2026: bài nào nguồn chính có video YouTube thì nhúng thẳng video vào trang bài học, và giữ nguyên toàn bộ nội dung đã soạn (ý cần học, phần cần học, bài tập, lời giải). `primary_source` có thêm khoá tuỳ chọn `"youtube_id"`: mã 11 ký tự đọc từ chính trang nguồn, kiểm lại bằng YouTube oEmbed khi được; không bịa mã. Người dùng cũng yêu cầu đưa website lên mạng công khai (thay cho ràng buộc "không triển khai khi chưa bảo").

- 19:29 đến 19:32 ngày 21/12/2026: nút Đăng nhập không được chuyển sang trang Tiến độ; nó mở hộp thoại hướng dẫn tạo Firebase và nhận cấu hình dán trên trang (lưu localStorage, khoá `lo-trinh-ai.firebase-config`). Người dùng muốn nơi xuất bản bền hơn Netlify, chấp nhận một file HTML: hướng chính là GitHub Pages với bản một file làm `index.html`.

- 20:06 ngày 31/12/2026: giao diện ít chữ: nút tối đa 3 từ, đoạn văn đang hiện tối đa 2 câu, mô tả thẻ tối đa 12 từ; phần dài gập vào `<details>`; không xoá kiến thức, nguồn, bài tập, video (kiểm bằng `tools/check_text_rules.py`, `tools/check_no_loss.py`, đếm bằng `tools/word_count.py`). Đăng nhập email đã bỏ ngày 01/01/2027 (xem dòng cuối). GitHub Pages qua `.github/workflows/pages.yml` (build `dist/index.html`). Phải hỏi người dùng trước khi tạo repo công khai và push.

- 09:07 ngày 01/01/2027: trang Cuộc thi làm lại: danh sách cuộc thi là các dòng bấm được, tên cuộc thi là link mực xanh gạch chân rõ; bỏ cột Khối lõi ở mọi cuộc thi và bỏ bảng "Khối nào cho cuộc thi nào" ở Lộ trình (mọi khối lõi đều bắt buộc); bỏ bảng "7 nhánh riêng" và các mục gập `<details>` trên trang Cuộc thi; bấm tên cuộc thi ra ngay trang có danh sách nhánh (ô "Học nhánh này") và bảng bài của từng nhánh hiện sẵn. Hạn chế giấu chữ trong `<details>` khi người dùng cần thấy ngay.

- 09:17 ngày 01/01/2027: quét lại toàn bộ link từ trình duyệt trên máy người dùng (`fetch` no-cors qua javascript_tool của built-in browser) và kiểm video bằng cách bấm phát ngay trên trang; `tools/check_links.py` nay kiểm cả video (playabilityStatus) và contests/guide, ghi `research/link_check.json`, nhưng chỉ chạy được ở nơi có mạng mở. picoCTF đổi tên thành CyLab Security Academy (08/05/2026): dùng `primer.cylabacademy.org` và `learn.cylabacademy.org/library`, không dùng picoctf.org nữa. Kiểm link phải mở trang thật trong trình duyệt trên máy người dùng (`fetch` no-cors chỉ báo có phản hồi, không phân biệt 403): earthdata.nasa.gov bị 403 CloudFront từ Việt Nam nên không dùng làm nguồn; thay bằng science.nasa.gov, nsidc.org, nasa-openscapes.github.io, search.earthdata.nasa.gov và video ARSET trên YouTube. Khung video có thêm nút "Toàn màn hình" (requestFullscreen trên `.video-frame`) và `allow` có `fullscreen`; video phải phát thẳng trên trang, không bắt mở YouTube.

- 10:11 ngày 01/01/2027: mọi bài tập (lý thuyết, tính toán, lập trình, ở cả khối lõi và nhánh) làm ngay trên web: ô "Bài làm của bạn" tự lưu (`state.answers`, đồng bộ lên Firestore ở tài liệu riêng `answers/{uid}`), nút **Chấm bài** chấm bằng mã không dùng AI (`site/js/cham.js`, dữ liệu `content/checks.json` sinh từ rubric và lời giải bởi `tools/build_checks.py`: tiêu chí kèm điểm, đáp số, từ khoá, tên hàm); bài lập trình có nút **Chạy mã** chạy Python trong trình duyệt bằng Pyodide trong Web Worker (`site/js/chay-python.js`, tải từ jsDelivr khi bấm lần đầu). Kết quả chấm phải chỉ rõ chỗ chưa chuẩn: tiêu chí ✗ kèm đáp số hoặc từ khoá còn thiếu, hàm chưa định nghĩa, lỗi khi chạy, đáp số của lời giải chưa thấy; tiêu chí mã không đo được đánh dấu ? để người học đối chiếu lời giải rồi tự xác nhận. Điểm lưu ở `state.grades`; đạt ngưỡng thì tự tick "Đã làm". Sau khi sửa rubric hoặc lời giải phải chạy lại `tools/build_checks.py`.

- 11:05 ngày 01/01/2027: mỗi mục `source_exercises` có thêm khoá tuỳ chọn `"picks"`: 1–5 bài chọn lọc `{label, task}` từ nguồn đó, viết lại bằng lời của người soạn (không chép đề), hiện thẳng trên trang bài học dưới link nguồn (`ol.picks`); link gốc vẫn giữ để tham khảo. Mục không có bài tập thì picks ghi "Tự làm/Tự kiểm" với 1–2 việc cụ thể; mục cần đăng nhập ghi rõ "Cần đăng nhập". Nhập bằng `tools/authoring/picks.py <picks.json>`; `tools/check_no_loss.py` kiểm picks có trên trang; `validate.py` kiểm khuôn dạng. Sửa lỗi `cham.js` dùng `isCode` trước khi khai báo (làm nút Chấm bài hỏng ở bản cba4f42).

- 12:00 ngày 01/01/2027: bỏ đăng nhập bằng email theo yêu cầu người dùng; chỉ còn nút **Đăng nhập Google**. Đã xoá `site/js/mat-khau.js`, nút "Dùng email", hộp mật khẩu và phần xử lý link đặt lại mật khẩu. `site/config.js` giữ cấu hình Firebase của project `lo-trinh-hackathon`.

## Sau mỗi module

Chạy theo thứ tự: `python3 tools/validate.py`, `python3 tools/run_solutions.py --update`, `python3 tools/build_index.py`, `python3 tools/build_checks.py`, `python3 tools/test_site.py` (cần máy chủ tĩnh ở cổng 8765), rồi commit và cập nhật `PROGRESS.md`. Link: mở từng cái trước khi đưa vào; `tools/check_links.py` chỉ chạy được ở nơi có mạng mở.

## Quy ước thư mục

- `content/modules/<id>.json`: dữ liệu module. `content/solutions/<mã bài>/`: lời giải bài lập trình, đã chạy thử mới đặt "tested": true.
- `tools/`: script kiểm tra (schema, link, chạy lại lời giải, nghiệm thu site). `research/`: dữ liệu thô đã tra, kèm ngày tra.
- `site/`: website tĩnh, đọc `content/` qua thẻ `<meta name="content-base">`. `BUILD_BRIEF.md`: nguyên tắc giao diện phải giữ khi sửa site.
- `SKILLS.md`: khảo sát skill thiết kế. Không cài skill nào khi người dùng chưa duyệt.
