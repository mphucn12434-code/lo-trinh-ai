"""Đối chiếu ba cảnh báo dự đoán với pyflakes, rồi kiểm bản đã sửa."""
import subprocess
import sys
import tempfile
from pathlib import Path

LOI = """import os
import math

def chu_vi(r):
    return 2 * math.pi * R

ket_qua = chu_vi(2)
print(ketqua)
"""
SUA = LOI.replace("import os\n", "").replace("* R", "* r").replace("print(ketqua)", "print(ket_qua)")


def pyflakes(path):
    p = subprocess.run([sys.executable, "-m", "pyflakes", str(path)], capture_output=True, text=True)
    assert "No module named pyflakes" not in p.stderr, "Chưa cài pyflakes: pip install pyflakes"
    return p.stdout.strip().splitlines()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        a = Path(tmp) / "loi.py"
        a.write_text(LOI, encoding="utf-8")
        lines = pyflakes(a)
        for line in lines:
            print(line.split("loi.py:")[-1])
        assert len(lines) == 3
        assert any(":1:" in x and "imported but unused" in x for x in lines)
        assert any(":5:" in x and "undefined name 'R'" in x for x in lines)
        assert any(":8:" in x and "undefined name 'ketqua'" in x for x in lines)

        b = Path(tmp) / "sua.py"
        b.write_text(SUA, encoding="utf-8")
        assert pyflakes(b) == []
        out = subprocess.run([sys.executable, str(b)], capture_output=True, text=True, check=True).stdout.strip()
        assert out == "12.566370614359172", out
    print("OK")
