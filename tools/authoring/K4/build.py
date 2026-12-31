"""Ghi lời giải K4, chạy thử, ghi content/modules/K4.json. Dùng: python3 tools/authoring/K4/build.py"""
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
    "id": "K4",
    "type": "core",
    "title": "Dựng ứng dụng và triển khai",
    "order": 4,
    "months": "07–08/2027",
    "hours": 70,
    "prerequisites": ["K3"],
    "for_contests": [],
    "goal": "Viết được đặc tả rồi dựng một API bằng FastAPI có kiểm dữ liệu, xác thực bằng JWT, lưu SQLite qua SQLModel, có test tự động; dựng giao diện bằng Streamlit và đưa lên Streamlit Community Cloud thành link công khai.",
    "final_project": "Một web app Streamlit có link công khai trên Streamlit Community Cloud, mã nguồn trong repo GitHub đã lập ở K2. App có ít nhất hai trang, đọc dữ liệu từ tệp trong repo hoặc từ notebook K3, có ít nhất một widget lọc và một biểu đồ, có session_state. Nếu nhóm cần máy khác gọi dữ liệu thì kèm một API FastAPI có tài liệu /docs, xác thực token và test pytest; nếu không cần thì ghi rõ lý do trong README.",
    "project_rubric": [
        "Link công khai (2 điểm): mở được trên máy khác và điện thoại; README ghi link và cách chạy local.",
        "Giao diện (2 điểm): từ hai trang bằng st.navigation; widget lọc hoạt động; biểu đồ có tiêu đề và nhãn; không lỗi đỏ trên màn hình.",
        "Dữ liệu và trạng thái (1,5 điểm): dữ liệu đọc bằng đường dẫn tương đối từ gốc repo, có cache_data; session_state giữ được thao tác người dùng.",
        "Đặc tả và kiểm thử (2 điểm): README hoặc docstring ghi đặc tả các hàm chính; có test tự động bằng AppTest hoặc pytest với TestClient, chạy được bằng lệnh pytest.",
        "Bảo mật cấu hình (1,5 điểm): không có khoá hay mật khẩu trong repo; secrets đặt trong giao diện Community Cloud; .gitignore loại trừ secrets.toml.",
        "Lịch sử làm việc (1 điểm): từ 8 commit có thông điệp rõ; requirements.txt khớp thư viện dùng.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 20 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Link công khai phải đủ 2 điểm.",
    ],
    "quiz": [
        {"question": "Đặc tả A yêu cầu danh sách đã sắp xếp; đặc tả B không yêu cầu gì về danh sách và hứa cùng kết quả. Phát biểu nào đúng?",
         "choices": ["B mạnh hơn A vì tiền điều kiện yếu hơn", "A mạnh hơn B vì đòi hỏi nhiều hơn", "Hai đặc tả tương đương", "Không so sánh được nếu không có mã"],
         "answer": "B mạnh hơn A vì tiền điều kiện yếu hơn",
         "explanation": "Đặc tả mạnh hơn đòi hỏi ít hơn ở người gọi (tiền điều kiện yếu hơn) và hứa không ít hơn ở kết quả."},
        {"question": "Phương thức HTTP nào vừa không safe vừa không idempotent?",
         "choices": ["POST", "GET", "PUT", "DELETE"],
         "answer": "POST",
         "explanation": "POST tạo mới nên gửi lặp cho ra nhiều bản ghi; PUT và DELETE lặp lại không đổi thêm trạng thái; GET là safe."},
        {"question": "Gọi GET /muc/abc khi endpoint khai báo ma: int. Client nhận gì?",
         "choices": ["422 kèm detail mô tả lỗi kiểu", "404 Not Found", "500 Internal Server Error", "200 với ma là chuỗi \"abc\""],
         "answer": "422 kèm detail mô tả lỗi kiểu",
         "explanation": "FastAPI kiểm kiểu theo chú thích; chuyển đổi thất bại cho 422 với danh sách lỗi có loc, msg, type."},
        {"question": "Trong một hàm xử lý có hai tham số kiểu mô hình Pydantic, body JSON phải có dạng gì?",
         "choices": ["Một đối tượng với hai khoá là tên hai tham số", "Hai đối tượng nối tiếp nhau", "Một mảng hai phần tử", "Các trường của cả hai mô hình trộn ở tầng ngoài cùng"],
         "answer": "Một đối tượng với hai khoá là tên hai tham số",
         "explanation": "Khi có nhiều tham số body, FastAPI dùng tên tham số làm khoá để biết phần nào thuộc mô hình nào."},
        {"question": "Vì sao khai báo kiểu trả về (hoặc response_model) là NguoiDungOut không có trường mật khẩu lại quan trọng?",
         "choices": ["FastAPI lọc dữ liệu theo mô hình đó nên mật khẩu không được gửi đi", "Nó làm response nhanh hơn", "Nó mã hoá mật khẩu trước khi gửi", "Nó chỉ ảnh hưởng tới trang /docs"],
         "answer": "FastAPI lọc dữ liệu theo mô hình đó nên mật khẩu không được gửi đi",
         "explanation": "Mô hình trả về vừa ghi tài liệu vừa lọc và kiểm dữ liệu đầu ra; trường không có trong mô hình bị bỏ."},
        {"question": "Mã sau yield trong một dependency chạy khi nào?",
         "choices": ["Sau khi response đã được tạo, dùng để dọn dẹp như đóng session", "Trước khi path operation chạy", "Chỉ khi có lỗi", "Không bao giờ chạy nếu hàm xử lý là async"],
         "answer": "Sau khi response đã được tạo, dùng để dọn dẹp như đóng session",
         "explanation": "Phần trước yield chuẩn bị tài nguyên và truyền vào hàm; phần sau yield chạy khi request đã xử lý xong."},
        {"question": "JWT được ký bằng khoá bí mật. Điều nào đúng?",
         "choices": ["Ai có token cũng đọc được payload, chữ ký chỉ chống sửa", "Payload được mã hoá nên chỉ máy chủ đọc được", "Token không bao giờ hết hạn trừ khi bị thu hồi", "Khoá bí mật có thể ghi vào mã nguồn nếu repo riêng tư"],
         "answer": "Ai có token cũng đọc được payload, chữ ký chỉ chống sửa",
         "explanation": "JWT theo mẫu của trang nguồn chỉ ký (HS256), payload là base64; vì thế không để dữ liệu mật trong payload và khoá bí mật phải lấy từ biến môi trường."},
        {"question": "Trang web ở http://localhost:5500 gọi API ở http://localhost:8000 bị lỗi CORS. Nguyên nhân là gì?",
         "choices": ["Khác cổng nên khác origin, API chưa cho phép origin đó", "HTTP không hỗ trợ gọi giữa hai cổng", "Thiếu HTTPS", "TestClient không được dùng trong trình duyệt"],
         "answer": "Khác cổng nên khác origin, API chưa cho phép origin đó",
         "explanation": "Origin là bộ ba giao thức, tên miền và cổng; CORSMiddleware với allow_origins liệt kê origin đó mới cho trình duyệt đọc response."},
        {"question": "Vì sao trang nguồn tách Hero (table=True), HeroCreate, HeroPublic và HeroUpdate?",
         "choices": ["Mỗi mô hình có mục đích khác: tạo không có id, xem bỏ trường mật, cập nhật mọi trường tuỳ chọn", "SQLModel bắt buộc bốn lớp cho mỗi bảng", "Để tăng tốc truy vấn", "Vì SQLite không hỗ trợ khoá chính tự tăng"],
         "answer": "Mỗi mô hình có mục đích khác: tạo không có id, xem bỏ trường mật, cập nhật mọi trường tuỳ chọn",
         "explanation": "Một lớp không thể vừa bắt buộc trường khi tạo vừa tuỳ chọn khi cập nhật, vừa giấu trường mật khi trả về."},
        {"question": "Trong Streamlit, biến dem = 0 ở đầu script được tăng khi bấm nút nhưng không bao giờ quá 1. Vì sao?",
         "choices": ["Mỗi tương tác chạy lại toàn bộ script nên biến bị gán lại; cần st.session_state", "Nút chỉ bấm được một lần", "Streamlit không cho phép biến toàn cục", "Thiếu st.cache_data cho biến dem"],
         "answer": "Mỗi tương tác chạy lại toàn bộ script nên biến bị gán lại; cần st.session_state",
         "explanation": "Luồng chạy của Streamlit là chạy lại từ đầu sau mỗi tương tác; session_state là nơi giữ giá trị giữa các lần chạy."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS + lessons_c.LESSONS + lessons_d.LESSONS)
    sys.exit(0 if ok else 1)
