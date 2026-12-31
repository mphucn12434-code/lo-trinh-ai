import os
import stat
import tempfile
from pathlib import Path

TEN_BI_MAT = (".env", "id_rsa", "credentials", ".pem", ".key")
DUOI_DU_LIEU = {".txt", ".json", ".md", ".csv", ".yaml", ".yml"}


def kiem_thu_muc(goc, lon_mb=50):
    phat_hien = []
    for p in Path(goc).rglob("*"):
        if not p.is_file():
            continue
        st = p.stat(); ten = p.name.lower()
        if st.st_mode & stat.S_IWOTH:
            phat_hien.append(("ghi cho mọi người", str(p)))
        if p.suffix in DUOI_DU_LIEU and st.st_mode & stat.S_IXUSR:
            phat_hien.append(("tệp dữ liệu có bit thực thi", str(p)))
        if any(t in ten for t in TEN_BI_MAT):
            phat_hien.append(("tên gợi bí mật", str(p)))
        if st.st_size > lon_mb * 1024 * 1024:
            phat_hien.append(("tệp lớn bất thường", str(p)))
    return phat_hien


def bao_cao(goc):
    ph = kiem_thu_muc(goc)
    for loai, duong in ph:
        print(f"[!] {loai}: {duong}")
    print(f"{len(ph)} phát hiện trong {goc}"); return 1 if ph else 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / "sach").mkdir(); (d / "sach" / "ghi_chu.md").write_text("ok")
        (d / "loi").mkdir(); (d / "loi" / "cong_khai.txt").write_text("x"); os.chmod(d / "loi" / "cong_khai.txt", 0o666)
        (d / "loi" / "du_lieu.json").write_text("{}"); os.chmod(d / "loi" / "du_lieu.json", 0o755)
        (d / "loi" / ".env").write_text("KHOA=abc"); (d / "loi" / "to.bin").write_bytes(b"\0" * (51 * 1024 * 1024))
        assert bao_cao(d / "sach") == 0
        loai = {l for l, _ in kiem_thu_muc(d / "loi")}; assert loai == {"ghi cho mọi người", "tệp dữ liệu có bit thực thi", "tên gợi bí mật", "tệp lớn bất thường"} and bao_cao(d / "loi") == 1
    print("OK")
