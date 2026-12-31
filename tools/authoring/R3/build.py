"""Ghi lời giải R3, chạy thử, ghi content/modules/R3.json. Dùng: python3 tools/authoring/R3/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons  # noqa: E402

MODULE = {
    "id": "R3",
    "type": "branch",
    "title": "Fintech và trải nghiệm khách hàng ngân hàng",
    "order": 11,
    "months": "sau K5",
    "hours": 20,
    "prerequisites": ["K5"],
    "for_contests": [],
    "goal": "Hiểu fintech theo khung của MIT 15.S08 ở các mảng gắn với AI và trải nghiệm khách hàng (AI trong tài chính, open API, thanh toán, tín dụng, ngân hàng số), nắm các vấn đề công bằng, giải thích, riêng tư, và dựng được nguyên mẫu đo được (phễu, chatbot ý định, API đồng ý, thẻ điểm giải thích được) cho hackathon ngân hàng.",
    "final_project": "Bản phân tích 900 đến 1 200 từ về một hành trình khách hàng ngân hàng (theo mẫu bài tập cá nhân của 15.S08, có đánh giá riêng về tác động kinh doanh), kèm nguyên mẫu FastAPI chạy một lệnh gồm phễu hành trình, chatbot ý định có ngưỡng, API đồng ý kiểu open banking và endpoint báo cáo ba chỉ số; phụ lục rủi ro theo bốn vấn đề công bằng, giải thích, riêng tư, bền vững.",
    "project_rubric": [
        "Hành trình và điểm đau (2 điểm): một nhóm khách, bằng chứng từ ít nhất 3 cuộc trò chuyện hoặc số liệu công khai có nguồn.",
        "Phân tích cạnh tranh và đề xuất (2 điểm): ngân hàng, big tech, fintech; đề xuất có đánh giá riêng với số.",
        "Nguyên mẫu (3 điểm): ba thành phần chạy bằng TestClient; báo cáo trả đúng chỉ số; chatbot có ngưỡng chuyển nhân viên.",
        "Rủi ro và tuân thủ (2 điểm): bảng theo bốn vấn đề của Class 3; đồng ý có phạm vi, hạn, thu hồi, nhật ký; không dữ liệu nhạy cảm trong log.",
        "Trình bày (1 điểm): đúng độ dài, người không chuyên đọc hiểu, đối chiếu tiêu chí cuộc thi.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 8 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; xem 7 video class đã chọn.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Nguyên mẫu phải từ 2 điểm.",
    ],
    "quiz": [
        {"question": "Theo Gensler, ba nhóm chơi chính trong fintech là ai?",
         "choices": ["Ngân hàng truyền thống, big tech, startup fintech", "Chính phủ, trường đại học, báo chí", "Sàn chứng khoán, quỹ, môi giới", "Nhà mạng, nhà bán lẻ, hãng xe"],
         "answer": "Ngân hàng truyền thống, big tech, startup fintech",
         "explanation": "Mỗi nhóm có lợi thế khác nhau về niềm tin, dữ liệu và trải nghiệm."},
        {"question": "Vì sao độ chính xác 99,5% không đủ để đánh giá mô hình phát hiện gian lận?",
         "choices": ["Vì gian lận chỉ chiếm phần rất nhỏ nên đoán 'không gian lận' cho tất cả cũng đạt mức đó", "Vì mô hình phải đạt 100%", "Vì ngân hàng không dùng độ chính xác", "Vì dữ liệu luôn sai"],
         "answer": "Vì gian lận chỉ chiếm phần rất nhỏ nên đoán 'không gian lận' cho tất cả cũng đạt mức đó",
         "explanation": "Dùng precision, recall và PR-AUC."},
        {"question": "Bốn vấn đề chính sách công với AI trong tài chính theo Class 3 là gì?",
         "choices": ["Công bằng, giải thích được, riêng tư, bền vững", "Tốc độ, giá, màu sắc, thương hiệu", "Lãi suất, tỉ giá, lạm phát, thuế", "GPU, dữ liệu, mã nguồn, giấy phép"],
         "answer": "Công bằng, giải thích được, riêng tư, bền vững",
         "explanation": "Mô hình tín dụng phải đo được theo nhóm và giải thích được lý do từ chối."},
        {"question": "Open API khác screen scraping ở điểm nào?",
         "choices": ["Khách cấp đồng ý có phạm vi, thời hạn và thu hồi được, không đưa mật khẩu cho bên thứ ba", "Open API chậm hơn", "Screen scraping an toàn hơn", "Không khác gì"],
         "answer": "Khách cấp đồng ý có phạm vi, thời hạn và thu hồi được, không đưa mật khẩu cho bên thứ ba",
         "explanation": "Screen scraping cần mật khẩu và không giới hạn phạm vi."},
        {"question": "RPA trong ngân hàng là gì?",
         "choices": ["Phần mềm bắt chước thao tác người trên giao diện cũ để tự động hoá quy trình", "Một chuẩn API mở", "Một loại thẻ tín dụng", "Một thuật toán học sâu"],
         "answer": "Phần mềm bắt chước thao tác người trên giao diện cũ để tự động hoá quy trình",
         "explanation": "Dùng khi hệ thống lõi chưa có API."},
        {"question": "Ba bước của một giao dịch thẻ là gì?",
         "choices": ["Uỷ quyền, bù trừ, quyết toán", "Đăng ký, đăng nhập, đăng xuất", "Mua, bán, hoàn", "Tạo, sửa, xoá"],
         "answer": "Uỷ quyền, bù trừ, quyết toán",
         "explanation": "Uỷ quyền trong vài giây, quyết toán có thể sau nhiều ngày."},
        {"question": "Khoá idempotency trong thanh toán để làm gì?",
         "choices": ["Gửi lại cùng yêu cầu không tạo giao dịch kép", "Mã hoá số thẻ", "Tăng tốc mạng", "Tính phí trao đổi"],
         "answer": "Gửi lại cùng yêu cầu không tạo giao dịch kép",
         "explanation": "Cùng khoá trả về cùng giao dịch đã có."},
        {"question": "Dữ liệu thay thế trong thẩm định tín dụng có đánh đổi gì?",
         "choices": ["Mở rộng tiếp cận cho người thiếu lịch sử tín dụng nhưng có thể mã hoá thiên lệch và xâm phạm riêng tư", "Luôn tốt hơn dữ liệu truyền thống", "Không ảnh hưởng gì tới mô hình", "Chỉ dùng được cho doanh nghiệp"],
         "answer": "Mở rộng tiếp cận cho người thiếu lịch sử tín dụng nhưng có thể mã hoá thiên lệch và xâm phạm riêng tư",
         "explanation": "Class 7 và bài đọc Experian về dữ liệu thay thế."},
        {"question": "Vì sao nhiều neobank khó có lãi?",
         "choices": ["Chi phí thu hút khách cao, doanh thu mỗi khách thấp, nhiều khách chỉ dùng làm tài khoản phụ", "Vì họ có quá nhiều chi nhánh", "Vì lãi suất luôn âm", "Vì không ai dùng điện thoại"],
         "answer": "Chi phí thu hút khách cao, doanh thu mỗi khách thấp, nhiều khách chỉ dùng làm tài khoản phụ",
         "explanation": "Nguồn thu phí trao đổi và chênh lệch lãi chỉ có khi khách dùng thường xuyên."},
        {"question": "Bài tập cá nhân của 15.S08 yêu cầu điều gì ngoài tóm tắt?",
         "choices": ["Đánh giá riêng có lập luận về tác động tài chính và kinh doanh", "Dịch bài đọc sang tiếng khác", "Vẽ logo công ty", "Liệt kê mọi công ty fintech"],
         "answer": "Đánh giá riêng có lập luận về tác động tài chính và kinh doanh",
         "explanation": "Bản phân tích sản phẩm R3 theo cùng yêu cầu."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons.LESSONS)
    sys.exit(0 if ok else 1)
