import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def logloss(th, X, y):
    p = np.clip(sigmoid(X @ th), 1e-12, 1 - 1e-12); return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def gd(Xtr, ytr, Xva, yva, buoc=10000, eta=0.5, dung_som=True, kien_nhan=5):
    th = np.zeros(Xtr.shape[1]); tot = (np.inf, th.copy()); xau = 0
    for t in range(1, buoc + 1):
        th -= eta * Xtr.T @ (sigmoid(Xtr @ th) - ytr) / len(Xtr)
        if t % 50 == 0:
            l = logloss(th, Xva, yva)
            if l < tot[0] - 1e-6:
                tot = (l, th.copy()); xau = 0
            else:
                xau += 1
                if dung_som and xau >= kien_nhan:
                    return tot[1], t
    return (tot[1] if dung_som else th), buoc


if __name__ == "__main__":
    rng = np.random.default_rng(27)
    X = np.hstack([rng.normal(size=(600, 2)), np.ones((600, 1))]); y = (X[:, 0] + X[:, 1] > 0).astype(float)
    Xtr, ytr = X[:300], y[:300]; Xva, yva = X[300:], y[300:].copy()
    lat = rng.random(300) < 0.05; yva[lat] = 1 - yva[lat]
    th_ds, t_ds = gd(Xtr, ytr, Xva, yva); th_full, _ = gd(Xtr, ytr, Xva, yva, dung_som=False)
    print(f"dừng sớm tại bước {t_ds}: ‖θ‖={np.linalg.norm(th_ds):.2f}, logloss va {logloss(th_ds, Xva, yva):.3f} | đủ bước: ‖θ‖={np.linalg.norm(th_full):.2f}, logloss va {logloss(th_full, Xva, yva):.3f}")
    assert np.linalg.norm(th_ds) < np.linalg.norm(th_full) and logloss(th_ds, Xva, yva) <= logloss(th_full, Xva, yva) + 1e-9
    print("OK")
