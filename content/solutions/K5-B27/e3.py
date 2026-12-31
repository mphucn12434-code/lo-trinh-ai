import tempfile
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(42); n = 1500
df = pd.DataFrame({"so_commit": rng.poisson(8, n), "dong_readme": rng.integers(0, 300, n), "truong": rng.choice(["HUCE", "BKHN", "NEU"], n), "co_video": rng.choice(["co", "khong"], n)})
y = ((0.08 * df["so_commit"] + 0.004 * df["dong_readme"] + 0.6 * (df["co_video"] == "co") + rng.normal(0, 0.5, n)) > 1.5).astype(int)
pipe = Pipeline([("tx", ColumnTransformer([("so", StandardScaler(), ["so_commit", "dong_readme"]), ("loai", OneHotEncoder(handle_unknown="ignore"), ["truong", "co_video"])])), ("lr", LogisticRegression())]).fit(df, y)
DUONG = Path(tempfile.mkdtemp()) / "k5_model.joblib"; joblib.dump({"pipeline": pipe, "meta": {"ten": "logistic-k5", "huan_luyen_ngay": "2027-10-15", "test_auc": 0.84}}, DUONG)


class HoSo(BaseModel):
    so_commit: int = Field(ge=0, le=10000)
    dong_readme: int = Field(ge=0, le=100000)
    truong: str = Field(min_length=1, max_length=50)
    co_video: Literal["co", "khong"]


@asynccontextmanager
async def lifespan(app: FastAPI):
    goi = joblib.load(DUONG); app.state.pipeline = goi["pipeline"]; app.state.meta = goi["meta"]
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/mo-hinh")
def mo_hinh():
    return app.state.meta


@app.post("/du-doan")
def du_doan(ho_so: HoSo, nguong: float = Query(0.5, ge=0, le=1)):
    p = float(app.state.pipeline.predict_proba(pd.DataFrame([ho_so.model_dump()]))[0, 1])
    return {"xac_suat": round(p, 4), "nhan": int(p >= nguong), "nguong": nguong}


if __name__ == "__main__":
    with TestClient(app) as c:
        assert c.get("/mo-hinh").json()["ten"] == "logistic-k5"
        tot = {"so_commit": 30, "dong_readme": 250, "truong": "HUCE", "co_video": "co"}
        r = c.post("/du-doan", json=tot); assert r.status_code == 200 and 0 <= r.json()["xac_suat"] <= 1
        assert c.post("/du-doan", json={**tot, "so_commit": -1}).status_code == 422
        assert c.post("/du-doan", json={**tot, "co_video": "maybe"}).status_code == 422
        assert c.post("/du-doan", json={**tot, "truong": "Trường Lạ"}).status_code == 200
        X = [{"so_commit": int(a), "dong_readme": int(b), "truong": "HUCE", "co_video": v} for a, b, v in zip(rng.poisson(8, 200), rng.integers(0, 300, 200), rng.choice(["co", "khong"], 200))]
        d9 = sum(c.post("/du-doan", params={"nguong": 0.9}, json=h).json()["nhan"] for h in X); d3 = sum(c.post("/du-doan", params={"nguong": 0.3}, json=h).json()["nhan"] for h in X)
        assert d9 < d3
    print("OK")
