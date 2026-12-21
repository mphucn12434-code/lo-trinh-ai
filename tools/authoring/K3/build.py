"""Ghi lời giải K3, chạy thử, ghi content/modules/K3.json. Dùng: python3 tools/authoring/K3/build.py"""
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
    "id": "K3",
    "type": "core",
    "title": "Dữ liệu và tư duy tính toán",
    "order": 3,
    "months": "05–06/2027",
    "hours": 60,
    "prerequisites": ["K2"],
    "for_contests": [],
    "goal": "Biến một câu hỏi thành mô hình tính toán (tối ưu, đồ thị, mô phỏng ngẫu nhiên, ước lượng có khoảng tin cậy, khớp mô hình) và phân tích một bảng dữ liệu thật bằng pandas, trình bày bằng đồ thị.",
    "final_project": "Một notebook phân tích một bộ dữ liệu mở của NASA (gợi ý: GISTEMP v4 của NASA GISS). Notebook mở đầu bằng một câu hỏi, ghi nguồn dữ liệu và ngày truy cập, có bước làm sạch, ít nhất 3 đồ thị có nhãn đầy đủ, một ước lượng xu hướng kèm độ không chắc chắn, và phần kết luận nêu cả giới hạn của phân tích. Notebook chạy lại từ đầu không lỗi và được đưa lên repo GitHub đã lập ở K2.",
    "project_rubric": [
        "Câu hỏi và nguồn (1,5 điểm): câu hỏi trả lời được bằng dữ liệu; ghi tên bộ dữ liệu, địa chỉ, ngày truy cập và cách trích dẫn mà nguồn yêu cầu.",
        "Làm sạch (2 điểm): xử lý kiểu dữ liệu và giá trị thiếu có giải thích; nêu số hàng trước và sau; không sửa tay file gốc.",
        "Đồ thị (2,5 điểm): từ 3 đồ thị, mỗi đồ thị trả lời một câu hỏi nhỏ, có tiêu đề, nhãn trục kèm đơn vị, chú giải; chọn đúng loại đồ thị.",
        "Ước lượng (2 điểm): một xu hướng hoặc một giá trị trung bình kèm khoảng tin cậy hoặc khoảng bootstrap; nêu cách tính.",
        "Kết luận (1 điểm): trả lời câu hỏi bằng con số lấy từ phân tích; nêu ít nhất hai giới hạn.",
        "Chạy lại được (1 điểm): Restart and Run All không lỗi; script kiem_tra_notebook của bài 15 trả về danh sách rỗng; notebook nằm trong repo có commit rõ ràng.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 15 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Đồ thị phải được ít nhất 2 điểm.",
    ],
    "quiz": [
        {"question": "Điều nào đúng về thuật toán tham lam cho bài toán 0/1 knapsack?",
         "choices": ["Chạy nhanh nhưng không bảo đảm cho lời giải tối ưu",
                     "Luôn cho lời giải tối ưu nếu sắp theo tỉ số giá trị trên khối lượng",
                     "Phải thử mọi tập con của các món",
                     "Chỉ dùng được khi mọi món có cùng khối lượng"],
         "answer": "Chạy nhanh nhưng không bảo đảm cho lời giải tối ưu",
         "explanation": "Tham lam chỉ sắp xếp rồi duyệt một lượt nên nhanh, nhưng có bộ dữ liệu mà mọi tiêu chí sắp xếp đều bỏ lỡ lời giải tối ưu, kể cả tỉ số giá trị trên khối lượng."},
        {"question": "Quy hoạch động chỉ có lợi khi bài toán có hai tính chất nào?",
         "choices": ["Optimal substructure và overlapping subproblems",
                     "Dữ liệu đã sắp xếp và không có phần tử trùng",
                     "Số món nhỏ hơn 20 và sức chứa là số chẵn",
                     "Hàm mục tiêu tuyến tính và ràng buộc tuyến tính"],
         "answer": "Optimal substructure và overlapping subproblems",
         "explanation": "Lời giải tối ưu ghép được từ lời giải tối ưu của bài toán con, và các bài toán con lặp lại nên ghi nhớ mới tiết kiệm được việc."},
        {"question": "Trên một đồ thị không trọng số, BFS từ nút nguồn tìm được gì?",
         "choices": ["Đường đi có ít cạnh nhất tới mỗi nút tới được",
                     "Đường đi có tổng trọng số nhỏ nhất trong mọi trường hợp",
                     "Đường đi dài nhất tới mỗi nút",
                     "Mọi chu trình của đồ thị"],
         "answer": "Đường đi có ít cạnh nhất tới mỗi nút tới được",
         "explanation": "BFS mở rộng theo từng lớp cách nguồn 1, 2, 3 cạnh, nên lần đầu chạm một nút là qua đường ít cạnh nhất."},
        {"question": "Tung một xúc xắc cân đối 4 lần. Xác suất ra ít nhất một mặt 6 gần với giá trị nào nhất?",
         "choices": ["0,52", "0,67", "0,17", "0,48"],
         "answer": "0,52",
         "explanation": "Phần bù: 1 − (5/6)⁴ = 671/1296, khoảng 0,518. Giá trị 0,48 là xác suất không ra mặt 6 nào."},
        {"question": "Muốn sai số chuẩn của trung bình mẫu giảm còn một nửa, cỡ mẫu phải thay đổi thế nào?",
         "choices": ["Tăng lên 4 lần", "Tăng lên 2 lần", "Giảm còn một nửa", "Tăng lên 16 lần"],
         "answer": "Tăng lên 4 lần",
         "explanation": "Sai số chuẩn bằng s chia căn n; căn của 4n bằng 2 căn n."},
        {"question": "Một khoảng tin cậy 95% cho trung bình của tổng thể được hiểu đúng là gì?",
         "choices": ["Nếu lặp lại việc lấy mẫu nhiều lần, khoảng 95% các khoảng lập theo cách này chứa trung bình thật",
                     "95% số quan sát trong mẫu nằm trong khoảng đó",
                     "Trung bình thật có 95% khả năng bằng đúng trung bình mẫu",
                     "Mẫu đã bao phủ 95% tổng thể"],
         "answer": "Nếu lặp lại việc lấy mẫu nhiều lần, khoảng 95% các khoảng lập theo cách này chứa trung bình thật",
         "explanation": "Mức tin cậy mô tả phương pháp lập khoảng qua nhiều lần lặp, không mô tả tỉ lệ dữ liệu nằm trong khoảng."},
        {"question": "Khi tăng bậc đa thức khớp vào cùng một tập huấn luyện, R² tính trên chính tập đó thay đổi thế nào?",
         "choices": ["Không bao giờ giảm", "Luôn giảm", "Tăng rồi giảm khi overfit", "Không đổi"],
         "answer": "Không bao giờ giảm",
         "explanation": "Đa thức bậc cao chứa mọi đa thức bậc thấp hơn, nên khớp tối ưu trên tập huấn luyện không thể tệ đi. Vì vậy R² huấn luyện không dùng để chọn bậc."},
        {"question": "Dấu hiệu nào cho thấy mô hình overfit?",
         "choices": ["Lỗi trên tập huấn luyện thấp nhưng lỗi trên tập kiểm tra cao hơn rõ rệt",
                     "Lỗi trên cả hai tập đều cao",
                     "Lỗi trên tập kiểm tra thấp hơn trên tập huấn luyện",
                     "Mô hình có ít tham số hơn số điểm dữ liệu"],
         "answer": "Lỗi trên tập huấn luyện thấp nhưng lỗi trên tập kiểm tra cao hơn rõ rệt",
         "explanation": "Mô hình đã khớp cả nhiễu của tập huấn luyện nên dự đoán kém trên dữ liệu mới. Lỗi cao ở cả hai tập là underfit."},
        {"question": "Trong pandas, lệnh nào ghép bảng diem với bảng sinh_vien mà giữ lại mọi hàng của diem, kể cả hàng không tìm thấy sinh viên tương ứng?",
         "choices": ["diem.merge(sinh_vien, on=\"ma_sv\", how=\"left\")",
                     "diem.merge(sinh_vien, on=\"ma_sv\", how=\"inner\")",
                     "pd.concat([diem, sinh_vien])",
                     "diem.groupby(\"ma_sv\").sum()"],
         "answer": "diem.merge(sinh_vien, on=\"ma_sv\", how=\"left\")",
         "explanation": "Left merge giữ mọi hàng của bảng bên trái và điền giá trị thiếu cho cột của bảng bên phải khi không khớp khoá. Inner merge sẽ bỏ các hàng không khớp."},
        {"question": "Muốn xem phân phối của một biến số, ví dụ thời gian phản hồi của 500 yêu cầu, nên dùng loại đồ thị nào?",
         "choices": ["Histogram", "Line chart", "Heatmap", "Bar chart của giá trị trung bình"],
         "answer": "Histogram",
         "explanation": "Histogram cho thấy giá trị tập trung ở đâu, lệch về phía nào và có đuôi dài không; trung bình trên bar chart che mất các điều đó."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS + lessons_c.LESSONS)
    sys.exit(0 if ok else 1)
