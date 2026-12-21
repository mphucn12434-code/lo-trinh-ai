"""Kiểm đáp án bằng cách chạy Vim thật ở chế độ không giao diện."""
import shutil
import subprocess
import tempfile
from pathlib import Path

GOC = "total = price * (1 + tax) # tam\n"
CASES = {
    "dw": "= price * (1 + tax) # tam\n",
    "2dw": "price * (1 + tax) # tam\n",
    "f(di(": "total = price * () # tam\n",
    "fpD": "total = \n",
    "yyp": GOC + GOC,
}


def go_phim(keys, text):
    """Mở file chứa text, gõ keys ở Normal mode từ đầu file, lưu, trả về nội dung mới."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "a.txt"
        path.write_text(text, encoding="utf-8")
        subprocess.run(["vim", "-u", "NONE", "-N", "-es", "-c", "normal! gg0" + keys, "-c", "wq", str(path)],
                       check=True, timeout=20)
        return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    assert shutil.which("vim"), "Chưa có Vim: trong WSL chạy sudo apt install vim"
    for keys, want in CASES.items():
        got = go_phim(keys, GOC)
        assert got == want, (keys, got)
        print(f"{keys:6} -> {got.rstrip()!r}")
    print("OK")
