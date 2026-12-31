from fastapi import FastAPI, HTTPException, Response, status
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
DU_LIEU = {"nen": {"mau": "trắng"}, "nut": {"mau": "đỏ", "kich_thuoc": 14, "ghi_chu": "nút chính"}}


class CauHinh(BaseModel):
    mau: str = "xanh"
    kich_thuoc: int = 10
    ghi_chu: str | None = None


def lay(ten):
    if ten not in DU_LIEU:
        raise HTTPException(status_code=404, detail="không có cấu hình")
    return CauHinh(**DU_LIEU[ten])


@app.get("/cau-hinh/{ten}", response_model=CauHinh, response_model_exclude_unset=True)
def cau_hinh(ten: str):
    return lay(ten)


@app.get("/cau-hinh-day-du/{ten}", response_model=CauHinh)
def cau_hinh_day_du(ten: str):
    return lay(ten)


@app.delete("/cau-hinh/{ten}", status_code=status.HTTP_204_NO_CONTENT)
def xoa(ten: str):
    if ten not in DU_LIEU:
        raise HTTPException(status_code=404, detail="không có cấu hình")
    del DU_LIEU[ten]
    return Response(status_code=204)


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/cau-hinh/nen").json() == {"mau": "trắng"}
    assert c.get("/cau-hinh-day-du/nen").json() == {"mau": "trắng", "kich_thuoc": 10, "ghi_chu": None}
    assert set(c.get("/cau-hinh/nut").json()) == {"mau", "kich_thuoc", "ghi_chu"}
    r = c.delete("/cau-hinh/nen"); assert r.status_code == 204 and r.content == b""
    assert c.get("/cau-hinh/nen").status_code == 404
    print("OK")
