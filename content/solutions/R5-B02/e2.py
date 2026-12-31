import base64
import binascii
import re
import tempfile
from pathlib import Path

CHU_KY = {"PNG": b"\x89PNG\r\n\x1a\n", "JPEG": b"\xff\xd8\xff", "PDF": b"%PDF", "ZIP": b"PK\x03\x04", "GIF": b"GIF8"}
DUOI = {"PNG": {".png"}, "JPEG": {".jpg", ".jpeg"}, "PDF": {".pdf"}, "ZIP": {".zip", ".docx", ".xlsx", ".pptx"}, "GIF": {".gif"}}
MAU = {"co": r"picoCTF\{[^}]{1,80}\}", "email": r"[\w.+-]+@[\w-]+\.[\w.]+", "ipv4": r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "sha256": r"\b[a-f0-9]{64}\b"}


def nhan_dang(p):
    dau = Path(p).read_bytes()[:16]; loai = next((k for k, v in CHU_KY.items() if dau.startswith(v)), "không rõ")
    canh_bao = loai != "không rõ" and Path(p).suffix.lower() not in DUOI[loai]
    return loai, canh_bao


def trich_chuoi(p, min_len=6):
    return re.findall(rb"[\x20-\x7e]{%d,}" % min_len, Path(p).read_bytes())


def tim_mau(s):
    return {ten: re.findall(m, s) for ten, m in MAU.items() if re.findall(m, s)}


def giai_ma_lop(s, toi_da=5):
    for lop in range(toi_da):
        if s.isprintable() and not re.fullmatch(r"[A-Za-z0-9+/=]+|[0-9a-fA-F]+", s.strip()):
            return s, lop
        try:
            s = bytes.fromhex(s.strip()).decode() if re.fullmatch(r"[0-9a-fA-F]+", s.strip()) and len(s.strip()) % 2 == 0 else base64.b64decode(s.strip(), validate=True).decode()
        except (binascii.Error, UnicodeDecodeError, ValueError):
            return s, lop
    return s, toi_da


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / "anh.txt").write_bytes(CHU_KY["PNG"] + b"\0" * 20)
        assert nhan_dang(d / "anh.txt") == ("PNG", True)
        co = "picoCTF{chu_ky_hon_duoi_tep}"; hai_lop = base64.b64encode(base64.b64encode(co.encode())).decode()
        (d / "du_lieu.bin").write_bytes(b"\0\1\2" + b"lien he: an@example.org tu 10.0.0.5 " + hai_lop.encode() + b"\xff\xfe")
        chuoi = [c.decode() for c in trich_chuoi(d / "du_lieu.bin")]; assert any("example.org" in c for c in chuoi)
        mau = tim_mau(" ".join(chuoi)); assert mau["email"] == ["an@example.org"] and mau["ipv4"] == ["10.0.0.5"]
        van_ban, lop = giai_ma_lop(hai_lop); assert van_ban == co and lop == 2 and tim_mau(van_ban)["co"] == [co]
    print("nhận dạng, strings, regex, giải 2 lớp base64: đúng"); print("OK")
