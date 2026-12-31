from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

KHOA = {"k-an": "an", "k-binh": "binh"}


def tao_app(an_toan):
    app = FastAPI(debug=not an_toan); ghi_chu = {}

    def nguoi_dung(x_api_key: Annotated[str | None, Header()] = None):
        if x_api_key not in KHOA:
            raise HTTPException(401)
        return KHOA[x_api_key]

    class GhiChu(BaseModel):
        noi_dung: str

    @app.put("/ghi-chu/{chu}")
    def ghi(chu: str, g: GhiChu, nd: Annotated[str, Depends(nguoi_dung)]):
        if chu != nd:
            raise HTTPException(403)
        ghi_chu[chu] = g.noi_dung; return {"ok": True}

    @app.get("/loi-noi-bo")
    def loi_noi_bo():
        raise RuntimeError("/srv/app/bi_mat.py: kết nối cơ sở dữ liệu thất bại")

    if an_toan:
        @app.exception_handler(Exception)
        async def an_loi(request: Request, exc: Exception):
            return JSONResponse(status_code=500, content={"loi": "lỗi máy chủ, mã sự cố đã ghi log"})

        @app.middleware("http")
        async def header_bao_mat(request: Request, call_next):
            r = await call_next(request); r.headers["X-Content-Type-Options"] = "nosniff"; r.headers["Content-Security-Policy"] = "default-src 'self'"; return r
    return app


def bo_kiem(app):
    c = TestClient(app, raise_server_exceptions=False); loi = []
    if c.put("/ghi-chu/an", json={"noi_dung": "x"}).status_code != 401:
        loi.append("ghi không xác thực không bị 401")
    if c.put("/ghi-chu/an", json={"noi_dung": "x"}, headers={"X-Api-Key": "k-binh"}).status_code != 403:
        loi.append("ghi vào dữ liệu người khác không bị 403")
    if c.put("/ghi-chu/an", json={"noi_dung": 123456}, headers={"X-Api-Key": "k-an"}).status_code != 422:
        loi.append("đầu vào sai kiểu không bị 422")
    r = c.get("/loi-noi-bo")
    if r.status_code != 500 or "/srv/" in r.text or "Traceback" in r.text or "bi_mat" in r.text:
        loi.append("phản hồi lỗi lộ chi tiết nội bộ")
    r = c.put("/ghi-chu/an", json={"noi_dung": "x"}, headers={"X-Api-Key": "k-an"})
    for h in ("X-Content-Type-Options", "Content-Security-Policy"):
        if h not in r.headers:
            loi.append(f"thiếu header {h}")
    return loi


if __name__ == "__main__":
    truoc = bo_kiem(tao_app(an_toan=False)); print("trước khi sửa:", truoc)
    assert any("lộ chi tiết" in l for l in truoc) and any("thiếu header" in l for l in truoc) and len(truoc) == 3
    sau = bo_kiem(tao_app(an_toan=True)); print("sau khi sửa:", sau); assert sau == []
    print("OK")
