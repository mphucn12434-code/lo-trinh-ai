import secrets
from collections import defaultdict
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import numpy as np

app = FastAPI(); BUOC = ["tai_app", "nhap_thong_tin", "ekyc", "ky", "nap_tien"]; SU_KIEN = defaultdict(set); CHAT = {"tong": 0, "chuyen_nv": 0}; DONG_Y = {}
Y_DINH = {"so_du": ["số dư", "con bao nhieu tien", "kiểm tra số dư", "tiền trong tài khoản", "xem so du"], "khoa_the": ["khoá thẻ", "mất thẻ", "khoa the", "chặn thẻ", "thẻ bị đánh cắp"],
          "chuyen_tien": ["chuyển tiền", "chuyen khoan", "gửi tiền", "chuyển 2 triệu", "chuyen cho ban"], "gap_nhan_vien": ["gặp nhân viên", "người thật", "tổng đài", "hỗ trợ trực tiếp", "gọi cho tôi"]}
X = [c for cs in Y_DINH.values() for c in cs]; y = [k for k, cs in Y_DINH.items() for _ in cs]
BOT = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)), LogisticRegression(max_iter=2000, C=5)).fit(X, y)


class SuKien(BaseModel):
    khach: str
    buoc: str


class Cau(BaseModel):
    text: str


@app.post("/pheu/su-kien")
def su_kien(s: SuKien):
    SU_KIEN[s.khach].add(s.buoc); return {"ok": True}


def ti_le_hoan_thanh():
    return sum(1 for b in SU_KIEN.values() if "nap_tien" in b) / max(len(SU_KIEN), 1)


@app.post("/chat")
def chat(c: Cau):
    p = BOT.predict_proba([c.text])[0]; i = int(np.argmax(p)); y_dinh = BOT.classes_[i] if p[i] >= 0.5 else "gap_nhan_vien"
    CHAT["tong"] += 1; CHAT["chuyen_nv"] += y_dinh == "gap_nhan_vien"; return {"y_dinh": y_dinh, "tin_cay": float(p[i])}


@app.post("/dong-y")
def dong_y(khach: str, pham_vi: str):
    t = secrets.token_urlsafe(8); DONG_Y[t] = {"khach": khach, "pham_vi": pham_vi, "hieu_luc": True}; return {"token": t}


@app.post("/dong-y/{t}/thu-hoi")
def thu_hoi(t: str):
    DONG_Y[t]["hieu_luc"] = False; return {"ok": True}


@app.get("/tai-khoan/so-du")
def so_du(authorization: Annotated[str | None, Header()] = None):
    d = DONG_Y.get((authorization or "").removeprefix("Bearer "))
    if not d or not d["hieu_luc"] or d["pham_vi"] != "doc_so_du":
        raise HTTPException(401)
    return {"so_du": 1_000_000}


@app.get("/bao-cao")
def bao_cao():
    return {"hoan_thanh_pheu": ti_le_hoan_thanh(), "ti_le_chuyen_nhan_vien": CHAT["chuyen_nv"] / max(CHAT["tong"], 1), "dong_y_hieu_luc": sum(d["hieu_luc"] for d in DONG_Y.values())}


if __name__ == "__main__":
    c = TestClient(app); rng = np.random.default_rng(0)
    for k in range(50):
        n_buoc = int(rng.choice([2, 3, 4, 5], p=[0.2, 0.3, 0.2, 0.3]))
        for b in BUOC[:n_buoc]:
            c.post("/pheu/su-kien", json={"khach": f"k{k}", "buoc": b})
    cau = ["con bao nhieu tien", "khoa the giup", "chuyển 500k", "thời tiết", "gặp người thật"] * 4
    for q in cau:
        c.post("/chat", json={"text": q})
    t1 = c.post("/dong-y", params={"khach": "k1", "pham_vi": "doc_so_du"}).json()["token"]; t2 = c.post("/dong-y", params={"khach": "k2", "pham_vi": "doc_so_du"}).json()["token"]; c.post(f"/dong-y/{t2}/thu-hoi")
    assert c.get("/tai-khoan/so-du", headers={"Authorization": f"Bearer {t1}"}).status_code == 200
    bc = c.get("/bao-cao").json(); print(bc)
    hoan = sum(1 for b in SU_KIEN.values() if "nap_tien" in b) / 50
    assert abs(bc["hoan_thanh_pheu"] - hoan) < 1e-9 and 0.3 <= bc["ti_le_chuyen_nhan_vien"] <= 0.5 and bc["dong_y_hieu_luc"] == 1
    print("OK")
