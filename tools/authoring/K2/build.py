"""Ghi lời giải K2, chạy thử, ghi content/modules/K2.json. Dùng: python3 tools/authoring/K2/build.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from common import build  # noqa: E402
import lessons_a  # noqa: E402
import lessons_b  # noqa: E402

MODULE = {
    "id": "K2",
    "type": "core",
    "title": "Dòng lệnh, Git, GitHub",
    "order": 2,
    "months": "04/2027",
    "hours": 25,
    "prerequisites": ["K1"],
    "for_contests": [],
    "goal": "Làm việc được trong terminal Linux, gỡ lỗi có phương pháp, và dùng Git với GitHub để cộng tác trong một đội: commit nhỏ, nhánh riêng, pull request.",
    "final_project": "Một repo công khai trên GitHub chứa chương trình dòng lệnh đã làm ở K1. Repo có README (mục đích, cách cài, cách chạy, một ví dụ), file .gitignore, ít nhất 10 commit có message rõ, và ít nhất 1 pull request mở từ một nhánh riêng rồi merge vào main bằng lựa chọn Create a merge commit.",
    "project_rubric": [
        "README (2 điểm): nêu mục đích, cách cài, cách chạy và một ví dụ; người lạ làm theo chạy được chương trình.",
        "Lịch sử commit (2,5 điểm): từ 10 commit, mỗi commit một việc, message nói rõ thay đổi gì; không có message kiểu update hay fix.",
        "Pull request (2,5 điểm): ít nhất 1 pull request từ nhánh riêng, có mô tả, đã merge; main có merge commit tương ứng.",
        ".gitignore (1 điểm): bỏ qua __pycache__, file dữ liệu sinh ra khi chạy và file cấu hình riêng của máy; repo không chứa các file đó.",
        "Trạng thái repo (1 điểm): kho trên máy sạch, main trên máy trùng main trên GitHub, nhánh đã merge được xoá.",
        "Tự kiểm (1 điểm): chạy script kiem-tra-repo.sh của bài 9 và dán kết quả ĐẠT vào mô tả pull request cuối.",
    ],
    "pass_criteria": [
        "Hoàn thành cả 9 bài, mỗi bài làm ít nhất bài tập mức nhận biết và vận dụng.",
        "Bài kiểm tra cuối module đạt từ 8 trên 10 câu.",
        "Sản phẩm đạt từ 7 trên 10 điểm theo rubric, trong đó mục Pull request phải được ít nhất 2 điểm.",
    ],
    "quiz": [
        {"question": "Đang ở /home/an/du-an/src, lệnh cd ../data đưa bạn tới thư mục nào?",
         "choices": ["/home/an/du-an/data", "/home/an/data", "/home/an/du-an/src/data", "/data"],
         "answer": "/home/an/du-an/data",
         "explanation": "Hai dấu chấm là thư mục cha của src, tức /home/an/du-an; từ đó vào data."},
        {"question": "Lệnh chay > ket-qua.txt 2>&1 làm gì?",
         "choices": ["Ghi cả stdout và stderr của chay vào ket-qua.txt",
                     "Chỉ ghi stderr vào ket-qua.txt",
                     "Ghi stdout vào ket-qua.txt, stderr vẫn hiện trên màn hình",
                     "Chạy lệnh hai lần rồi ghi kết quả lần sau"],
         "answer": "Ghi cả stdout và stderr của chay vào ket-qua.txt",
         "explanation": "Dấu > chuyển stdout vào file; 2>&1 cho stderr đi chung đường với stdout, nên cả hai vào file."},
        {"question": "Trong a && b || c, nếu a thất bại thì lệnh nào chạy tiếp?",
         "choices": ["Chỉ c", "Chỉ b", "Cả b và c", "Không lệnh nào"],
         "answer": "Chỉ c",
         "explanation": "&& chỉ chạy b khi a thành công, nên b bị bỏ qua; vế trái của || đã thất bại nên c chạy."},
        {"question": "Một chương trình dòng lệnh kết thúc với mã thoát 0. Điều đó có nghĩa gì?",
         "choices": ["Chương trình chạy thành công", "Chương trình gặp lỗi", "Chương trình bị dừng bằng tín hiệu", "Chương trình không in gì ra"],
         "answer": "Chương trình chạy thành công",
         "explanation": "Quy ước của shell: mã 0 là thành công, mọi mã khác 0 là thất bại."},
        {"question": "Trong Vim ở Normal mode, lệnh ci( làm gì?",
         "choices": ["Xoá nội dung bên trong cặp ngoặc tròn rồi vào Insert mode",
                     "Sao chép nội dung bên trong cặp ngoặc tròn",
                     "Xoá cả cặp ngoặc tròn lẫn nội dung, vẫn ở Normal mode",
                     "Nhảy con trỏ tới dấu ngoặc tròn kế tiếp"],
         "answer": "Xoá nội dung bên trong cặp ngoặc tròn rồi vào Insert mode",
         "explanation": "c là change, i( là phần bên trong cặp ngoặc: xoá phần đó và chờ bạn gõ nội dung mới."},
        {"question": "Chương trình chạy chậm. Việc nào nên làm trước tiên?",
         "choices": ["Chạy profiler để biết hàm nào chiếm nhiều thời gian nhất",
                     "Viết lại toàn bộ bằng ngôn ngữ khác",
                     "Thay mọi vòng for bằng list comprehension",
                     "Mua máy nhanh hơn"],
         "answer": "Chạy profiler để biết hàm nào chiếm nhiều thời gian nhất",
         "explanation": "Chỉ nên tối ưu chỗ đã đo được là chậm; profiler cho biết chỗ đó ở đâu."},
        {"question": "Trong mô hình dữ liệu của Git, nội dung của một file được lưu thành object loại nào?",
         "choices": ["blob", "tree", "commit", "branch"],
         "answer": "blob",
         "explanation": "Blob chứa nội dung file. Tree lưu tên file và trỏ tới blob; commit trỏ tới tree gốc."},
        {"question": "Bạn sửa file a.txt, chạy git add a.txt, rồi sửa a.txt thêm lần nữa và chạy git commit. Commit chứa bản nào của a.txt?",
         "choices": ["Bản tại lúc chạy git add", "Bản mới nhất trong thư mục làm việc", "Cả hai bản", "Không bản nào, Git báo lỗi"],
         "answer": "Bản tại lúc chạy git add",
         "explanation": "Commit được tạo từ staging area, nơi giữ bản chụp của file lúc git add. Phần sửa sau đó vẫn là modified."},
        {"question": "Khi nào git merge thực hiện fast-forward?",
         "choices": ["Khi nhánh hiện tại không có commit mới kể từ lúc nhánh kia tách ra",
                     "Khi hai nhánh sửa hai file khác nhau",
                     "Khi hai nhánh sửa cùng một dòng",
                     "Khi nhánh kia chỉ có đúng một commit"],
         "answer": "Khi nhánh hiện tại không có commit mới kể từ lúc nhánh kia tách ra",
         "explanation": "Lúc đó nhánh hiện tại là tổ tiên của nhánh kia, Git chỉ cần dời con trỏ lên, không tạo merge commit."},
        {"question": "Vì sao không nên rebase những commit đã push lên nhánh cả đội đang dùng?",
         "choices": ["Rebase tạo commit mới với mã khác, làm lịch sử của người đã kéo bản cũ bị lệch",
                     "Rebase xoá nội dung của các file",
                     "GitHub không cho phép rebase",
                     "Rebase chỉ chạy được khi không có mạng"],
         "answer": "Rebase tạo commit mới với mã khác, làm lịch sử của người đã kéo bản cũ bị lệch",
         "explanation": "Mã commit phụ thuộc commit cha; phát lại commit lên gốc mới cho ra commit khác, trong khi người khác vẫn giữ commit cũ."},
    ],
}

if __name__ == "__main__":
    ok = build(MODULE, lessons_a.LESSONS + lessons_b.LESSONS)
    sys.exit(0 if ok else 1)
