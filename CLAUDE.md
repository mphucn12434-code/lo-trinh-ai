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

## Quy ước thư mục

- `content/modules/<id>.json`: dữ liệu module. `content/solutions/<mã bài>/`: lời giải bài lập trình, đã chạy thử mới đặt "tested": true.
- `tools/`: script kiểm tra (schema, link, chạy lại lời giải). `research/`: dữ liệu thô đã tra, kèm ngày tra.
- `SKILLS.md`: khảo sát skill thiết kế. Không cài skill nào khi người dùng chưa duyệt.
