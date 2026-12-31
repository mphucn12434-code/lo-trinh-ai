import numpy as np

THETA_SAO = np.array([1.0, 1.0]) / np.sqrt(2)


def sinh(rng, n, gamma):
    X = rng.random((n * 4, 2)) * 2 - 1
    X = X[np.abs(X @ THETA_SAO) >= gamma][:n]
    return X, np.where(X @ THETA_SAO > 0, 1, -1)


def dem_cap_nhat(X, y, T=10000):
    th = np.zeros(2); cn = 0
    for _ in range(T):
        sai = False
        for xi, yi in zip(X, y):
            if yi * (th @ xi) <= 0:
                th = th + yi * xi; cn += 1; sai = True
        if not sai:
            return cn
    raise RuntimeError("không hội tụ")


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    ket_qua = {}
    for gamma in (0.3, 0.05):
        X, y = sinh(rng, 80, gamma)
        R = np.linalg.norm(X, axis=1).max()
        le = np.min(y * (X @ THETA_SAO))
        can = (R / le) ** 2
        lon_nhat = max(dem_cap_nhat(X[p], y[p]) for p in (rng.permutation(len(X)) for _ in range(20)))
        print(f"γ≈{le:.3f}, R={R:.2f}, cận (R/γ)²={can:.0f}, cập nhật nhiều nhất {lon_nhat}")
        assert lon_nhat <= can
        ket_qua[gamma] = lon_nhat
    assert ket_qua[0.05] > ket_qua[0.3]
    print("OK")
