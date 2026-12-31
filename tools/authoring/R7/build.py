"""Ghi lời giải R7, chạy thử, ghi content/modules/R7.json. Dùng: python3 tools/authoring/R7/build.py

Cần: scikit-learn, pandas, torch, onnx, onnxruntime.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons  # noqa: E402


def q(question, answer, wrong, explanation, pos):
    choices = list(wrong)
    choices.insert(pos, answer)
    return {"question": question, "choices": choices, "answer": answer, "explanation": explanation}


MODULE = {
    "id": "R7",
    "type": "branch",
    "title": "Tối ưu độ chính xác và tốc độ suy luận",
    "order": 15,
    "months": "sau K6",
    "hours": 20,
    "prerequisites": ["K6"],
    "for_contests": [],
    "goal": "Nâng điểm một mô hình theo hai trục mà cuộc thi chấm: độ chính xác (tiền xử lý đúng, không rò rỉ, huấn luyện có hệ thống) và tốc độ (cắt tỉa, lượng tử hoá, chưng cất, KV cache); luôn đo trước, đổi một yếu tố, đo lại, rồi quyết định theo ràng buộc đã nêu.",
    "final_project": "Báo cáo đo độ chính xác và tốc độ suy luận trước và sau tối ưu cho một mô hình của bạn: đề cương có ràng buộc định trước, bộ đo lặp lại được, ít nhất hai kỹ thuật, bảng đánh đổi có p50, p95 và khoảng tin cậy, một quyết định có căn cứ.",
    "project_rubric": [
        "Cách đo (3 điểm): ghi rõ máy, phiên bản, số luồng, kích thước lô; bỏ phần làm nóng; có p50 và p95; người khác chạy lại được.",
        "Độ chính xác (2 điểm): tập test không rò rỉ, không dùng để chọn; chênh lệch có khoảng tin cậy hoặc nhiều hạt giống.",
        "Kỹ thuật (3 điểm): ít nhất hai kỹ thuật, mỗi lần đổi một yếu tố, giải thích vì sao có hoặc không có tác dụng.",
        "Quyết định (1 điểm): theo ràng buộc viết trước khi đo và cách chấm của cuộc thi.",
        "Trình bày (1 điểm): một bảng, một biểu đồ đánh đổi, nêu giới hạn.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 7 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó Cách đo phải từ 2 điểm.",
    ],
    "quiz": [
        q("Vì sao nên đặt bước điền giá trị thiếu vào trong pipeline?", "Để thống kê dùng để điền chỉ học từ phần huấn luyện của mỗi fold",
          ["Để chạy được trên GPU", "Vì scikit-learn không cho làm cách khác", "Để không cần tập validation"],
          "Tính thống kê trên toàn bộ dữ liệu là rò rỉ từ validation sang huấn luyện.", 1),
        q("Nhãn ngẫu nhiên nhưng cross-validation cho độ chính xác 0,9. Khả năng cao nhất là gì?", "Đặc trưng đã được chọn trên toàn bộ dữ liệu trước khi chia fold",
          ["Mô hình rất giỏi", "Dữ liệu quá nhiều", "Learning rate quá nhỏ"],
          "Không có tín hiệu thì điểm đúng phải quanh 0,5; điểm cao là dấu hiệu rò rỉ.", 0),
        q("Nhân hàm mất mát với 100 thì bước đi của Adam (bỏ qua ε) thay đổi thế nào?", "Không đổi",
          ["Tăng 100 lần", "Tăng 10 lần", "Giảm 100 lần"],
          "Tử số và căn của mẫu số cùng nhân 100 nên tỉ số giữ nguyên.", 3),
        q("Cắt tỉa rời rạc 75% trọng số nhưng thời gian chạy không giảm. Vì sao?", "Phép nhân ma trận đặc vẫn tính cả các số 0",
          ["Vì đã quên bias", "Vì mô hình tự mọc lại trọng số", "Vì số 0 chiếm nhiều bộ nhớ hơn"],
          "Cần phần cứng hoặc thư viện hỗ trợ ma trận thưa, hoặc cắt theo cấu trúc.", 2),
        q("Cắt một nửa số kênh ra của một lớp tích chập còn làm giảm phép tính ở đâu?", "Ở lớp kế tiếp, vì số kênh vào giảm theo",
          ["Ở lớp đầu tiên của mạng", "Không ở đâu khác", "Ở hàm mất mát"],
          "Vì vậy cắt theo cấu trúc lợi hai lần.", 0),
        q("Trong công thức r ≈ S × (q − Z), Z là gì?", "Giá trị nguyên tương ứng với số thực 0",
          ["Trọng số lớn nhất", "Số bit", "Sai số làm tròn"],
          "Zero-point bảo đảm số 0 được biểu diễn chính xác.", 2),
        q("Khi nào lượng tử per-channel hơn hẳn per-tensor?", "Khi độ lớn trọng số giữa các kênh lệch nhau nhiều",
          ["Khi mọi kênh giống hệt nhau", "Khi không có trọng số âm", "Khi dùng float16"],
          "Per-tensor dùng một scale theo kênh lớn nhất nên kênh nhỏ bị làm tròn thô.", 1),
        q("Trong chưng cất kiến thức, tăng nhiệt độ T có tác dụng gì?", "Làm phân phối của thầy mềm hơn, lộ quan hệ giữa các lớp",
          ["Làm trò có nhiều tham số hơn", "Làm GPU chạy nhanh hơn", "Biến nhãn mềm thành nhãn cứng"],
          "T lớn kéo các xác suất lại gần nhau, phần nhỏ trở nên đủ lớn để học.", 3),
        q("KV cache lưu gì và đổi lấy gì?", "Key và value của token cũ, đổi bộ nhớ lấy thời gian",
          ["Câu trả lời cũ, đổi chính xác lấy thời gian", "Trọng số mô hình, đổi đĩa lấy RAM", "Gradient, đổi thời gian lấy bộ nhớ"],
          "Bộ nhớ cache tăng tuyến tính theo độ dài ngữ cảnh và số chuỗi phục vụ cùng lúc.", 0),
        q("Báo cáo độ trễ nên có p95 bên cạnh p50 vì sao?", "p95 cho biết các lần chậm mà người dùng vẫn gặp",
          ["p95 luôn nhỏ hơn p50", "p50 không đo được", "p95 là độ chính xác"],
          "Trung vị che mất phần đuôi chậm; ràng buộc phục vụ thường đặt trên p95.", 1),
    ],
}

if __name__ == "__main__":
    sys.exit(0 if build(MODULE, lessons.LESSONS) else 1)
