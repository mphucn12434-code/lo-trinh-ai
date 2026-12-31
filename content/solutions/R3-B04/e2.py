import datetime as dt
import secrets
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI(); DONG_Y = {}; NHAT_KY = []
KHACH = {"kh1": {"so_du": 12_500_000, "giao_dich": [{"ngay": "2027-07-01", "so_tien": -250_000}, {"ngay": "2027-07-02", "so_tien": 5_000_000}]}}


class YeuCauDongY(BaseModel):
    khach: str
    app: str
    pham_vi: list[str]
    so_ngay: int = 90


@app.post("/dong-y")
def tao_dong_y(y: YeuCauDongY):
    if not set(y.pham_vi) <= {"doc_so_du", "doc_giao_dich"}:
        raise HTTPException(400, "phạm vi không hợp lệ")
    token = secrets.token_urlsafe(16); DONG_Y[token] = {"khach": y.khach, "app": y.app, "pham_vi": set(y.pham_vi), "het_han": dt.datetime.now() + dt.timedelta(days=min(y.so_ngay, 90)), "thu_hoi": False}
    return {"token": token}


@app.post("/dong-y/{token}/thu-hoi")
def thu_hoi(token: str):
    DONG_Y[token]["thu_hoi"] = True; return {"ok": True}


def can_pham_vi(pham_vi):
    def kiem(authorization: Annotated[str | None, Header()] = None):
        token = (authorization or "").removeprefix("Bearer "); d = DONG_Y.get(token); ket_qua = "ok"
        try:
            if not d or d["thu_hoi"] or d["het_han"] < dt.datetime.now():
                ket_qua = "401"; raise HTTPException(401, "đồng ý không còn hiệu lực")
            if pham_vi not in d["pham_vi"]:
                ket_qua = "403"; raise HTTPException(403, "ngoài phạm vi đồng ý")
            return d
        finally:
            NHAT_KY.append({"app": d["app"] if d else None, "luc": dt.datetime.now().isoformat(), "pham_vi": pham_vi, "ket_qua": ket_qua})
    return kiem


@app.get("/tai-khoan/so-du")
def so_du(d: Annotated[dict, Depends(can_pham_vi("doc_so_du"))]):
    return {"so_du": KHACH[d["khach"]]["so_du"]}


@app.get("/tai-khoan/giao-dich")
def giao_dich(d: Annotated[dict, Depends(can_pham_vi("doc_giao_dich"))]):
    return KHACH[d["khach"]]["giao_dich"]


if __name__ == "__main__":
    c = TestClient(app); tk = c.post("/dong-y", json={"khach": "kh1", "app": "app-quan-ly-chi-tieu", "pham_vi": ["doc_so_du"]}).json()["token"]; h = {"Authorization": f"Bearer {tk}"}
    assert c.get("/tai-khoan/so-du", headers=h).json()["so_du"] == 12_500_000
    assert c.get("/tai-khoan/giao-dich", headers=h).status_code == 403
    c.post(f"/dong-y/{tk}/thu-hoi"); assert c.get("/tai-khoan/so-du", headers=h).status_code == 401
    assert c.get("/tai-khoan/so-du", headers={"Authorization": "Bearer sai"}).status_code == 401
    assert len(NHAT_KY) == 4 and [l["ket_qua"] for l in NHAT_KY] == ["ok", "403", "401", "401"]
    print(NHAT_KY[1]); print("OK")
