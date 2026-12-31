"""Ghi lời giải K5, chạy thử, ghi content/modules/K5.json. Dùng: python3 tools/authoring/K5/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons_a  # noqa: E402
import lessons_b  # noqa: E402
import lessons_c  # noqa: E402
import lessons_d  # noqa: E402

MODULE = {
    "id": "K5",
    "type": "core",
    "title": "Học máy cơ bản",
    "order": 5,
    "months": "09–10/2027",
    "hours": 110,
    "prerequisites": ["K4"],
    "for_contests": [],
    "goal": "Hiểu học có giám sát như bài toán tối ưu: từ xác suất nền, bộ phân loại tuyến tính, perceptron, hồi quy logistic và tuyến tính, đặc trưng, tới mạng nơ-ron và cách huấn luyện; biết chuẩn bị dữ liệu, đánh giá đúng cách (validation, ma trận nhầm lẫn, AUC, công bằng) và đưa mô hình vào ứng dụng.",
    "final_project": "Một mô hình học máy trên dữ liệu thật (ưu tiên bộ dữ liệu K3 hoặc dữ liệu mở có giấy phép) với quy trình đầy đủ: tách test trước, chọn siêu tham số bằng validation hoặc cross-validation, báo cáo trên test kèm baseline và chỉ số theo nhóm nếu có nhóm nhạy cảm; pipeline gồm tiền xử lý lưu bằng joblib; gắn vào app K4 qua endpoint FastAPI có kiểm dữ liệu vào và test, hoặc qua trang Streamlit; README ghi dữ liệu, giấy phép, chỉ số, giới hạn.",
    "project_rubric": [
        "Quy trình dữ liệu (2 điểm): tách test trước mọi lựa chọn; chia theo thời gian nếu có thời gian; tiền xử lý fit trên train và nằm trong pipeline.",
        "Chọn mô hình (2 điểm): có baseline; thử từ đơn giản tới phức tạp; siêu tham số chọn bằng validation hoặc CV, ghi lại cấu hình và seed.",
        "Đánh giá (2 điểm): chỉ số phù hợp bài toán (F1, AUC hoặc MAE, R²) trên test; ma trận nhầm lẫn hoặc phân tích lỗi; chỉ số theo nhóm hoặc ghi rõ vì sao không áp dụng.",
        "Tích hợp (2 điểm): endpoint hoặc trang dự đoán nạp mô hình một lần, kiểm đầu vào, có test tự động chạy bằng pytest hoặc AppTest.",
        "Báo cáo (1 điểm): README ghi nguồn dữ liệu, giấy phép, cách chạy lại, giới hạn và rủi ro.",
        "Lịch sử làm việc (1 điểm): từ 8 commit có thông điệp rõ; notebook hoặc script chạy lại từ đầu không lỗi.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 27 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; các bài 6.036 có làm Exercises trên Open Learning Library.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Quy trình dữ liệu phải đủ 2 điểm.",
    ],
    "quiz": [
        {"question": "Một xét nghiệm có độ nhạy 95%, độ đặc hiệu 98%, bệnh hiếm 2%. Xác suất người dương tính thật sự có bệnh gần nhất với giá trị nào?",
         "choices": ["Khoảng 0,5", "Khoảng 0,95", "Khoảng 0,98", "Khoảng 0,02"],
         "answer": "Khoảng 0,5",
         "explanation": "Bayes: 0,95·0,02 / (0,95·0,02 + 0,02·0,98) ≈ 0,49; số dương tính giả từ 98% người khoẻ gần bằng số dương tính thật."},
        {"question": "Perceptron cập nhật θ khi nào?",
         "choices": ["Khi y(θ·x) ≤ 0, tức điểm bị phân loại sai hoặc nằm trên siêu phẳng", "Sau mỗi điểm, bất kể đúng sai", "Chỉ khi lỗi huấn luyện lớn hơn 50%", "Khi ‖θ‖ vượt một ngưỡng"],
         "answer": "Khi y(θ·x) ≤ 0, tức điểm bị phân loại sai hoặc nằm trên siêu phẳng",
         "explanation": "Thuật toán chỉ sửa θ ← θ + yx tại điểm sai; điểm đúng không đổi gì."},
        {"question": "Định lý hội tụ perceptron chặn số lần cập nhật bởi đại lượng nào?",
         "choices": ["(R/γ)² với R là bán kính dữ liệu và γ là lề", "Số điểm dữ liệu n", "Số chiều d", "Không có cận, chỉ hội tụ khi may mắn"],
         "answer": "(R/γ)² với R là bán kính dữ liệu và γ là lề",
         "explanation": "Lề càng nhỏ so với bán kính thì càng nhiều lần sai; dữ liệu không tách được thì không áp dụng."},
        {"question": "Vì sao tập XOR cần biến đổi đặc trưng trước khi dùng bộ phân loại tuyến tính?",
         "choices": ["Không có siêu phẳng nào tách đúng bốn điểm; thêm đặc trưng như x₁x₂ thì tách được", "Vì dữ liệu có quá ít điểm", "Vì nhãn không phải ±1", "Vì perceptron chỉ chạy trên dữ liệu một chiều"],
         "answer": "Không có siêu phẳng nào tách đúng bốn điểm; thêm đặc trưng như x₁x₂ thì tách được",
         "explanation": "Bốn bất đẳng thức của XOR mâu thuẫn nhau; trong không gian đặc trưng mở rộng thì tuyến tính."},
        {"question": "Hồi quy logistic tối ưu mất mát nào và vì sao không dùng lỗi 0-1?",
         "choices": ["NLL (log loss), vì lỗi 0-1 không có gradient hữu ích", "MSE, vì NLL không lồi", "Lỗi 0-1, vì đó là tiêu chí cuối cùng", "Hinge loss, vì nhanh hơn"],
         "answer": "NLL (log loss), vì lỗi 0-1 không có gradient hữu ích",
         "explanation": "Lỗi 0-1 là hàm bậc thang, gradient bằng 0 gần khắp nơi; NLL trơn và lồi nên gradient descent hoạt động."},
        {"question": "Khi XᵀX suy biến (đặc trưng phụ thuộc tuyến tính), cách nào cho nghiệm hồi quy luôn tồn tại?",
         "choices": ["Ridge regression: thêm λI vào XᵀX", "Tăng learning rate", "Bỏ cột 1", "Nhân đôi dữ liệu"],
         "answer": "Ridge regression: thêm λI vào XᵀX",
         "explanation": "XᵀX + λI luôn xác định dương với λ > 0 nên khả nghịch; đồng thời thu nhỏ θ."},
        {"question": "Mất mát huấn luyện tiếp tục giảm nhưng mất mát validation bắt đầu tăng. Kết luận và cách xử lý?",
         "choices": ["Overfit; dừng sớm, tăng regularization hoặc giảm độ phức tạp", "Underfit; tăng số nơ-ron", "Learning rate quá nhỏ; tăng η", "Dữ liệu có NaN; làm sạch lại"],
         "answer": "Overfit; dừng sớm, tăng regularization hoặc giảm độ phức tạp",
         "explanation": "Khoảng cách giữa hai đường cong là dấu hiệu mô hình khớp nhiễu của tập huấn luyện."},
        {"question": "Trong lan truyền ngược với đầu ra sigmoid và mất mát NLL, đạo hàm của mất mát theo tiền kích hoạt đầu ra là gì?",
         "choices": ["σ(z) − y", "y − σ(z)²", "σ'(z)", "−y ln σ(z)"],
         "answer": "σ(z) − y",
         "explanation": "Kết hợp σ' = σ(1 − σ) với đạo hàm của NLL theo σ cho dạng gọn (σ − y)."},
        {"question": "Bộ lọc gắn cờ 60 bài, 40 bài đúng là vi phạm, trong tổng 50 bài vi phạm thật. Precision và recall là bao nhiêu?",
         "choices": ["Precision 0,67; recall 0,8", "Precision 0,8; recall 0,67", "Precision 0,97; recall 0,97", "Precision 0,4; recall 0,6"],
         "answer": "Precision 0,67; recall 0,8",
         "explanation": "Precision = 40/60, recall = 40/50; accuracy 97% che mất việc bỏ sót 10 bài."},
        {"question": "Điều nào đúng về quy trình chọn siêu tham số?",
         "choices": ["Chọn bằng validation hoặc CV trên phần huấn luyện, chỉ báo cáo trên test một lần ở cuối", "Chọn bằng lỗi huấn luyện vì nhanh", "Chọn bằng test để kết quả chính xác nhất", "Không cần chọn nếu dùng mạng nơ-ron"],
         "answer": "Chọn bằng validation hoặc CV trên phần huấn luyện, chỉ báo cáo trên test một lần ở cuối",
         "explanation": "Dùng test để chọn làm điểm số test lạc quan; lỗi huấn luyện luôn ưu ái mô hình phức tạp."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS + lessons_c.LESSONS + lessons_d.LESSONS)
    sys.exit(0 if ok else 1)
