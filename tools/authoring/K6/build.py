"""Ghi lời giải K6, chạy thử, ghi content/modules/K6.json. Dùng: python3 tools/authoring/K6/build.py"""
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
    "id": "K6",
    "type": "core",
    "title": "Học sâu cơ bản",
    "order": 6,
    "months": "11–12/2027",
    "hours": 60,
    "prerequisites": ["K5"],
    "for_contests": [],
    "goal": "Dựng và huấn luyện mạng sâu bằng PyTorch cho ảnh (CNN), chuỗi (RNN, attention, transformer), mô hình sinh (autoencoder, VAE) và học tăng cường (MDP, Q-learning, policy gradient); hiểu giới hạn của học sâu (độ không chắc chắn, đối kháng, thiên lệch) và tinh chỉnh một mô hình có sẵn bằng LoRA trên GPU cá nhân.",
    "final_project": "Một lần tinh chỉnh thật trên RTX 5070: chọn mô hình nhỏ có sẵn với giấy phép cho phép và dữ liệu có giấy phép (có thể tự tạo), huấn luyện bằng LoRA hoặc toàn bộ với mixed precision, checkpoint và seed; đo chất lượng trước và sau trên bộ test tách riêng và đo độ trễ suy luận; báo cáo trong README kèm bảng số liệu, cấu hình, các lần thất bại và cách xử lý; mã và checkpoint nhỏ (hoặc adapter LoRA) đưa lên repo.",
    "project_rubric": [
        "Chọn mô hình và dữ liệu (2 điểm): giấy phép rõ; kích thước vừa 12 GB có tính toán; dữ liệu tách train, eval, test không rò rỉ.",
        "Huấn luyện (2 điểm): LoRA hoặc toàn bộ có lý do; mixed precision, accumulation, checkpoint; seed cố định; chạy lại được từ checkpoint.",
        "Đánh giá (2 điểm): chỉ số tác vụ trước và sau trên test; độ trễ trung vị và p90; nêu baseline.",
        "Phân tích (2 điểm): ít nhất một thí nghiệm đổi siêu tham số (r, learning rate, số bước) và đường cong mất mát train, eval; nhận xét overfit hay chưa.",
        "Trung thực và giới hạn (1 điểm): ghi các lần hết bộ nhớ, phân kỳ, kết quả không như mong đợi và cách xử lý; nêu rủi ro của mô hình.",
        "Lịch sử làm việc (1 điểm): từ 8 commit có thông điệp rõ; README có lệnh chạy lại.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 14 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; ba Software Lab của 6.S191 có notebook đã chạy.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Đánh giá phải đủ 2 điểm.",
    ],
    "quiz": [
        {"question": "Vòng huấn luyện PyTorch chuẩn gồm các bước theo thứ tự nào?",
         "choices": ["zero_grad, forward, loss, backward, step", "step, backward, forward, loss", "forward, step, backward, zero_grad", "backward, forward, loss, step"],
         "answer": "zero_grad, forward, loss, backward, step",
         "explanation": "Xoá gradient cũ, tính đầu ra và mất mát, lan truyền ngược rồi cập nhật tham số."},
        {"question": "Ảnh 28×28, lớp tích chập kernel 5×5, stride 1, không padding cho đầu ra kích thước bao nhiêu?",
         "choices": ["24×24", "28×28", "14×14", "23×23"],
         "answer": "24×24",
         "explanation": "(28 − 5 + 0)/1 + 1 = 24."},
        {"question": "Vì sao CNN cần ít tham số hơn mạng dày đặc trên ảnh?",
         "choices": ["Bộ lọc được chia sẻ trên mọi vị trí của ảnh", "CNN không có bias", "CNN chỉ dùng một kênh", "CNN không có lớp dày đặc"],
         "answer": "Bộ lọc được chia sẻ trên mọi vị trí của ảnh",
         "explanation": "Một bộ lọc 3×3 có 9 trọng số dùng lại cho mọi vị trí, thay vì mỗi pixel đầu vào một trọng số riêng."},
        {"question": "Trong RNN, gradient biến mất theo độ dài chuỗi chủ yếu vì",
         "choices": ["Tích lặp lại của các thừa số nhỏ hơn 1 qua nhiều bước thời gian", "Trọng số không được chia sẻ", "Hàm mất mát không lồi", "Batch quá lớn"],
         "answer": "Tích lặp lại của các thừa số nhỏ hơn 1 qua nhiều bước thời gian",
         "explanation": "∂h_T/∂h_1 là tích T−1 thừa số dạng w·tanh'; LSTM dùng đường cộng và cổng để giảm hiện tượng này."},
        {"question": "Self-attention không có positional encoding thì thiếu thông tin gì?",
         "choices": ["Thứ tự của các token", "Giá trị của các token", "Số lượng token", "Nhãn của chuỗi"],
         "answer": "Thứ tự của các token",
         "explanation": "Attention là tổng có trọng số trên tập token, bất biến với hoán vị, nên cần mã hoá vị trí."},
        {"question": "Số hạng KL trong mất mát của VAE có tác dụng gì?",
         "choices": ["Kéo phân phối ẩn về chuẩn tắc để lấy mẫu từ N(0, I) sinh được dữ liệu hợp lý", "Giảm lỗi tái tạo", "Tăng tốc huấn luyện", "Thay thế reparameterization"],
         "answer": "Kéo phân phối ẩn về chuẩn tắc để lấy mẫu từ N(0, I) sinh được dữ liệu hợp lý",
         "explanation": "Không có KL, không gian ẩn có lỗ hổng và decoder không sinh được từ vùng chưa thấy."},
        {"question": "Value iteration cập nhật V(s) theo công thức nào?",
         "choices": ["max theo a của [R(s,a) + γ Σ T(s,a,s') V(s')]", "trung bình theo a của R(s,a)", "V(s) + α(r − V(s))", "Σ T(s,a,s') R(s')"],
         "answer": "max theo a của [R(s,a) + γ Σ T(s,a,s') V(s')]",
         "explanation": "Lấy hành động tốt nhất theo giá trị kỳ vọng một bước cộng giá trị chiết khấu của trạng thái sau."},
        {"question": "Q-learning khác value iteration ở chỗ",
         "choices": ["Không cần biết T và R, học từ các chuyển tiếp quan sát được", "Luôn hội tụ nhanh hơn", "Chỉ dùng cho trạng thái liên tục", "Không cần chiết khấu"],
         "answer": "Không cần biết T và R, học từ các chuyển tiếp quan sát được",
         "explanation": "Q-learning cập nhật Q(s,a) theo mẫu (s, a, r, s') mà không có mô hình môi trường."},
        {"question": "Ước lượng gradient REINFORCE trừ đi baseline b(s) có tác dụng gì?",
         "choices": ["Giảm phương sai mà không làm chệch kỳ vọng", "Làm chệch để hội tụ nhanh", "Tăng khám phá", "Thay thế hàm giá trị"],
         "answer": "Giảm phương sai mà không làm chệch kỳ vọng",
         "explanation": "Kỳ vọng của b·∇log π bằng 0 vì Σ∇π = ∇1 = 0."},
        {"question": "LoRA tinh chỉnh một lớp tuyến tính bằng cách",
         "choices": ["Đóng băng W và học thêm tích hai ma trận hạng thấp BA cộng vào W", "Huấn luyện lại toàn bộ W với learning rate nhỏ", "Xoá bớt một nửa cột của W", "Thay W bằng ma trận đơn vị"],
         "answer": "Đóng băng W và học thêm tích hai ma trận hạng thấp BA cộng vào W",
         "explanation": "Số tham số huấn luyện chỉ còn 2·d·r, tiết kiệm bộ nhớ cho gradient và trạng thái Adam."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS + lessons_c.LESSONS)
    sys.exit(0 if ok else 1)
