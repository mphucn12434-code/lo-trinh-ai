import re
import tempfile
from pathlib import Path

MAU_KHOA = re.compile(r"(sk-[A-Za-z0-9]{10,}|AIza[0-9A-Za-z_-]{20,}|ghp_[0-9A-Za-z]{20,})")
MAU_DUONG_DAN = re.compile(r"""(open|read_csv|read_excel|Path)\(\s*['"](/|[A-Za-z]:\\)""")


def kiem_tra_repo(thu_muc):
    thu_muc = Path(thu_muc)
    loi = []
    if not (thu_muc / "streamlit_app.py").exists():
        loi.append("thiếu streamlit_app.py ở gốc")
    req = thu_muc / "requirements.txt"
    if not req.exists() or not any(d.strip().lower().startswith("streamlit") for d in req.read_text(encoding="utf-8").splitlines()):
        loi.append("requirements.txt thiếu hoặc không có streamlit")
    secrets = thu_muc / ".streamlit" / "secrets.toml"
    gi = thu_muc / ".gitignore"
    bi_bo_qua = gi.exists() and any(d.strip() in (".streamlit/secrets.toml", "secrets.toml", ".streamlit/") for d in gi.read_text(encoding="utf-8").splitlines())
    if secrets.exists() and not bi_bo_qua:
        loi.append(".streamlit/secrets.toml có trong repo mà không bị .gitignore loại trừ")
    for py in thu_muc.rglob("*.py"):
        ma = py.read_text(encoding="utf-8")
        if MAU_KHOA.search(ma):
            loi.append(f"{py.name}: có chuỗi giống khoá API")
        if MAU_DUONG_DAN.search(ma):
            loi.append(f"{py.name}: mở tệp bằng đường dẫn tuyệt đối")
    return loi


def tao_repo(tot):
    tm = Path(tempfile.mkdtemp())
    (tm / "streamlit_app.py").write_text(
        'import pandas as pd\nimport streamlit as st\ndf = pd.read_csv("data/diem.csv")\nst.dataframe(df)\n' if tot else
        'import streamlit as st\nKHOA = "AIzaSyD-vi-du-khong-that-0123456789abc"\nf = open("/home/an/du_lieu.csv")\n', encoding="utf-8")
    if tot:
        (tm / "requirements.txt").write_text("streamlit>=1.40\npandas\n", encoding="utf-8")
        (tm / ".gitignore").write_text(".streamlit/secrets.toml\n", encoding="utf-8")
    (tm / ".streamlit").mkdir()
    (tm / ".streamlit" / "secrets.toml").write_text('khoa = "x"\n', encoding="utf-8")
    return tm


if __name__ == "__main__":
    assert kiem_tra_repo(tao_repo(True)) == []
    loi = kiem_tra_repo(tao_repo(False))
    assert len(loi) >= 3 and any("requirements" in l for l in loi) and any("secrets" in l for l in loi) and any("khoá" in l for l in loi) and any("tuyệt đối" in l for l in loi), loi
    print("OK")
