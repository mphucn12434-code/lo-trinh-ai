from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
MON = [f"Môn {i:02d}" for i in range(1, 21)] + ["Nhập môn AI", "AI cho dữ liệu", "Đạo đức ai"]


@app.get("/tim")
def tim(q: str, trang: int = 1, moi_trang: int = 5):
    khop = [m for m in MON if q.lower() in m.lower()]
    dau = (trang - 1) * moi_trang
    return {"tong": len(khop), "trang": trang, "ket_qua": khop[dau:dau + moi_trang]}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/tim").status_code == 422
    r = c.get("/tim", params={"q": "môn"}).json()
    assert r["tong"] == 21 and len(r["ket_qua"]) == 5 and r["trang"] == 1
    assert c.get("/tim", params={"q": "môn", "trang": 2, "moi_trang": 10}).json()["ket_qua"][0] == "Môn 11"
    r = c.get("/tim", params={"q": "môn", "trang": 99})
    assert r.status_code == 200 and r.json()["ket_qua"] == []
    assert c.get("/tim", params={"q": "ai"}).json()["tong"] == 3
    assert c.get("/tim", params={"q": "x", "moi_trang": "nhiều"}).status_code == 422
    print("OK")
