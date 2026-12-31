from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class DangKy(BaseModel):
    ten: str
    email: str


@app.exception_handler(RequestValidationError)
def loi_gon(request: Request, exc: RequestValidationError):
    truong = [".".join(str(p) for p in e["loc"] if p != "body") for e in exc.errors()]
    return JSONResponse(status_code=422, content={"loi": "du_lieu_khong_hop_le", "truong": truong, "so_loi": len(truong)})


@app.post("/dang-ky")
def dang_ky(dk: DangKy):
    return {"ok": True}


@app.get("/dang-ky-cu", deprecated=True)
def dang_ky_cu():
    return {"thong_bao": "dùng POST /dang-ky"}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.post("/dang-ky", json={})
    assert r.status_code == 422 and r.json() == {"loi": "du_lieu_khong_hop_le", "truong": ["ten", "email"], "so_loi": 2}, r.text
    assert c.post("/dang-ky", json={"ten": "An", "email": "a@b.c"}).json() == {"ok": True}
    assert c.get("/openapi.json").json()["paths"]["/dang-ky-cu"]["get"]["deprecated"] is True
    print("OK")
