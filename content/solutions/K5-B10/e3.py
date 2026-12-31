import numpy as np


def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def huan_luyen(X, y, eta=0.5, buoc=2000):
    th = np.zeros(X.shape[1]); th0 = 0.0
    for _ in range(buoc):
        d = sigmoid(X @ th + th0) - y
        th -= eta * X.T @ d / len(X); th0 -= eta * d.mean()
    return th, th0


def sinh(rng, n):
    y = (rng.random(n) < 0.1).astype(float)
    X = rng.normal(size=(n, 2)) + y[:, None] * np.array([2.5, 1.5])
    return X, y


if __name__ == "__main__":
    rng = np.random.default_rng(15)
    Xtr, ytr = sinh(rng, 3000); Xte, yte = sinh(rng, 1000)
    th, th0 = huan_luyen(Xtr, ytr)
    p = sigmoid(Xte @ th + th0)
    bang = {}
    for nguong in (0.5, 0.3, 0.1):
        du = p >= nguong
        tp = int(np.sum(du & (yte == 1))); fp = int(np.sum(du & (yte == 0))); fn = int(np.sum(~du & (yte == 1)))
        bang[nguong] = (tp / max(tp + fp, 1), tp / max(tp + fn, 1), fp)
        print(f"ngưỡng {nguong}: precision {bang[nguong][0]:.2f}, recall {bang[nguong][1]:.2f}, gắn nhầm {fp}")
    assert bang[0.1][1] >= bang[0.3][1] >= bang[0.5][1]
    dat = [n for n in (0.5, 0.3, 0.1) if bang[n][1] >= 0.9]
    print("ngưỡng đạt recall ≥ 0,9:", dat, "| gắn nhầm ở ngưỡng cao nhất đạt:", bang[dat[0]][2] if dat else "không có")
    assert dat
    print("OK")
