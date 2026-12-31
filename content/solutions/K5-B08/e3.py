import numpy as np


def sinh(rng, n):
    X = np.column_stack([rng.random(n * 3), rng.random(n * 3) * 1000])
    Z = (X - X.mean(axis=0)) / X.std(axis=0)
    gia_tri = Z[:, 0] + Z[:, 1]
    giu = np.abs(gia_tri) > 0.3
    X, gia_tri = X[giu][:n], gia_tri[giu][:n]
    return X, np.where(gia_tri > 0, 1, -1)


def dem(X, y, T=5000):
    Xb = np.hstack([X, np.ones((len(X), 1))]); w = np.zeros(3); cn = 0
    for _ in range(T):
        sai = False
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi; cn += 1; sai = True
        if not sai:
            return cn
    return cn


if __name__ == "__main__":
    rng = np.random.default_rng(12)
    tho, chuan = [], []
    for _ in range(10):
        X, y = sinh(rng, 80)
        tho.append(dem(X, y))
        chuan.append(dem((X - X.mean(axis=0)) / X.std(axis=0), y))
    print(f"trung vị số cập nhật: thô {np.median(tho):.0f}, chuẩn hoá {np.median(chuan):.0f}")
    assert np.median(chuan) < np.median(tho)
    print("OK")
