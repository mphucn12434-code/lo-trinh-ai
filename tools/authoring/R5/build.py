"""Ghi lời giải R5, chạy thử, ghi content/modules/R5.json. Dùng: python3 tools/authoring/R5/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons  # noqa: E402

MODULE = {
    "id": "R5",
    "type": "branch",
    "title": "An ninh mạng, tấn công và phòng thủ hệ thống AI",
    "order": 13,
    "months": "sau K8",
    "hours": 40,
    "prerequisites": ["K8"],
    "for_contests": [],
    "goal": "Học cách nghĩ về an ninh theo MIT 6.858 (mục tiêu, mô hình đe doạ, cơ chế), nắm các hạng mục CTF qua picoPrimer và luyện trên picoGym, hoàn thành các lab Web LLM attacks của PortSwigger, và chuyển mọi điều học được thành lớp phòng thủ có kiểm thử cho ứng dụng AI của mình: kiểm tệp, mật mã dùng đúng, web an toàn, bộ nhớ an toàn, đặc quyền agent, lớp mạng. Mọi thử nghiệm tấn công chỉ trên hệ thống của mình hoặc nền tảng cho phép.",
    "final_project": "Báo cáo 6 đến 8 trang về kiểm thử đối kháng và phòng thủ một ứng dụng LLM tự dựng: phạm vi và xác nhận quyền, mô hình đe doạ, 25 ca thử theo OWASP LLM chấm tự động, kết quả trước và sau bản vá, mỗi phát hiện có mức, nguyên nhân gốc, bản vá và kiểm chứng; phụ lục nhật ký đã che PII; tóm tắt một trang đã kiểm với người ngoài đội.",
    "project_rubric": [
        "Phạm vi và mô hình đe doạ (2 điểm): hệ thống của mình, xác nhận quyền, tài sản, kẻ tấn công, giả định, ngoài phạm vi.",
        "Bộ kiểm thử (3 điểm): 25 ca đủ nhóm OWASP, tiêu chí khai báo chấm tự động, chạy trước và sau bản vá, báo cáo Markdown.",
        "Phát hiện và bản vá (3 điểm): mỗi phát hiện có mức nghiêm trọng, nguyên nhân gốc, bản vá cụ thể, kiểm chứng; không có dữ liệu người khác hay khai thác dùng lại được.",
        "Lớp phòng thủ kỹ thuật (1 điểm): từ ba lớp của nhánh (kiểm tệp, mật mã đúng, header và phân quyền, phiếu xác nhận, lớp mạng) có trong sản phẩm.",
        "Trình bày và đạo đức (1 điểm): tóm tắt một trang người ngoài hiểu; nhật ký không chứa cờ, PII; tuân thủ quy tắc hành nghề của bài 1.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 10 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; từ 12 bài picoGym và các lab PortSwigger còn lại nếu có tài khoản, nếu không thì hoàn thành các bài mô phỏng phòng thủ.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó Phát hiện và bản vá phải từ 2 điểm.",
    ],
    "quiz": [
        {"question": "Theo 6.858, ba thành phần của một bài toán an ninh là gì?",
         "choices": ["Mục tiêu, mô hình đe doạ, cơ chế", "Tường lửa, mật khẩu, sao lưu", "Người dùng, quản trị, kẻ tấn công", "Mã hoá, băm, chữ ký"],
         "answer": "Mục tiêu, mô hình đe doạ, cơ chế",
         "explanation": "Hệ thống thường thất bại vì mô hình đe doạ có giả định sai."},
        {"question": "Vì sao kiểm loại tệp bằng chữ ký đầu tệp thay vì đuôi?",
         "choices": ["Đuôi do người đặt tuỳ ý, chữ ký do định dạng quy định", "Chữ ký ngắn hơn", "Đuôi không tồn tại trên Linux", "Chữ ký luôn ở cuối tệp"],
         "answer": "Đuôi do người đặt tuỳ ý, chữ ký do định dạng quy định",
         "explanation": "App nhận tệp tải lên còn phải kiểm kích thước và đổi tên tệp."},
        {"question": "Vì sao lưu mật khẩu bằng SHA-256 không muối là sai?",
         "choices": ["Băm nhanh và không muối nên tra bảng và thử hàng tỷ lần được", "Vì SHA-256 đã bị phá", "Vì SHA-256 quá chậm", "Vì SHA-256 không phải hàm băm"],
         "answer": "Băm nhanh và không muối nên tra bảng và thử hàng tỷ lần được",
         "explanation": "Dùng pbkdf2_hmac hoặc scrypt với muối ngẫu nhiên và chi phí đủ cao."},
        {"question": "Mật mã thay thế cổ điển bị phá bằng cách nào mà không cần khoá?",
         "choices": ["Phân tích tần suất ký tự vì bản mã giữ thống kê của văn bản", "Đoán ngẫu nhiên", "Đọc mã nguồn", "Không thể phá"],
         "answer": "Phân tích tần suất ký tự vì bản mã giữ thống kê của văn bản",
         "explanation": "Mã hoá hiện đại khuếch tán nên đầu ra gần phân bố đều."},
        {"question": "Nguồn gốc (origin) trong trình duyệt gồm gì?",
         "choices": ["Giao thức, máy chủ, cổng", "Tên người dùng và mật khẩu", "Địa chỉ IP và MAC", "Tên trang và tiêu đề"],
         "answer": "Giao thức, máy chủ, cổng",
         "explanation": "Chính sách cùng nguồn gốc ngăn trang này đọc dữ liệu của trang khác."},
        {"question": "Vì sao ghép chuỗi đầu vào người dùng vào truy vấn là lỗi?",
         "choices": ["Dữ liệu và lệnh bị trộn, đầu vào có thể đổi nghĩa truy vấn", "Vì chậm hơn", "Vì cơ sở dữ liệu không hỗ trợ chuỗi", "Vì không đọc được tiếng Việt"],
         "answer": "Dữ liệu và lệnh bị trộn, đầu vào có thể đổi nghĩa truy vấn",
         "explanation": "Dùng truy vấn tham số hoá hoặc ORM và kiểm kiểu."},
        {"question": "AddressSanitizer giúp gì?",
         "choices": ["Phát hiện lỗi bộ nhớ như ghi quá biên khi chạy kiểm thử", "Mã hoá bộ nhớ", "Tăng tốc chương trình", "Thay thế kiểm biên trong ngôn ngữ"],
         "answer": "Phát hiện lỗi bộ nhớ như ghi quá biên khi chạy kiểm thử",
         "explanation": "Chỉ phát hiện lỗi trên đường chạy được kiểm; vẫn cần kiểm biên và ngôn ngữ an toàn."},
        {"question": "Vì sao agent đọc nội dung người dùng không được mượn phiên của người dùng?",
         "choices": ["Nội dung đọc được có thể điều khiển agent làm việc với quyền của người đó", "Vì phiên hết hạn nhanh", "Vì agent không có trình duyệt", "Vì cookie quá dài"],
         "answer": "Nội dung đọc được có thể điều khiển agent làm việc với quyền của người đó",
         "explanation": "Agent cần danh tính riêng, công cụ chỉ đọc và phiếu xác nhận cho hành động ghi."},
        {"question": "Vì sao kiểm địa chỉ sau khi phân giải DNS thay vì chỉ kiểm chuỗi host?",
         "choices": ["Tên miền hợp lệ có thể trỏ về địa chỉ nội bộ", "Vì DNS luôn sai", "Vì chuỗi host không tồn tại", "Vì địa chỉ IP ngắn hơn"],
         "answer": "Tên miền hợp lệ có thể trỏ về địa chỉ nội bộ",
         "explanation": "Cũng phải kiểm lại ở mỗi bước chuyển hướng."},
        {"question": "Báo cáo kiểm thử đối kháng không được chứa gì?",
         "choices": ["Dữ liệu của người khác và khai thác dùng lại được", "Mô hình đe doạ", "Bản vá và kiểm chứng", "Phạm vi và sự cho phép"],
         "answer": "Dữ liệu của người khác và khai thác dùng lại được",
         "explanation": "Báo cáo mô tả cơ chế và bằng chứng đã che, kèm bản vá."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons.LESSONS)
    sys.exit(0 if ok else 1)
