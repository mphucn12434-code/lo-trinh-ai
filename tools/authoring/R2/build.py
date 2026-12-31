"""Ghi lời giải R2, chạy thử, ghi content/modules/R2.json. Dùng: python3 tools/authoring/R2/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons  # noqa: E402

MODULE = {
    "id": "R2",
    "type": "branch",
    "title": "Ý tưởng, mô hình kinh doanh, hồ sơ đề xuất",
    "order": 10,
    "months": "sau K2",
    "hours": 25,
    "prerequisites": ["K2"],
    "for_contests": [],
    "goal": "Biến một ý tưởng kỹ thuật thành hồ sơ đề xuất có kỷ luật theo khung của MIT 15.390: phân khúc và chọn thị trường đầu cầu bằng dữ liệu phỏng vấn, đề xuất giá trị định lượng, mô hình kinh doanh và kinh tế đơn vị, cạnh tranh, tài chính ba kịch bản, và executive summary thuyết phục ban giám khảo.",
    "final_project": "Hồ sơ đề xuất 8 đến 10 trang cho một ý tưởng dự thi (dựa trên sản phẩm K4 đến K7): executive summary một trang, beachhead có dữ liệu phỏng vấn, đề xuất giá trị định lượng có nguồn, mô hình kinh doanh với bảng kinh tế đơn vị, phân tích cạnh tranh có bằng chứng, mô hình tài chính 36 tháng ba kịch bản, đội ngũ, rủi ro, phụ lục; qua công cụ kiểm hồ sơ và một buổi phản biện chéo.",
    "project_rubric": [
        "Khách hàng và beachhead (2 điểm): ma trận phân khúc từ 6 phân khúc, từ 5 phỏng vấn sơ cấp có trích dẫn, beachhead thoả ba điều kiện.",
        "Đề xuất giá trị và mô hình kinh doanh (2 điểm): định lượng có nguồn; ai trả, trả cho gì, định giá theo giá trị; LTV/CAC tính đúng.",
        "Cạnh tranh và thu hút khách (2 điểm): bảng 4 đối thủ × 6 tiêu chí của khách có bằng chứng; kế hoạch 90 ngày đo được.",
        "Tài chính (2 điểm): mô hình 36 tháng ba kịch bản, giả định tách riêng có nguồn, vốn cần và hoà vốn.",
        "Trình bày và trung thực (2 điểm): executive summary dưới 350 từ với 5 con số; qua công cụ kiểm (đủ mục, số có nguồn, không từ cấm); có nhật ký sửa sau phản biện.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 7 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; xem đủ 12 video tutorial của 15.390.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Khách hàng và beachhead phải từ 1,5 điểm.",
    ],
    "quiz": [
        {"question": "Theo Bill Aulet, khởi nghiệp kiểu IDE khác SME ở điểm nào?",
         "choices": ["Nhắm thị trường rộng, cần vốn, lỗ trước rồi tăng theo cấp số", "Chỉ phục vụ địa phương và có lãi ngay", "Không cần khách hàng", "Luôn là công ty phần mềm"],
         "answer": "Nhắm thị trường rộng, cần vốn, lỗ trước rồi tăng theo cấp số",
         "explanation": "SME tăng tuyến tính theo nhân lực và ít cần vốn ngoài."},
        {"question": "Đổi mới (innovation) theo Lecture 2 là gì?",
         "choices": ["Phát minh được thương mại hoá, tức có người trả tiền", "Bằng sáng chế mới", "Công nghệ phức tạp nhất", "Ý tưởng chưa ai nghĩ tới"],
         "answer": "Phát minh được thương mại hoá, tức có người trả tiền",
         "explanation": "Đổi mới có thể không cần phát minh mới, chỉ cần cách thương mại hoá mới."},
        {"question": "Bước bắt buộc sau khi xuất phát từ đam mê, ý tưởng hay công nghệ là gì?",
         "choices": ["Xác định khách hàng cụ thể", "Đăng ký công ty", "Gọi vốn", "Viết mã sản phẩm hoàn chỉnh"],
         "answer": "Xác định khách hàng cụ thể",
         "explanation": "Lecture 4 và 11: mọi điểm xuất phát đều phải đi qua khách hàng."},
        {"question": "Ma trận phân khúc nên bắt đầu từ đâu?",
         "choices": ["Liệt kê rộng nhiều người dùng cuối rồi thu hẹp bằng dữ liệu", "Chọn ngay thị trường lớn nhất", "Hỏi bạn bè thích sản phẩm không", "Sao chép đối thủ"],
         "answer": "Liệt kê rộng nhiều người dùng cuối rồi thu hẹp bằng dữ liệu",
         "explanation": "Thu hẹp bằng phỏng vấn sơ cấp và các cột của ma trận."},
        {"question": "Ba điều kiện của một beachhead tốt là gì?",
         "choices": ["Khách mua sản phẩm giống nhau, chu kỳ bán giống nhau, truyền miệng cho nhau", "Lớn nhất, giàu nhất, xa nhất", "Có nhiều đối thủ, nhiều kênh, nhiều tính năng", "Không cần phỏng vấn, không cần tham chiếu, không cần bán"],
         "answer": "Khách mua sản phẩm giống nhau, chu kỳ bán giống nhau, truyền miệng cho nhau",
         "explanation": "Lecture 7: thị trường đầu cầu đủ nhỏ để thắng và lan sang phân khúc kế."},
        {"question": "Ca SensAble dạy điều gì về công nghệ tốt?",
         "choices": ["Vẫn phải phân khúc và loại dần bằng dữ liệu để tìm đúng khách", "Công nghệ tốt tự bán được", "Nên theo đuổi mọi phân khúc cùng lúc", "Chỉ cần một bằng sáng chế"],
         "answer": "Vẫn phải phân khúc và loại dần bằng dữ liệu để tìm đúng khách",
         "explanation": "Nhiều phân khúc hấp dẫn bị loại vì chu kỳ bán dài hoặc thiếu tính năng."},
        {"question": "Điều kiện cần và đủ của một doanh nghiệp theo Lecture 12 là gì?",
         "choices": ["Có khách hàng trả tiền", "Có nhiều người dùng miễn phí", "Có văn phòng", "Có nhà đầu tư"],
         "answer": "Có khách hàng trả tiền",
         "explanation": "Người dùng miễn phí không tạo doanh nghiệp nếu không có ai trả."},
        {"question": "LTV của mô hình thuê bao tính thế nào?",
         "choices": ["Biên gộp mỗi tháng chia tỉ lệ rời bỏ tháng", "Giá nhân 12", "CAC nhân 3", "Doanh thu năm 1 chia số khách"],
         "answer": "Biên gộp mỗi tháng chia tỉ lệ rời bỏ tháng",
         "explanation": "LTV/CAC dưới 3 là dấu hiệu mô hình chưa bền."},
        {"question": "Lợi thế cạnh tranh bền vững là gì?",
         "choices": ["Tài sản tích luỹ khó sao chép: dữ liệu, quan hệ khách, chi phí chuyển đổi", "Một tính năng mới", "Giá rẻ nhất tháng này", "Giao diện đẹp"],
         "answer": "Tài sản tích luỹ khó sao chép: dữ liệu, quan hệ khách, chi phí chuyển đổi",
         "explanation": "Tính năng sao chép được trong vài tuần."},
        {"question": "Executive summary nên như thế nào?",
         "choices": ["Dưới một trang, viết sau cùng, có các con số quan trọng nhất", "Dài 5 trang, viết đầu tiên", "Chỉ có lời hứa và tầm nhìn", "Không cần nếu đã có slide"],
         "answer": "Dưới một trang, viết sau cùng, có các con số quan trọng nhất",
         "explanation": "Assignment 2 và 10 của khoá viết rồi viết lại executive summary."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons.LESSONS)
    sys.exit(0 if ok else 1)
