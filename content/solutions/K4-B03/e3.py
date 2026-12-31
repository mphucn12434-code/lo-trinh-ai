from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/doi")
def doi():
    """Danh sách đội đã đăng ký."""
    return []


@app.get("/doi/{ma}")
def mot_doi(ma: str):
    return {"ma": ma}


@app.post("/doi")
def them_doi():
    """Thêm một đội mới."""
    return {"ok": True}


@app.delete("/doi/{ma}")
def xoa_doi(ma: str):
    return {"ok": True}


def thieu_mo_ta(ung_dung):
    tai_lieu = TestClient(ung_dung).get("/openapi.json").json()
    thieu = []
    for duong_dan, cac_pt in tai_lieu["paths"].items():
        for pt, thong_tin in cac_pt.items():
            if not thong_tin.get("description"):
                thieu.append((pt.upper(), duong_dan))
    return sorted(thieu)


if __name__ == "__main__":
    kq = thieu_mo_ta(app)
    assert kq == [("DELETE", "/doi/{ma}"), ("GET", "/doi/{ma}")], kq
    print("OK")
