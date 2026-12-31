from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
KHO: dict[int, dict] = {}


class DoiTao(BaseModel):
    ten: str
    so_thanh_vien: int
    truong_nhom: str | None = None


@app.post("/doi", status_code=201)
def tao_doi(doi: DoiTao):
    ma = len(KHO) + 1
    KHO[ma] = {"id": ma, **doi.model_dump()}
    return KHO[ma]


@app.put("/doi/{ma}")
def thay_doi(ma: int, doi: DoiTao, ghi_chu: str | None = None):
    if ma not in KHO:
        raise HTTPException(status_code=404, detail="không có đội")
    KHO[ma] = {"id": ma, **doi.model_dump()}
    kq = dict(KHO[ma])
    if ghi_chu is not None:
        kq["ghi_chu"] = ghi_chu
    return kq


if __name__ == "__main__":
    c = TestClient(app)
    r = c.post("/doi", json={"ten": "Rồng", "so_thanh_vien": 4})
    assert r.status_code == 201 and r.json() == {"id": 1, "ten": "Rồng", "so_thanh_vien": 4, "truong_nhom": None}
    assert c.post("/doi", json={"ten": "Hổ", "so_thanh_vien": 3, "truong_nhom": "An"}).json()["id"] == 2
    assert c.post("/doi", json={"ten": "Thiếu"}).status_code == 422
    r = c.put("/doi/2", params={"ghi_chu": "đổi tên"}, json={"ten": "Hổ Trắng", "so_thanh_vien": 3})
    assert r.json() == {"id": 2, "ten": "Hổ Trắng", "so_thanh_vien": 3, "truong_nhom": None, "ghi_chu": "đổi tên"}
    assert c.put("/doi/7", json={"ten": "x", "so_thanh_vien": 1}).status_code == 404
    print("OK")
