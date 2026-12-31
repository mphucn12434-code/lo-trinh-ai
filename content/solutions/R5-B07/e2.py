import ast
import re
import tempfile
from pathlib import Path

GOI_Y = {"bam_yeu_mat_khau": "dùng hashlib.pbkdf2_hmac hoặc scrypt có muối", "random_cho_token": "dùng secrets.token_urlsafe", "khoa_hang": "đưa khoá vào biến môi trường",
         "so_sanh_bam": "dùng hmac.compare_digest", "aes_ecb": "dùng AES-GCM hoặc chế độ có xác thực"}


def quet(ma):
    cay = ast.parse(ma); phat_hien = []
    for node in ast.walk(cay):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            goi = f"{getattr(node.func.value, 'id', '')}.{node.func.attr}"; dong = node.lineno; vb = ast.get_source_segment(ma, node) or ""
            if goi in ("hashlib.md5", "hashlib.sha1", "hashlib.sha256") and re.search(r"pass|mat_khau|mk\b", vb, re.I):
                phat_hien.append((dong, "bam_yeu_mat_khau"))
            if goi in ("random.random", "random.randint", "random.choice", "random.getrandbits") and re.search(r"token|session|phien|otp", ma.splitlines()[dong - 1], re.I):
                phat_hien.append((dong, "random_cho_token"))
            if goi == "AES.new" and any(isinstance(a, ast.Attribute) and a.attr == "MODE_ECB" for a in node.args):
                phat_hien.append((dong, "aes_ecb"))
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            ten = " ".join(getattr(t, "id", "") for t in node.targets)
            if re.search(r"key|khoa|secret|password|mat_khau|token", ten, re.I) and len(node.value.value) >= 16:
                phat_hien.append((node.lineno, "khoa_hang"))
        if isinstance(node, ast.Compare) and any(isinstance(op, ast.Eq) for op in node.ops):
            vb = ast.get_source_segment(ma, node) or ""
            if re.search(r"hash|bam|digest", vb, re.I):
                phat_hien.append((node.lineno, "so_sanh_bam"))
    return sorted(set(phat_hien))


def bao_cao(duong):
    ph = quet(Path(duong).read_text())
    for dong, loai in ph:
        print(f"{duong.name}:{dong}: {loai}: {GOI_Y[loai]}")
    return ph


LOI = """import hashlib, random
API_KEY = "abcdefghijklmnopqrstuvwxyz123456"
def luu(mat_khau): return hashlib.md5(mat_khau.encode()).hexdigest()
def token_phien(): return str(random.getrandbits(64))
def kiem(bam_luu, bam_moi): return bam_luu == bam_moi
def ma_hoa(k, d): return AES.new(k, AES.MODE_ECB).encrypt(d)
"""
SACH = """import hashlib, hmac, os, secrets
def luu(mk): return hashlib.pbkdf2_hmac("sha256", mk.encode(), os.urandom(16), 200000)
def token_phien(): return secrets.token_urlsafe(32)
def kiem(a, b): return hmac.compare_digest(a, b)
KHOA = os.environ.get("API_KEY")
"""

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "loi.py").write_text(LOI); (Path(d) / "sach.py").write_text(SACH)
        ph = bao_cao(Path(d) / "loi.py"); assert {l for _, l in ph} == set(GOI_Y) and len(ph) == 5
        assert bao_cao(Path(d) / "sach.py") == []
    print("OK")
