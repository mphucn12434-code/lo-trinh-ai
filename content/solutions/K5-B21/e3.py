import numpy as np
import pandas as pd

if __name__ == "__main__":
    rng = np.random.default_rng(32)
    quan = rng.choice(["A", "B", "C"], 1200); loai = rng.choice(["chung_cu", "nha_dat"], 1200)
    tuong_tac = {("A", "chung_cu"): 30, ("A", "nha_dat"): 60, ("B", "chung_cu"): 45, ("B", "nha_dat"): 40, ("C", "chung_cu"): 20, ("C", "nha_dat"): 80}
    gia = np.array([tuong_tac[(q, l)] for q, l in zip(quan, loai)]) + rng.normal(0, 3, 1200)
    df = pd.DataFrame({"quan": quan, "loai": loai}); df["cross"] = df["quan"] + "|" + df["loai"]
    Xa = pd.get_dummies(df[["quan", "loai"]], dtype=float).to_numpy(); Xa = np.hstack([Xa, np.ones((1200, 1))])
    cross = pd.get_dummies(df["cross"], dtype=float); Xb = np.hstack([Xa, cross.to_numpy()])
    tr, va = slice(0, 900), slice(900, 1200)
    mse = lambda X: float(np.mean((X[va] @ np.linalg.lstsq(X[tr], gia[tr], rcond=None)[0] - gia[va]) ** 2))
    ma, mb = mse(Xa), mse(Xb)
    th_b = np.linalg.lstsq(Xb[tr], gia[tr], rcond=None)[0][Xa.shape[1]:]
    print(f"MSE không cross {ma:.1f}, có cross {mb:.1f}; cặp được cộng nhiều nhất: {cross.columns[np.argmax(th_b)]}")
    assert mb < ma / 3
    print("OK")
