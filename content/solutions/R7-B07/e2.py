import time
import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore")


def do(du_doan, X, y, lo, vong=3, lam_nong=5):
    cac_lo = [X[i:i + lo] for i in range(0, len(X) - lo + 1, lo)]
    for x in cac_lo[:lam_nong]:
        du_doan(x)
    t = []
    for x in cac_lo * vong:
        t0 = time.perf_counter(); du_doan(x); t.append(time.perf_counter() - t0)
    p50, p95 = np.percentile(t, [50, 95]) * 1e6
    return {"lô": lo, "độ chính xác": (du_doan(X) == y).mean(), "p50 µs": p50, "p95 µs": p95, "mẫu/giây": lo * len(t) / sum(t)}


def bang(hang):
    cot = list(hang[0])
    dong = ["| " + " | ".join(cot) + " |", "|" + "---|" * len(cot)]
    for h in hang:
        dong.append("| " + " | ".join(f"{v:.3f}" if c == "độ chính xác" else (f"{v:.0f}" if isinstance(v, float) else str(v)) for c, v in h.items()) + " |")
    return "\n".join(dong)


def bootstrap(dung_a, dung_b, lan=2000, seed=0):
    rng = np.random.default_rng(seed)
    hieu = dung_b.astype(float) - dung_a.astype(float)
    mau = hieu[rng.integers(0, len(hieu), (lan, len(hieu)))].mean(1)
    return np.percentile(mau, [2.5, 97.5])


def tao_du_doan(W1, b1, W2, b2):
    return lambda X: (np.maximum(X @ W1 + b1, 0) @ W2 + b2).argmax(1)


if __name__ == "__main__":
    X, y = load_digits(return_X_y=True)
    Xtr, Xte, ytr, yte = train_test_split((X / 16).astype("float32"), y, test_size=0.4, random_state=0, stratify=y)
    m = MLPClassifier((128,), max_iter=60, random_state=0).fit(Xtr, ytr)
    (W1, W2), (b1, b2) = m.coefs_, m.intercepts_
    int8 = lambda W: np.round(W / (np.abs(W).max(0) / 127)) * (np.abs(W).max(0) / 127)
    ban = {"gốc": tao_du_doan(W1, b1, W2, b2), "int8 mô phỏng": tao_du_doan(int8(W1), b1, int8(W2), b2)}

    hang = [{"bản": ten, **do(f, Xte, yte, lo)} for ten, f in ban.items() for lo in (1, 64)]
    print(bang(hang))
    thap, cao = bootstrap(ban["gốc"](Xte) == yte, ban["int8 mô phỏng"](Xte) == yte)
    print(f"chênh lệch độ chính xác, khoảng tin cậy 95%: [{thap:+.4f}, {cao:+.4f}]:", "chưa thấy khác biệt" if thap <= 0 <= cao else "có khác biệt")
    assert hang[1]["mẫu/giây"] > hang[0]["mẫu/giây"] and thap > -0.01 and all(h["p95 µs"] >= h["p50 µs"] for h in hang)
    print("OK")
