"""Bộ khung soạn module K1 lần đầu.

Các file part*.py khai báo bài học; build.py ghi lời giải ra content/solutions/,
chạy thử từng lời giải rồi ghi content/modules/K1.json. Sau lần tạo đầu, file JSON
và các file lời giải là nguồn chính; sửa nội dung thì sửa ở đó.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OCW = "https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/pages/"
PYT = "https://docs.python.org/3/tutorial/"
TP = "https://allendowney.github.io/ThinkPython/"
OCW6 = "https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/pages/lecture-slides-code/"
KAGGLE_PY = "https://www.kaggle.com/learn/python"
KAGGLE_CAVEAT = ("Trang mở được ngày 21/12/2026 nhưng nội dung dựng bằng JavaScript nên chưa đọc được danh sách bài; "
                 "tên bài lấy từ các trang giới thiệu khoá. Làm bài tập cần tài khoản Kaggle miễn phí.")

NOTE_VIDEO_OK = "Mở ngày 21/12/2026: trang có video, lecture notes và lecture code. Mục Readings là sách giáo trình trả phí, không dùng trong bài này."
NOTE_NO_VIDEO = "Mở ngày 21/12/2026: bản trang đọc được chỉ liệt kê lecture notes và lecture code, không thấy link video; học theo notes và code. Mục Readings là sách giáo trình trả phí, không dùng trong bài này."


def fr(title, url, part, why, verified=True):
    return {"title": title, "url": url, "part": part, "why": why, "verified": verified}


def ex(level, kind, prompt, hint, solution, rubric, code, stdin=None, expected=None):
    return {"level": level, "type": kind, "prompt": prompt, "hint": hint, "solution": solution,
            "rubric": rubric, "code": code, "stdin": stdin, "expected": expected}


def lesson(n, slug, lec_title, title, hours, objective, key_points, part, further, src_ex,
           exercises, self_check, prereq=None, video=True, url=None, provider="MIT OpenCourseWare",
           source_title=None, note=None):
    lid = f"K1-B{n:02d}"
    page = url or (OCW + slug + "/")
    return {
        "id": lid, "order": n, "title": title, "hours": hours, "objective": objective,
        "key_points": key_points,
        "primary_source": {
            "title": source_title or f"6.100L Lecture {n}: {lec_title}", "provider": provider, "url": page,
            "part": part, "language": "English", "requires_account": False, "verified": True,
            "note": note or (NOTE_VIDEO_OK if video else NOTE_NO_VIDEO),
        },
        "further_reading": further,
        "source_exercises": [{"title": t, "url": page, "part": p} for t, p in src_ex],
        "exercises": exercises,
        "self_check": self_check,
        "prerequisite_lessons": prereq if prereq is not None else ([f"K1-B{n-1:02d}"] if n > 1 else []),
    }
