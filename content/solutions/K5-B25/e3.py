import tempfile
from pathlib import Path
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

if __name__ == "__main__":
    rng = np.random.default_rng(39)
    X = rng.normal(size=(2000, 2)) * np.array([1, 500]) + np.array([0, 3000]); y = ((X[:, 0] + (X[:, 1] - 3000) / 500) > 0).astype(int)
    Xtr, ytr, Xte, yte = X[:1500], y[:1500], X[1500:], y[1500:]
    sc = StandardScaler().fit(Xtr); m = LogisticRegression().fit(sc.transform(Xtr), ytr)
    acc = lambda Z: float(np.mean(m.predict(Z) == yte))
    Xte_lech = Xte + np.array([2, 1000])      # dữ liệu suy luận có phân phối khác
    yte_lech = ((Xte_lech[:, 0] + (Xte_lech[:, 1] - 3000) / 500) > 0).astype(int)
    a = acc(Xte); b = float(np.mean(m.predict(StandardScaler().fit_transform(Xte_lech)) == yte_lech)); c = float(np.mean(m.predict(sc.transform(Xte_lech)) == yte_lech))
    print(f"quên chuẩn hoá {a:.3f} | fit lại scaler trên dữ liệu suy luận {b:.3f} | dùng scaler đã lưu {c:.3f}")
    assert c > a and c > b and c > 0.95
    pipe = Pipeline([("scaler", StandardScaler()), ("lr", LogisticRegression())]).fit(Xtr, ytr)
    duong = Path(tempfile.mkdtemp()) / "mo_hinh.joblib"; joblib.dump(pipe, duong)
    nap = joblib.load(duong)
    assert np.array_equal(nap.predict(Xte_lech), pipe.predict(Xte_lech)) and abs(np.mean(nap.predict(Xte_lech) == yte_lech) - c) < 1e-9
    print("OK")
