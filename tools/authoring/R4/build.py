"""Ghi lời giải R4, chạy thử, ghi content/modules/R4.json. Dùng: python3 tools/authoring/R4/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons  # noqa: E402

MODULE = {
    "id": "R4",
    "type": "branch",
    "title": "Công cụ AI và viết prompt",
    "order": 12,
    "months": "sau K1",
    "hours": 10,
    "prerequisites": ["K1"],
    "for_contests": [],
    "goal": "Hiểu LLM ở mức đủ để dùng đúng (dự đoán token, fine-tuning so với prompt, giới hạn bịa), gọi được Gemini API hạng miễn phí an toàn, viết prompt có hệ thống theo chiến lược của tài liệu Google, và duy trì bộ prompt bằng ca thử tự động thay vì cảm tính.",
    "final_project": "Bộ prompt có phiên bản cho một tác vụ học tập của chính bạn, kèm 15 ca thử (thường, bẫy, định dạng) chấm tự động bằng mã, bộ chạy ghi nhật ký JSON Lines không lộ khoá, bảng so sánh ít nhất hai phiên bản, và README ghi dữ liệu không được gửi lên API.",
    "project_rubric": [
        "Đặc tả tác vụ (2 điểm): đầu vào, đầu ra, điều cấm, định dạng rõ; tác vụ là của chính bạn.",
        "Bộ ca thử (3 điểm): 15 ca đủ ba nhóm; tiêu chí kiểm được bằng mã; phân biệt được phiên bản prompt tốt và xấu.",
        "Bộ chạy (2 điểm): mẫu tách khỏi dữ liệu; client chung thật hoặc giả; nhật ký không có khoá.",
        "Vòng sửa (2 điểm): từ hai phiên bản với kết quả đo; mỗi vòng đổi một điều và ghi lại.",
        "An toàn và README (1 điểm): khoá trong biến môi trường; nêu dữ liệu không gửi và điều kiện hạng Free.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 3 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; làm quiz của module ML Crash Course.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó Bộ ca thử phải từ 2 điểm.",
    ],
    "quiz": [
        {"question": "Ở mức cơ bản, mô hình ngôn ngữ làm gì?",
         "choices": ["Dự đoán token tiếp theo theo xác suất", "Tra cứu câu trả lời trong cơ sở dữ liệu", "Chạy mã để tính kết quả", "Ghi nhớ nguyên văn mọi tài liệu"],
         "answer": "Dự đoán token tiếp theo theo xác suất",
         "explanation": "Vì vậy câu trả lời 'hợp lý' chưa chắc 'đúng'."},
        {"question": "Cách nào KHÔNG thay đổi tham số của mô hình?",
         "choices": ["Prompt engineering", "Fine-tuning", "Distillation", "Huấn luyện lại từ đầu"],
         "answer": "Prompt engineering",
         "explanation": "Fine-tuning cập nhật tham số; distillation tạo mô hình nhỏ mới."},
        {"question": "Few-shot prompt là gì?",
         "choices": ["Prompt có vài cặp ví dụ đầu vào và đầu ra trước câu hỏi thật", "Prompt rất ngắn", "Prompt chạy nhiều lần", "Prompt không có chỉ dẫn"],
         "answer": "Prompt có vài cặp ví dụ đầu vào và đầu ra trước câu hỏi thật",
         "explanation": "Ví dụ phải nhất quán định dạng để mô hình bắt chước đúng."},
        {"question": "Distillation theo ML Crash Course là gì?",
         "choices": ["Mô hình lớn gán nhãn dữ liệu để huấn luyện mô hình nhỏ rẻ hơn", "Nén tệp mô hình bằng zip", "Xoá bớt dữ liệu huấn luyện", "Tăng nhiệt độ khi sinh"],
         "answer": "Mô hình lớn gán nhãn dữ liệu để huấn luyện mô hình nhỏ rẻ hơn",
         "explanation": "Mô hình trò thường kém chính xác hơn thầy một chút."},
        {"question": "Khoá Gemini API nên để ở đâu?",
         "choices": ["Biến môi trường hoặc secret manager, không trong mã và nhật ký", "Trong tệp prompt", "Trong README", "Trong tên tệp"],
         "answer": "Biến môi trường hoặc secret manager, không trong mã và nhật ký",
         "explanation": "Nhật ký chạy prompt cũng không được chứa khoá."},
        {"question": "Hạng Free của Gemini API có điều kiện gì đáng chú ý?",
         "choices": ["Có hạn mức và nội dung có thể được dùng để cải thiện sản phẩm của Google", "Không giới hạn gì", "Chỉ dùng được một lần", "Bắt buộc trả phí sau 7 ngày"],
         "answer": "Có hạn mức và nội dung có thể được dùng để cải thiện sản phẩm của Google",
         "explanation": "Vì vậy không gửi dữ liệu cá nhân hoặc bài làm của người khác."},
        {"question": "Theo tài liệu Prompt design strategies, prompt rõ và cụ thể gồm gì?",
         "choices": ["Đầu vào, ràng buộc, định dạng đầu ra", "Chỉ một câu hỏi ngắn", "Càng nhiều từ khoá càng tốt", "Chỉ tên mô hình"],
         "answer": "Đầu vào, ràng buộc, định dạng đầu ra",
         "explanation": "Cộng thêm ngữ cảnh và ví dụ khi cần."},
        {"question": "Nhiệt độ thấp phù hợp với việc nào?",
         "choices": ["Chấm đúng sai hoặc trích xuất cần ổn định", "Gợi ý đề tài sáng tạo", "Viết truyện", "Đặt tên thương hiệu"],
         "answer": "Chấm đúng sai hoặc trích xuất cần ổn định",
         "explanation": "Nhiệt độ cao tăng đa dạng, giảm ổn định."},
        {"question": "Vì sao tách prompt thành nhiều bước?",
         "choices": ["Kiểm được từng đầu ra và thử lại đúng chỗ sai", "Để tốn nhiều token hơn", "Vì mô hình không đọc được prompt dài", "Để không cần ca thử"],
         "answer": "Kiểm được từng đầu ra và thử lại đúng chỗ sai",
         "explanation": "Mục Break down prompts into components."},
        {"question": "Bộ ca thử prompt nên có nhóm ca nào ngoài ca thường?",
         "choices": ["Ca bẫy (sai tiền đề, ngoài phạm vi) và ca định dạng", "Chỉ ca dễ", "Ca trùng nhau", "Không cần ca nào"],
         "answer": "Ca bẫy (sai tiền đề, ngoài phạm vi) và ca định dạng",
         "explanation": "Ca bẫy phát hiện prompt không biết từ chối hoặc bịa."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons.LESSONS)
    sys.exit(0 if ok else 1)
