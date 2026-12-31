from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.testclient import TestClient

app = FastAPI()
KHOA = {"rong-1": "Đội Rồng", "ho-2": "Đội Hổ"}
BAI_NOP = [{"id": i, "doi": "Đội Rồng" if i % 2 else "Đội Hổ"} for i in range(1, 13)]


class PhanTrang:
    def __init__(self, trang: Annotated[int, Query(ge=1)] = 1, moi_trang: Annotated[int, Query(ge=1, le=50)] = 5):
        self.trang, self.moi_trang = trang, moi_trang

    def cat(self, ds):
        dau = (self.trang - 1) * self.moi_trang
        return ds[dau:dau + self.moi_trang]


def kiem_khoa(x_api_key: Annotated[str | None, Header()] = None):
    if x_api_key not in KHOA:
        raise HTTPException(status_code=401, detail="thiếu hoặc sai khoá")
    return x_api_key


def nguoi_hien_tai(khoa: Annotated[str, Depends(kiem_khoa)]):
    return KHOA[khoa]


@app.get("/bai-nop")
def ds_bai_nop(pt: Annotated[PhanTrang, Depends()]):
    return {"trang": pt.trang, "muc": pt.cat(BAI_NOP)}


@app.get("/doi")
def ds_doi(pt: Annotated[PhanTrang, Depends()]):
    return pt.cat(sorted(set(KHOA.values())))


@app.post("/bai-nop", status_code=201, dependencies=[Depends(kiem_khoa)])
def them_bai_nop():
    return {"ok": True}


@app.get("/toi")
def toi(doi: Annotated[str, Depends(nguoi_hien_tai)]):
    return {"doi": doi}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.get("/bai-nop", params={"trang": 3, "moi_trang": 5}).json()
    assert r["trang"] == 3 and [m["id"] for m in r["muc"]] == [11, 12]
    assert c.get("/doi").json() == ["Đội Hổ", "Đội Rồng"]
    assert c.get("/bai-nop", params={"moi_trang": 0}).status_code == 422
    assert c.post("/bai-nop").status_code == 401
    assert c.post("/bai-nop", headers={"X-Api-Key": "rong-1"}).status_code == 201
    assert c.get("/toi", headers={"X-Api-Key": "ho-2"}).json() == {"doi": "Đội Hổ"}
    print("OK")
