from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class SanPham(BaseModel):
    ten: str
    gia: int
    so_luong: int
    cap_nhat_luc: datetime


class SanPhamCapNhat(BaseModel):
    ten: str | None = None
    gia: int | None = None
    so_luong: int | None = None


class HetHangError(Exception):
    def __init__(self, ma):
        self.ma = ma


BAY_GIO = datetime(2027, 7, 1, tzinfo=timezone.utc)
KHO = {1: jsonable_encoder(SanPham(ten="Áo đội", gia=120000, so_luong=0, cap_nhat_luc=BAY_GIO))}


@app.exception_handler(HetHangError)
def het_hang(request: Request, exc: HetHangError):
    return JSONResponse(status_code=409, content={"loi": "het_hang", "san_pham": exc.ma})


def lay(ma):
    if ma not in KHO:
        raise HTTPException(status_code=404, detail="không có sản phẩm", headers={"X-Error": "not-found"})
    return SanPham(**KHO[ma])


@app.get("/san-pham/{ma}", tags=["san-pham"], summary="Xem một sản phẩm")
def xem(ma: int) -> SanPham:
    return lay(ma)


@app.patch("/san-pham/{ma}", tags=["san-pham"], summary="Cập nhật một phần")
def cap_nhat(ma: int, body: SanPhamCapNhat) -> SanPham:
    cu = lay(ma)
    moi = cu.model_copy(update={**body.model_dump(exclude_unset=True), "cap_nhat_luc": datetime(2027, 7, 2, tzinfo=timezone.utc)})
    KHO[ma] = jsonable_encoder(moi)
    return moi


@app.post("/san-pham/{ma}/mua", tags=["don-hang"], summary="Mua một đơn vị")
def mua(ma: int):
    sp = lay(ma)
    if sp.so_luong == 0:
        raise HetHangError(ma)
    KHO[ma]["so_luong"] -= 1
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.get("/san-pham/9"); assert r.status_code == 404 and r.headers["x-error"] == "not-found"
    r = c.patch("/san-pham/1", json={"gia": 99000})
    assert r.json()["ten"] == "Áo đội" and r.json()["gia"] == 99000 and r.json()["cap_nhat_luc"].startswith("2027-07-02")
    assert isinstance(KHO[1]["cap_nhat_luc"], str)
    assert c.post("/san-pham/1/mua").json() == {"loi": "het_hang", "san_pham": 1} and c.post("/san-pham/1/mua").status_code == 409
    tai_lieu = c.get("/openapi.json").json()
    assert tai_lieu["paths"]["/san-pham/{ma}"]["get"]["tags"] == ["san-pham"]
    print("OK")
