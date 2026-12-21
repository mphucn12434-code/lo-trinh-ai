"""Gõ chuỗi phím Vim lên file lỗi, rồi chạy file đã sửa."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LOI = "def area(w, h)\n    retun w * w\nprint(area(3 4))\n"
DUNG = "def area(w, h):\n    return w * h\nprint(area(3, 4))\n"
ESC = "\x1b"
PHIM = "A:" + ESC + "jFnir" + ESC + "$rhjF3a," + ESC   # sau j con trỏ ở cuối dòng nên tìm ngược bằng F

if __name__ == "__main__":
    assert shutil.which("vim"), "Chưa có Vim: trong WSL chạy sudo apt install vim"
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "tinh.py"
        path.write_text(LOI, encoding="utf-8")
        subprocess.run(["vim", "-u", "NONE", "-N", "-es", "-c", "normal! gg0" + PHIM, "-c", "wq", str(path)],
                       check=True, timeout=20)
        assert path.read_text(encoding="utf-8") == DUNG, path.read_text(encoding="utf-8")
        out = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, check=True).stdout
        print(out.strip())
        assert out.strip() == "12"
    print("OK")
