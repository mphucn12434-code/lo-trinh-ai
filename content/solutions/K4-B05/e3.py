from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, field_validator

app = FastAPI()


class BangDiem(BaseModel):
    ten: str
    cac_diem: list[float]

    @field_validator("cac_diem")
    @classmethod
    def kiem_diem(cls, v):
        if not v:
            raise ValueError("cần ít nhất một điểm")
        if any(not 0 <= d <= 10 for d in v):
            raise ValueError("điểm phải trong đoạn 0 đến 10")
        return v


def xep_loai(tb):
    return "gioi" if tb >= 8 else "kha" if tb >= 6.5 else "trung_binh" if tb >= 5 else "yeu"


@app.post("/diem/tinh")
def tinh(bang: BangDiem):
    tb = round(sum(bang.cac_diem) / len(bang.cac_diem), 2)
    return {"ten": bang.ten, "trung_binh": tb, "xep_loai": xep_loai(tb)}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.post("/diem/tinh", json={"ten": "An", "cac_diem": [8, 7.5, 9]}).json() == {"ten": "An", "trung_binh": 8.17, "xep_loai": "gioi"}
    r = c.post("/diem/tinh", json={"ten": "An", "cac_diem": []})
    assert r.status_code == 422 and "ít nhất một điểm" in r.text
    r = c.post("/diem/tinh", json={"ten": "An", "cac_diem": [11]})
    assert r.status_code == 422 and "0 đến 10" in r.text
    print("OK")
