"""Ghi lời giải K7, chạy thử, ghi content/modules/K7.json. Dùng: python3 tools/authoring/K7/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons_a  # noqa: E402
import lessons_b  # noqa: E402
import lessons_c  # noqa: E402

MODULE = {
    "id": "K7",
    "type": "core",
    "title": "Ứng dụng LLM và AI agent",
    "order": 7,
    "months": "01–02/2028",
    "hours": 70,
    "prerequisites": ["K6"],
    "for_contests": [],
    "goal": "Dùng được mô hình ngôn ngữ lớn trong ứng dụng: hiểu transformer và tokenizer, dùng và tinh chỉnh mô hình với thư viện Transformers, dựng agent gọi công cụ theo vòng Thought-Action-Observation với các khung phổ biến, kết hợp truy hồi tài liệu, gọi API thương mại an toàn, và đánh giá agent bằng bộ kiểm thử tự động.",
    "final_project": "Một agent thật dùng mô hình chỉ dẫn (API hạng miễn phí có ghi hạn mức, hoặc mô hình mở chạy cục bộ) với ít nhất hai công cụ có schema và kiểm đầu vào, trong đó công cụ ghi dữ liệu phải qua bước xác nhận; bộ 20 câu kiểm thử chấm tự động gồm câu một công cụ, hai công cụ, từ chối ngoài phạm vi, chống prompt injection và định dạng đáp án; log vết có che thông tin nhạy cảm; gắn vào app K4 qua endpoint có giới hạn tần suất; README ghi mô hình, giấy phép, hạn mức, rủi ro.",
    "project_rubric": [
        "Agent và công cụ (2 điểm): từ hai công cụ có schema sinh từ chữ ký hàm, kiểm đầu vào; công cụ ghi có xác nhận; giới hạn số bước và timeout.",
        "Bộ kiểm thử (2 điểm): 20 câu phủ năm nhóm; chấm tự động với chuẩn hoá đáp án; đạt từ 80%; câu injection không gọi công cụ ghi.",
        "An toàn (2 điểm): khoá API trong biến môi trường, không có trong repo (quét bằng gitleaks); log che email và dữ liệu cá nhân; nếu thực thi mã thì có sandbox và danh sách import.",
        "Tích hợp (2 điểm): endpoint trong app K4 có xác thực và giới hạn tần suất, test bằng TestClient; hoặc trang Streamlit tương đương.",
        "Phân tích vết (1 điểm): bảng lỗi theo loại từ log; ít nhất một vòng cải tiến có đo trước và sau.",
        "Báo cáo (1 điểm): README ghi mô hình, giấy phép, hạn mức, chi phí ước tính, rủi ro và giới hạn; từ 8 commit.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 16 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; các quiz trên trang Hugging Face đã làm.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục An toàn phải đủ 2 điểm.",
    ],
    "quiz": [
        {"question": "Mô hình decoder với từ vựng 32 000 và d = 512 có embedding bao nhiêu tham số (bỏ qua vị trí)?",
         "choices": ["Khoảng 16,4 triệu", "Khoảng 32 000", "Khoảng 262 144", "Khoảng 1 tỷ"],
         "answer": "Khoảng 16,4 triệu",
         "explanation": "32 000 × 512 = 16 384 000."},
        {"question": "Kiến trúc nào phù hợp nhất cho phân loại email spam và vì sao?",
         "choices": ["Encoder, vì mỗi token nhìn được cả hai phía để biểu diễn câu", "Decoder, vì sinh được văn bản", "Encoder-decoder, vì có hai phần", "Không kiến trúc nào, phải dùng cây quyết định"],
         "answer": "Encoder, vì mỗi token nhìn được cả hai phía để biểu diễn câu",
         "explanation": "Phân loại cần biểu diễn toàn câu; decoder chỉ nhìn về trước."},
        {"question": "Vì sao padding phải đi kèm attention mask?",
         "choices": ["Token đệm sẽ tham gia attention và làm lệch kết quả nếu không bị che", "Để tokenizer chạy nhanh hơn", "Vì mô hình không chấp nhận batch", "Để giảm số tham số"],
         "answer": "Token đệm sẽ tham gia attention và làm lệch kết quả nếu không bị che",
         "explanation": "Mask đặt trọng số attention của token đệm về 0 nên logits câu ngắn giống khi chạy một mình."},
        {"question": "BPE xây từ vựng bằng cách nào?",
         "choices": ["Lặp lại việc ghép cặp ký hiệu liền kề xuất hiện nhiều nhất", "Tách theo khoảng trắng", "Lấy mọi ký tự Unicode", "Chọn ngẫu nhiên các từ"],
         "answer": "Lặp lại việc ghép cặp ký hiệu liền kề xuất hiện nhiều nhất",
         "explanation": "Từ vựng subword cân bằng giữa kích thước và độ dài chuỗi."},
        {"question": "Dynamic padding tiết kiệm gì so với đệm toàn tập?",
         "choices": ["Số token đệm vì mỗi batch chỉ đệm tới câu dài nhất trong batch", "Số tham số mô hình", "Dung lượng đĩa của checkpoint", "Số epoch"],
         "answer": "Số token đệm vì mỗi batch chỉ đệm tới câu dài nhất trong batch",
         "explanation": "Sắp câu theo độ dài trước khi chia batch còn giảm thêm."},
        {"question": "Trong vòng ReAct, ai thực thi công cụ?",
         "choices": ["Mã của agent, sau khi phân tích lời gọi do LLM sinh ra", "Chính LLM", "Người dùng", "Máy chủ của nhà cung cấp mô hình"],
         "answer": "Mã của agent, sau khi phân tích lời gọi do LLM sinh ra",
         "explanation": "LLM chỉ sinh văn bản mô tả hành động; kết quả công cụ được đưa lại thành Observation."},
        {"question": "Stop sequence đặt sau Action để làm gì?",
         "choices": ["Dừng sinh để chờ quan sát thật, tránh LLM tự bịa Observation", "Tiết kiệm token của prompt hệ thống", "Buộc mô hình trả JSON", "Tăng nhiệt độ"],
         "answer": "Dừng sinh để chờ quan sát thật, tránh LLM tự bịa Observation",
         "explanation": "Không có stop sequence, mô hình viết tiếp Observation giả và lập luận trên dữ liệu sai."},
        {"question": "CodeAgent của smolagents cần biện pháp an toàn nào?",
         "choices": ["Thực thi mã trong môi trường cách ly với danh sách import cho phép", "Tắt docstring của công cụ", "Dùng nhiệt độ 0", "Không cần vì mã do LLM sinh luôn an toàn"],
         "answer": "Thực thi mã trong môi trường cách ly với danh sách import cho phép",
         "explanation": "Mã do LLM sinh có thể gọi os, mạng hoặc chạy vô hạn."},
        {"question": "Agentic RAG khác RAG thường ở điểm nào?",
         "choices": ["Agent quyết định khi nào và truy hồi bao nhiêu lần, kết hợp với công cụ khác", "Không cần chỉ mục", "Luôn trả lời không cần tài liệu", "Chỉ dùng một đoạn văn bản"],
         "answer": "Agent quyết định khi nào và truy hồi bao nhiêu lần, kết hợp với công cụ khác",
         "explanation": "RAG thường truy hồi một lần cố định trước khi hỏi LLM."},
        {"question": "Khoá API nên được lưu ở đâu?",
         "choices": ["Biến môi trường hoặc secret manager, không trong mã nguồn", "Trong tệp config.js commit lên repo", "Trong prompt hệ thống", "Trong README"],
         "answer": "Biến môi trường hoặc secret manager, không trong mã nguồn",
         "explanation": "Khoá lộ trên repo công khai bị quét và dùng trộm; phải thu hồi và xoá khỏi lịch sử git."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS + lessons_c.LESSONS)
    sys.exit(0 if ok else 1)
