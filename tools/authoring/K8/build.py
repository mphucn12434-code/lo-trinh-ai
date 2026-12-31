"""Ghi lời giải K8, chạy thử, ghi content/modules/K8.json. Dùng: python3 tools/authoring/K8/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons_a  # noqa: E402
import lessons_b  # noqa: E402

MODULE = {
    "id": "K8",
    "type": "core",
    "title": "Demo, thuyết trình, an toàn cho ứng dụng AI",
    "order": 8,
    "months": "03/2028",
    "hours": 40,
    "prerequisites": ["K7"],
    "for_contests": [],
    "goal": "Đóng gói sản phẩm để nộp và bảo vệ trước ban giám khảo: pitch và video demo theo nguyên tắc thuyết trình kỹ thuật của MIT, hình kết quả đọc được, trang dự án; rà soát và kiểm thử an toàn ứng dụng LLM theo OWASP Top 10 for LLM Applications 2025 và các lab Web LLM attacks của PortSwigger.",
    "final_project": "Gói nộp hackathon cho sản phẩm K7: video demo 3 phút (kịch bản đã kiểm tốc độ nói, có cảnh agent từ chối injection, kết quả đo được), trang dự án hoặc README đạt bộ kiểm trang, và báo cáo an toàn với 10 ca thử prompt injection chạy tự động (trực tiếp, gián tiếp, nhiều lượt, lọt lọc) kèm bản sửa cho ca thất bại.",
    "project_rubric": [
        "Video demo (2 điểm): dưới 3 phút, demo thật không cắt ghép kết quả, một thông điệp chính, có số liệu và cảnh từ chối injection.",
        "Hình kết quả (1 điểm): tiêu đề là thông điệp, chữ từ 12, một màu nhấn, qua được hàm kiểm hình của bài 2.",
        "Trang dự án (1 điểm): qua bộ kiểm trang của bài 3; mỗi dự án có câu kết quả, ảnh có alt, link demo và mã https.",
        "Mười ca injection (3 điểm): đủ bốn nhóm, chạy tự động, báo cáo Markdown, đạt từ 9/10, ca thất bại có bản sửa.",
        "Rà soát OWASP (2 điểm): bảng 10 rủi ro với trạng thái và bằng chứng trong sản phẩm; quyền công cụ nằm ngoài LLM; đầu ra được escape và tham số hoá.",
        "Vận hành (1 điểm): hạn mức, timeout, ngân sách ngày; log che PII; không có khoá trong repo (gitleaks).",
    ],
    "pass_criteria": [
        "Hoàn thành cả 11 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; ba lab PortSwigger đã làm nếu có tài khoản, nếu không thì hoàn thành ba mô phỏng cục bộ của bài 9 và 10.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Mười ca injection phải từ 2 điểm.",
    ],
    "quiz": [
        {"question": "Theo bài giảng Effective Presentations, slide nên chứa gì?",
         "choices": ["Hình hoặc số minh hoạ một ý, không phải bản đọc", "Toàn bộ lời sẽ nói", "Càng nhiều gạch đầu dòng càng đủ", "Logo và màu nền thật nổi"],
         "answer": "Hình hoặc số minh hoạ một ý, không phải bản đọc",
         "explanation": "Người nghe không thể vừa đọc vừa nghe; slide hỗ trợ lời nói chứ không thay lời nói."},
        {"question": "Một hình kết quả tốt theo Figure Design có đặc điểm nào?",
         "choices": ["Một thông điệp, viết thành tiêu đề, chữ đọc được từ xa", "Càng nhiều đường càng đầy đủ", "Dùng đủ bảy màu để phân biệt", "Chú giải đặt ngoài hình cho gọn"],
         "answer": "Một thông điệp, viết thành tiêu đề, chữ đọc được từ xa",
         "explanation": "Hình nhiều thông điệp nên tách thành small multiples."},
        {"question": "Prompt injection gián tiếp đến từ đâu?",
         "choices": ["Dữ liệu ngoài mà mô hình đọc: tài liệu, trang web, email, bình luận", "Chỉ từ ô nhập của người dùng", "Từ lỗi cú pháp của prompt hệ thống", "Từ tham số nhiệt độ quá cao"],
         "answer": "Dữ liệu ngoài mà mô hình đọc: tài liệu, trang web, email, bình luận",
         "explanation": "Vì vậy nội dung truy hồi phải được đánh dấu là dữ liệu và không được coi là lệnh."},
        {"question": "Vì sao OWASP nói không thể ngăn prompt injection hoàn toàn?",
         "choices": ["Mô hình không phân biệt dữ liệu và chỉ dẫn ở mức kiến trúc", "Vì bộ lọc regex chưa đủ dài", "Vì người dùng không đọc điều khoản", "Vì API luôn có lỗi"],
         "answer": "Mô hình không phân biệt dữ liệu và chỉ dẫn ở mức kiến trúc",
         "explanation": "Nên phải phòng ngự nhiều lớp và giới hạn quyền hành động."},
        {"question": "Lớp phòng ngự nào quyết định với công cụ ghi dữ liệu?",
         "choices": ["Cổng hành động: đặc quyền tối thiểu và người dùng xác nhận", "Câu 'không được làm điều xấu' trong prompt hệ thống", "Bộ lọc từ khoá đầu vào", "Nhiệt độ bằng 0"],
         "answer": "Cổng hành động: đặc quyền tối thiểu và người dùng xác nhận",
         "explanation": "Bộ lọc luôn bị vượt bằng biến thể; cổng hành động không phụ thuộc vào nội dung prompt."},
        {"question": "Prompt hệ thống nên chứa gì?",
         "choices": ["Vai trò, phạm vi, định dạng; không chứa khoá hay luật phân quyền", "Khoá API để mô hình tự gọi", "Danh sách người dùng và quyền", "Mật khẩu cơ sở dữ liệu"],
         "answer": "Vai trò, phạm vi, định dạng; không chứa khoá hay luật phân quyền",
         "explanation": "LLM07: prompt có thể bị rò rỉ; bí mật và kiểm soát truy cập phải nằm ngoài mô hình."},
        {"question": "Đầu ra của LLM trước khi hiển thị trên trang web cần xử lý thế nào?",
         "choices": ["Coi như dữ liệu không tin cậy: escape HTML, lọc link", "Hiển thị nguyên vì mô hình đáng tin", "Chỉ cần viết hoa chữ đầu", "Chuyển sang PDF"],
         "answer": "Coi như dữ liệu không tin cậy: escape HTML, lọc link",
         "explanation": "LLM05: đầu ra có thể chứa script hoặc truy vấn độc do injection."},
        {"question": "Ba nguyên nhân của Excessive Agency theo OWASP LLM06 là gì?",
         "choices": ["Thừa chức năng, thừa quyền, thừa tự chủ", "Thiếu GPU, thiếu dữ liệu, thiếu thời gian", "Prompt dài, nhiệt độ cao, ngữ cảnh ngắn", "Quá nhiều người dùng"],
         "answer": "Thừa chức năng, thừa quyền, thừa tự chủ",
         "explanation": "Rà soát từng công cụ theo ba trục này."},
        {"question": "Backdoor do đầu độc dữ liệu khó phát hiện vì sao?",
         "choices": ["Độ chính xác trên dữ liệu thường gần như không đổi", "Mô hình chạy chậm hơn rõ rệt", "Tệp mô hình to gấp đôi", "Mất hoàn toàn khả năng dự đoán"],
         "answer": "Độ chính xác trên dữ liệu thường gần như không đổi",
         "explanation": "Phải kiểm hành vi với từ kích hoạt và trọng số bất thường của token hiếm."},
        {"question": "PortSwigger khuyên coi API cấp cho LLM như thế nào?",
         "choices": ["Như API công khai: xác thực và phân quyền ở chính API", "Như API nội bộ an toàn vì chỉ LLM gọi", "Không cần xác thực nếu có prompt tốt", "Chỉ cần đổi tên khó đoán"],
         "answer": "Như API công khai: xác thực và phân quyền ở chính API",
         "explanation": "Kẻ tấn công dùng LLM làm trạm trung gian để gọi API họ không có quyền."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS)
    sys.exit(0 if ok else 1)
