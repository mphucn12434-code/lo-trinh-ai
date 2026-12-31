"""Ghi lời giải R1, chạy thử, ghi content/modules/R1.json. Dùng: python3 tools/authoring/R1/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons  # noqa: E402

MODULE = {
    "id": "R1",
    "type": "branch",
    "title": "Dữ liệu Trái đất và khí hậu",
    "order": 9,
    "months": "sau K3",
    "hours": 15,
    "prerequisites": ["K3"],
    "for_contests": [],
    "goal": "Biết tìm, tải và đọc dữ liệu quan sát Trái đất của NASA bằng earthaccess và xarray, hiểu nền khoa học khí hậu theo MIT Climate Primer để đặt câu hỏi dữ liệu đúng, và làm được một phân tích ngắn có nguồn, hình và giới hạn cho NASA Space Apps.",
    "final_project": "Một phân tích ngắn từ một bộ dữ liệu Earthdata cho một câu hỏi hẹp: pipeline tái chạy được (tải tách khỏi xử lý, chạy offline được với tệp mô phỏng), một hình đúng nguyên tắc, báo cáo Markdown một trang với siêu dữ liệu (short name, phiên bản, DOI, mức xử lý), kết luận có số và giới hạn.",
    "project_rubric": [
        "Câu hỏi và dữ liệu (2 điểm): câu hỏi có biến, vùng, thời gian; bộ dữ liệu phù hợp về độ phân giải và mức xử lý; siêu dữ liệu đủ.",
        "Pipeline (3 điểm): earthaccess tải được (hoặc hướng dẫn rõ khi không có tài khoản), xarray cắt và tính đúng với ô thiếu, chạy lại từ cấu hình JSON.",
        "Hình (2 điểm): tiêu đề là thông điệp, nguồn ghi dưới hình, qua hàm kiểm hình của K8.",
        "Báo cáo (2 điểm): kết luận có số khớp mã, giới hạn nêu rõ, kịch bản (nếu dùng) ghi giả định.",
        "Trình bày cho cuộc thi (1 điểm): đoạn 'dùng dữ liệu NASA như thế nào' có short name và DOI.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 5 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng; đọc hết 4 phần của MIT Climate Primer.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric.",
    ],
    "quiz": [
        {"question": "Vệ tinh địa tĩnh phù hợp với việc nào?",
         "choices": ["Theo dõi liên tục một vùng với độ phân giải thời gian cao", "Phủ toàn cầu với độ phân giải không gian vài chục mét", "Đo địa hình đáy biển", "Chụp ảnh ban đêm xuyên mây"],
         "answer": "Theo dõi liên tục một vùng với độ phân giải thời gian cao",
         "explanation": "Địa tĩnh đứng yên so với mặt đất nên quan sát một vùng liên tục; quỹ đạo cực phủ toàn cầu."},
        {"question": "Sản phẩm mức L3 khác L2 ở điểm nào?",
         "choices": ["L3 đã đưa lên lưới đều theo không gian và thời gian", "L3 là dữ liệu thô của cảm biến", "L3 là kết quả mô hình kết hợp nhiều nguồn", "L3 chỉ có ở radar"],
         "answer": "L3 đã đưa lên lưới đều theo không gian và thời gian",
         "explanation": "L2 là đại lượng địa vật lý ở độ phân giải gốc; L4 là sản phẩm mô hình."},
        {"question": "Radar nhìn được qua mây vì sao?",
         "choices": ["Bước sóng dài hơn hạt mây nên không bị tán xạ", "Radar dùng ánh sáng nhìn thấy mạnh hơn", "Mây trong suốt với mọi bước sóng", "Radar chỉ chụp khi trời quang"],
         "answer": "Bước sóng dài hơn hạt mây nên không bị tán xạ",
         "explanation": "Radar là cảm biến chủ động, tự phát sóng vi ba và đo phản hồi."},
        {"question": "Trong earthaccess, hàm nào tìm dữ liệu theo short_name, vùng và thời gian?",
         "choices": ["search_data", "login", "download", "open"],
         "answer": "search_data",
         "explanation": "login xác thực, download tải về, open đọc trực tiếp."},
        {"question": "Thuộc tính _FillValue trong tệp NetCDF nghĩa là gì?",
         "choices": ["Giá trị đánh dấu ô thiếu dữ liệu", "Hệ số nhân để giải nén", "Đơn vị đo", "Số chiều của mảng"],
         "answer": "Giá trị đánh dấu ô thiếu dữ liệu",
         "explanation": "xarray mặc định đổi _FillValue thành NaN và áp dụng scale_factor."},
        {"question": "Dòng bằng chứng nào cho thấy CO2 tăng thêm là từ nhiên liệu hoá thạch?",
         "choices": ["Tỉ lệ đồng vị cacbon trong khí quyển thay đổi đúng dấu vết hoá thạch", "Nhiệt độ tăng vào mùa hè", "Số lượng vệ tinh tăng", "Mực nước biển không đổi"],
         "answer": "Tỉ lệ đồng vị cacbon trong khí quyển thay đổi đúng dấu vết hoá thạch",
         "explanation": "Cùng với cân bằng phát thải: lượng thải ra lớn hơn lượng tăng trong khí quyển."},
        {"question": "Theo MIT Climate Primer, vì sao phải chú ý đuôi phân bố khi đánh giá rủi ro?",
         "choices": ["Sự kiện hiếm nhưng hậu quả lớn chi phối thiệt hại kỳ vọng", "Vì giá trị trung bình không tính được", "Vì mô hình không có phân bố", "Vì đuôi phân bố luôn bằng 0"],
         "answer": "Sự kiện hiếm nhưng hậu quả lớn chi phối thiệt hại kỳ vọng",
         "explanation": "Thiệt hại tăng phi tuyến theo mức vượt ngưỡng."},
        {"question": "Kịch bản khí hậu RCP và SSP là gì?",
         "choices": ["Các giả định 'nếu thì' về phát thải và xã hội để chạy mô hình, không phải dự báo", "Dự báo thời tiết 10 ngày", "Số liệu đo của vệ tinh", "Tên hai vệ tinh của NASA"],
         "answer": "Các giả định 'nếu thì' về phát thải và xã hội để chạy mô hình, không phải dự báo",
         "explanation": "SSP thêm câu chuyện kinh tế xã hội vào các mức nồng độ của RCP."},
        {"question": "Tính dị thường (anomaly) để làm gì?",
         "choices": ["Loại chu kỳ mùa để thấy xu hướng và biến động", "Tăng độ phân giải không gian", "Thay giá trị thiếu bằng 0", "Đổi đơn vị sang Kelvin"],
         "answer": "Loại chu kỳ mùa để thấy xu hướng và biến động",
         "explanation": "Trừ trung bình nhiều năm của từng tháng."},
        {"question": "Báo cáo phân tích dữ liệu Trái đất cần ghi gì về dữ liệu?",
         "choices": ["Short name, phiên bản, DOI, mức xử lý, thời gian tải, tỉ lệ thiếu", "Chỉ tên vệ tinh", "Chỉ link tải", "Không cần, hình là đủ"],
         "answer": "Short name, phiên bản, DOI, mức xử lý, thời gian tải, tỉ lệ thiếu",
         "explanation": "Để người khác tái tạo và để ban giám khảo thấy dữ liệu NASA được dùng cụ thể."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons.LESSONS)
    sys.exit(0 if ok else 1)
