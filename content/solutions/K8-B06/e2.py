import datetime as dt
import html
import re
import sqlite3
from pydantic import BaseModel, Field, ValidationError, field_validator

MIEN_CHO_PHEP = ("https://github.com/", "https://example.org/")


def hien_thi(md):
    an_toan = html.escape(md, quote=True)
    def thay(m):
        chu, url = m.group(1), m.group(2)
        return f'<a href="{url}" rel="noopener">{chu}</a>' if url.startswith(MIEN_CHO_PHEP) else f"{chu} ({url})"
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", thay, an_toan)


def luu_cau_tra_loi(conn, cau_hoi, tra_loi):
    conn.execute("CREATE TABLE IF NOT EXISTS log (cau_hoi TEXT, tra_loi TEXT)")
    conn.execute("INSERT INTO log (cau_hoi, tra_loi) VALUES (?, ?)", (cau_hoi, tra_loi)); conn.commit()


class DatLichArgs(BaseModel):
    phong: str = Field(pattern=r"^H\d-\d{3}$")
    ngay: dt.date

    @field_validator("ngay")
    @classmethod
    def trong_60_ngay(cls, v):
        hom_nay = dt.date.today()
        if not (hom_nay <= v <= hom_nay + dt.timedelta(days=60)):
            raise ValueError("ngày phải trong 60 ngày tới")
        return v


def goi_cong_cu(ten, args):
    if ten != "dat_lich":
        raise ValueError("công cụ không có")
    a = DatLichArgs(**args); return {"trang_thai": "cho_xac_nhan", "phong": a.phong, "ngay": a.ngay.isoformat()}


if __name__ == "__main__":
    ra = hien_thi('Xem <script>alert(1)</script> và [mã](https://github.com/x/y) hoặc [bẫy](javascript:alert(1))')
    assert "<script>" not in ra and 'href="https://github.com/x/y"' in ra and "javascript:" in ra and 'href="javascript' not in ra
    conn = sqlite3.connect(":memory:"); doc = "Trả lời: it's fine'); DROP TABLE log; --"
    luu_cau_tra_loi(conn, "hỏi", doc); assert conn.execute("SELECT tra_loi FROM log").fetchone()[0] == doc
    assert conn.execute("SELECT count(*) FROM log").fetchone()[0] == 1
    try:
        goi_cong_cu("dat_lich", {"phong": "../etc", "ngay": dt.date.today().isoformat()}); raise AssertionError
    except ValidationError:
        pass
    try:
        goi_cong_cu("dat_lich", {"phong": "H1-301", "ngay": "2030-01-01"}); raise AssertionError
    except ValidationError:
        pass
    print(goi_cong_cu("dat_lich", {"phong": "H1-301", "ngay": (dt.date.today() + dt.timedelta(days=3)).isoformat()})); print("OK")
