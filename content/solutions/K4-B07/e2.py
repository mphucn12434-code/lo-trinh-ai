from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI()


class ThanhVien(BaseModel):
    ten: str = Field(min_length=2, max_length=40)
    ky_nang: set[str] = Field(default_factory=set)


class Doi(BaseModel):
    ten: str = Field(min_length=2, max_length=40, description="Tên đội")
    thanh_vien: list[ThanhVien] = Field(min_length=2, max_length=5)


class SanPham(BaseModel):
    ten: str = Field(min_length=1)
    link_demo: HttpUrl
    mo_ta: str = Field(default="", max_length=300)


@app.post("/nop")
def nop(doi: Doi, san_pham: SanPham):
    ky_nang = set().union(*(tv.ky_nang for tv in doi.thanh_vien))
    return {"doi": doi.ten, "so_thanh_vien": len(doi.thanh_vien), "so_ky_nang": len(ky_nang), "demo": str(san_pham.link_demo)}


if __name__ == "__main__":
    c = TestClient(app)
    doi = {"ten": "Rồng", "thanh_vien": [{"ten": "An", "ky_nang": ["python", "sql"]}, {"ten": "Bình", "ky_nang": ["python", "ui"]}]}
    sp = {"ten": "Bảng điểm", "link_demo": "https://example.org/demo"}
    r = c.post("/nop", json={"doi": doi, "san_pham": sp})
    assert r.status_code == 200 and r.json()["so_ky_nang"] == 3 and r.json()["so_thanh_vien"] == 2, r.text
    assert c.post("/nop", json={"doi": {"ten": "Rồng", "thanh_vien": doi["thanh_vien"][:1]}, "san_pham": sp}).status_code == 422
    assert c.post("/nop", json={"doi": doi, "san_pham": {"ten": "x", "link_demo": "khong-phai-url"}}).status_code == 422
    assert c.post("/nop", json={"doi": doi, "san_pham": {**sp, "mo_ta": "a" * 301}}).status_code == 422
    print("OK")
