import numpy as np


def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def nll(th, th0, X, y, lam):
    z = X @ th + th0
    p = np.clip(sigmoid(z), 1e-12, 1 - 1e-12)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)) + lam * th @ th)


def grad(th, th0, X, y, lam):
    d = sigmoid(X @ th + th0) - y
    return X.T @ d / len(X) + 2 * lam * th, float(d.mean())


def kiem_gradient(X, y, lam, rng):
    th = rng.normal(size=2); th0 = rng.normal(); h = 1e-6
    g_th, g_th0 = grad(th, th0, X, y, lam)
    for j in range(2):
        e = np.zeros(2); e[j] = h
        so = (nll(th + e, th0, X, y, lam) - nll(th - e, th0, X, y, lam)) / (2 * h)
        assert abs(so - g_th[j]) / max(abs(so), 1e-8) < 1e-5
    so0 = (nll(th, th0 + h, X, y, lam) - nll(th, th0 - h, X, y, lam)) / (2 * h)
    assert abs(so0 - g_th0) / max(abs(so0), 1e-8) < 1e-5


def huan_luyen(X, y, lam, eta=0.5, buoc=2000):
    th = np.zeros(2); th0 = 0.0
    for _ in range(buoc):
        g, g0 = grad(th, th0, X, y, lam); th -= eta * g; th0 -= eta * g0
    return th, th0


if __name__ == "__main__":
    rng = np.random.default_rng(13)
    X = rng.normal(size=(400, 2)); y = (X[:, 0] + 0.5 * X[:, 1] + 0.3 * rng.normal(size=400) > 0).astype(float)
    kiem_gradient(X[:50], y[:50], 0.1, rng)
    Xtr, ytr, Xva, yva = X[:300], y[:300], X[300:], y[300:]
    chuan = {}
    for lam in (0.0, 0.1):
        th, th0 = huan_luyen(Xtr, ytr, lam)
        acc = np.mean((sigmoid(Xva @ th + th0) > 0.5) == yva)
        chuan[lam] = np.linalg.norm(th)
        print(f"λ={lam}: ‖θ‖={chuan[lam]:.3f}, độ chính xác validation {acc:.3f}")
        assert acc > 0.85
    assert chuan[0.1] < chuan[0.0]
    print("OK")
