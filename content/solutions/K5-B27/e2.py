import tempfile
import warnings
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, roc_auc_score
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore", category=ConvergenceWarning)

if __name__ == "__main__":
    rng = np.random.default_rng(41); n = 3000
    df = pd.DataFrame({"ngay": pd.date_range("2025-01-01", periods=n, freq="h"), "so_commit": rng.poisson(8, n), "dong_readme": rng.integers(0, 300, n),
                       "truong": rng.choice(["HUCE", "BKHN", "NEU", "FTU"], n), "co_video": rng.choice(["co", "khong"], n)})
    diem_an = 0.08 * df["so_commit"] + 0.004 * df["dong_readme"] + 0.6 * (df["co_video"] == "co") + 0.3 * (df["truong"] == "BKHN") + rng.normal(0, 0.5, n)
    df["vao_chung_ket"] = (diem_an > np.quantile(diem_an, 0.7)).astype(int)
    df = df.sort_values("ngay"); a, b = int(0.7 * n), int(0.85 * n); tr, va, te = df.iloc[:a], df.iloc[a:b], df.iloc[b:]
    so, loai, nhan = ["so_commit", "dong_readme"], ["truong", "co_video"], "vao_chung_ket"
    tien_xu_ly = lambda: ColumnTransformer([("so", StandardScaler(), so), ("loai", OneHotEncoder(handle_unknown="ignore"), loai)])
    ung_vien = {"logistic": LogisticRegression(max_iter=1000), "mlp": MLPClassifier(hidden_layer_sizes=(16,), max_iter=800, random_state=0)}
    f1_va = {}
    for ten, m in ung_vien.items():
        p = Pipeline([("tien_xu_ly", tien_xu_ly()), ("model", m)]).fit(tr[so + loai], tr[nhan])
        f1_va[ten] = f1_score(va[nhan], p.predict(va[so + loai]))
    chon = max(f1_va, key=f1_va.get)
    cuoi = Pipeline([("tien_xu_ly", tien_xu_ly()), ("model", ung_vien[chon])]).fit(pd.concat([tr, va])[so + loai], pd.concat([tr, va])[nhan])
    f1_te = f1_score(te[nhan], cuoi.predict(te[so + loai])); auc_te = roc_auc_score(te[nhan], cuoi.predict_proba(te[so + loai])[:, 1])
    acc_base = max(te[nhan].mean(), 1 - te[nhan].mean()); acc_te = float(np.mean(cuoi.predict(te[so + loai]) == te[nhan]))
    print(f"validation F1 {f1_va}; chọn {chon}; test F1 {f1_te:.3f}, AUC {auc_te:.3f}, accuracy {acc_te:.3f} (baseline đa số {acc_base:.3f})")
    assert acc_te > acc_base and auc_te > 0.7
    duong = Path(tempfile.mkdtemp()) / "k5_model.joblib"; joblib.dump(cuoi, duong)
    assert np.array_equal(joblib.load(duong).predict(te[so + loai]), cuoi.predict(te[so + loai]))
    print("OK")
