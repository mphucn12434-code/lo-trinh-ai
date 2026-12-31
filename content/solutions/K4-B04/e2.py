from enum import Enum
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
DIEM = [{"ma_sv": 1001, "mon": "GT1", "diem": 8.5}, {"ma_sv": 1001, "mon": "VL1", "diem": 6.0},
        {"ma_sv": 1002, "mon": "GT1", "diem": 5.5}]


class XepLoai(str, Enum):
    gioi = "gioi"
    kha = "kha"
    trung_binh = "trung_binh"


NGUONG = {XepLoai.gioi: 8.0, XepLoai.kha: 6.5, XepLoai.trung_binh: 5.0}


@app.get("/diem/{ma_sv}")
def diem_cua(ma_sv: int):
    kq = [d for d in DIEM if d["ma_sv"] == ma_sv]
    if not kq:
        raise HTTPException(status_code=404, detail="không có sinh viên")
    return kq


@app.get("/diem")
def loc_diem(mon: str | None = None, toi_thieu: float = 0):
    return [d for d in DIEM if (mon is None or d["mon"] == mon) and d["diem"] >= toi_thieu]


@app.get("/xep-loai/{loai}")
def xep_loai(loai: XepLoai):
    return {"loai": loai, "tu_diem": NGUONG[loai]}


if __name__ == "__main__":
    c = TestClient(app)
    assert len(c.get("/diem/1001").json()) == 2
    assert c.get("/diem/9999").status_code == 404
    assert c.get("/diem/abc").status_code == 422
    assert len(c.get("/diem").json()) == 3
    assert [d["ma_sv"] for d in c.get("/diem", params={"mon": "GT1", "toi_thieu": 6}).json()] == [1001]
    assert c.get("/xep-loai/gioi").json() == {"loai": "gioi", "tu_diem": 8.0}
    assert c.get("/xep-loai/xuat-sac").status_code == 422
    print("OK")
