import re

XAU = """
FROM python
ENV API_KEY=abc123
WORKDIR /app
COPY . .
RUN pip install fastapi uvicorn
CMD uvicorn main:app
"""
TOT = """
# image nền có tag, thư viện cố định trong requirements.txt
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir \\
    -r requirements.txt
COPY . .
RUN useradd --create-home nguoidung
USER nguoidung
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
"""


def tach_lenh(van_ban):
    gop = re.sub(r"\\\s*\n\s*", " ", van_ban)
    dong = [d.strip() for d in gop.splitlines()]
    return [tuple(d.split(None, 1)) for d in dong if d and not d.startswith("#")]


def kiem(van_ban):
    lenh, loi = tach_lenh(van_ban), set()
    vi_tri_chep = vi_tri_cai = None
    nguoi_dung = "root"
    for i, (ten, doi_so) in enumerate(lenh):
        ten = ten.upper()
        if ten == "FROM":
            anh = doi_so.split()[0]
            if ":" not in anh or anh.endswith(":latest"):
                loi.add("TAG")
        elif ten in ("ENV", "ARG") and re.search(r"(KEY|TOKEN|SECRET|PASSWORD)\w*\s*[= ]\s*\S", doi_so, re.I):
            loi.add("SECRET")
        elif ten == "COPY" and doi_so.split()[0] == "." and vi_tri_chep is None:
            vi_tri_chep = i
        elif ten == "RUN" and "pip install" in doi_so:
            vi_tri_cai = i
            goi = [t for t in doi_so.split("pip install", 1)[1].split() if not t.startswith("-")]
            if "-r" not in doi_so.split() and any("==" not in g for g in goi):
                loi.add("PIN")
        elif ten == "USER":
            nguoi_dung = doi_so.strip()
        elif ten == "CMD" and not doi_so.startswith("["):
            loi.add("CMD")
    if nguoi_dung in ("root", "0"):
        loi.add("ROOT")
    if vi_tri_chep is not None and vi_tri_cai is not None and vi_tri_chep < vi_tri_cai:
        loi.add("CACHE")
    return loi


if __name__ == "__main__":
    print("bản xấu:", sorted(kiem(XAU)))
    print("bản tốt:", sorted(kiem(TOT)))
    assert kiem(XAU) == {"TAG", "PIN", "ROOT", "SECRET", "CACHE", "CMD"}
    assert kiem(TOT) == set()
    print("OK")
