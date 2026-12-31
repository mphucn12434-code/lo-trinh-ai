"""Ghi lời giải R6, chạy thử, ghi content/modules/R6.json. Dùng: python3 tools/authoring/R6/build.py

Lời giải .sh của bài 2 đến bài 5 cần Docker đang chạy, tải được python:3.12-slim và redis:7-alpine.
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
    "id": "R6",
    "type": "branch",
    "title": "Đóng gói bằng container",
    "order": 14,
    "months": "sau K4",
    "hours": 12,
    "prerequisites": ["K4"],
    "for_contests": [],
    "goal": "Đóng gói một ứng dụng để người khác chạy lại được bằng một lệnh: hiểu image, container, layer và cache; giữ dữ liệu bằng volume; nối nhiều dịch vụ bằng Compose; dựng image nhỏ, không chạy bằng root, không lộ khoá.",
    "final_project": "App K4 chạy trong container: Dockerfile hai tầng, compose.yaml, .dockerignore, .env.example, healthcheck, script kiểm tự động và README có đúng một lệnh chạy; kèm bản image xuất ra tệp để chạy khi không có mạng.",
    "project_rubric": [
        "Chạy lại được (3 điểm): người khác clone repo và chạy bằng một lệnh trên máy sạch, README ghi địa chỉ mở và kết quả mong đợi.",
        "Dockerfile (2 điểm): image nền có tag, phiên bản thư viện cố định, tận dụng cache, hai tầng hoặc giải thích vì sao không cần.",
        "An toàn (2 điểm): không chạy bằng root, không có khoá trong image và trong lịch sử git, chỉ mở cổng cần thiết.",
        "Dữ liệu và sẵn sàng (2 điểm): dữ liệu còn sau khi thay container; healthcheck phản ánh đúng trạng thái.",
        "Kiểm tự động (1 điểm): script dựng, chạy, gọi API, dọn dẹp và báo kết quả.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 5 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó Chạy lại được phải từ 2 điểm.",
    ],
    "quiz": [
        q("Chạy ba container từ một image thì có gì được dùng chung?", "Các layer chỉ đọc của image",
          ["Lớp ghi của container đầu tiên", "Toàn bộ bộ nhớ RAM", "Không có gì, image bị chép ba lần"],
          "Mỗi container có thêm một lớp ghi riêng nằm trên các layer chung.", 1),
        q("Container nhẹ hơn máy ảo chủ yếu vì sao?", "Dùng chung kernel với máy chủ thay vì khởi động hệ điều hành riêng",
          ["Không có hệ thống tệp", "Không cần CPU", "Luôn nén dữ liệu"],
          "Đổi lại, mức cách ly yếu hơn máy ảo.", 0),
        q("Vì sao nên COPY requirements.txt và cài thư viện trước khi COPY mã nguồn?", "Sửa mã thì layer cài thư viện vẫn dùng lại từ cache",
          ["Python bắt buộc thứ tự đó", "Để image không cần tag", "Để mã nguồn được mã hoá"],
          "Layer đổi thì mọi layer sau phải dựng lại; mã đổi thường xuyên nên để sau.", 2),
        q("Lệnh docker run -p 9000:80 anh cho phép mở app ở đâu trên máy bạn?", "http://localhost:9000",
          ["http://localhost:80", "http://anh:9000", "Không mở được từ máy"],
          "Vế trái là cổng của máy, vế phải là cổng trong container.", 3),
        q("Thao tác nào làm mất tệp nằm trong lớp ghi của container?", "docker rm",
          ["docker stop", "docker logs", "docker start"],
          "stop và start giữ nguyên lớp ghi; rm xoá nó.", 0),
        q("Cơ sở dữ liệu của app nên để ở đâu?", "Named volume",
          ["Lớp ghi của container", "Trong Dockerfile bằng ENV", "Trong tên image"],
          "Volume sống lâu hơn container và do Docker quản lý.", 2),
        q("Trong mạng của Compose, dịch vụ web nối tới dịch vụ db bằng gì?", "Tên dịch vụ db và cổng bên trong container",
          ["localhost và cổng của máy", "Địa chỉ IP cố định ghi trong mã", "Tên image của db"],
          "Compose tạo mạng riêng có phân giải tên theo tên dịch vụ.", 1),
        q("Muốn web chỉ khởi động khi db đã nhận kết nối, cần gì?", "healthcheck cho db và depends_on với condition: service_healthy",
          ["Chỉ cần depends_on: [db]", "Đặt web lên trên db trong tệp", "Công bố cổng của db ra máy"],
          "depends_on dạng ngắn chỉ chờ container được khởi động.", 3),
        q("Cách nào đưa khoá API vào container mà không để nó nằm trong image?", "Truyền lúc chạy, ví dụ qua tệp .env không commit",
          ["ENV trong Dockerfile", "COPY .env vào image", "Ghi trong nhãn LABEL"],
          "Mọi thứ ghi lúc dựng đều đọc lại được từ image và lịch sử của nó.", 0),
        q("CMD viết dạng mảng có lợi gì so với dạng chuỗi?", "Ứng dụng nhận trực tiếp tín hiệu tắt nên dừng gọn",
          ["Image nhỏ đi một nửa", "Tự động chạy nhiều worker", "Không cần cài Python"],
          "Dạng chuỗi chạy qua shell, shell không chuyển tín hiệu cho ứng dụng theo mặc định.", 2),
    ],
}

if __name__ == "__main__":
    sys.exit(0 if build(MODULE, lessons.LESSONS) else 1)
