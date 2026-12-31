import numpy as np


def huan_luyen(X, y, learning_rate, batch_size, epochs, seed=0):
    rng = np.random.default_rng(seed); Xb = np.hstack([X, np.ones((len(X), 1))]); th = np.zeros(Xb.shape[1]); ls = []
    for _ in range(epochs):
        idx = rng.permutation(len(X))
        for i in range(0, len(X), batch_size):
            b = idx[i:i + batch_size]
            th -= learning_rate * 2 * Xb[b].T @ (Xb[b] @ th - y[b]) / len(b)
        ls.append(float(np.mean((Xb @ th - y) ** 2)))
    return ls


if __name__ == "__main__":
    rng = np.random.default_rng(24)
    X = rng.normal(size=(1000, 3)) * np.array([1, 3, 0.5]); y = X @ np.array([2, -1, 4]) + 5 + 0.5 * rng.normal(size=1000)
    a = huan_luyen(X, y, 0.01, 32, 30); b = huan_luyen(X, y, 0.3, 32, 30); c = huan_luyen(X, y, 0.01, 1000, 30)
    print(f"lr0.01/b32: {a[-1]:.3f} | lr0.3/b32: {b[-1] if np.isfinite(b[-1]) else 'inf'} | lr0.01/b1000: {c[-1]:.3f}")
    assert a[-1] < 0.4
    assert (not np.isfinite(b[-1])) or b[-1] > a[-1]
    assert c[-1] > a[-1]
    print("OK")
