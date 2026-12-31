import numpy as np
from sklearn.linear_model import LogisticRegression

if __name__ == "__main__":
    rng = np.random.default_rng(26)
    X = rng.normal(size=(500, 2)); y = (X[:, 0] + X[:, 1] + 0.5 * rng.normal(size=500) > 0).astype(int)
    n_lon = np.linalg.norm(LogisticRegression(C=1e6).fit(X, y).coef_); n_nho = np.linalg.norm(LogisticRegression(C=0.01).fit(X, y).coef_)
    assert n_nho < n_lon
    y_tach = (X[:, 0] + X[:, 1] > 0).astype(int)
    norms = [np.linalg.norm(LogisticRegression(C=c, max_iter=5000).fit(X, y_tach).coef_) for c in (1, 100, 10000)]
    assert norms[0] < norms[1] < norms[2], norms
    m = LogisticRegression(C=1.0).fit(X, y)
    p_tay = 1 / (1 + np.exp(-(X @ m.coef_[0] + m.intercept_[0])))
    assert np.allclose(p_tay, m.predict_proba(X)[:, 1], atol=1e-9)
    print(f"norm: C lớn {n_lon:.2f}, C nhỏ {n_nho:.2f}; dữ liệu tách được: {[round(n, 1) for n in norms]}")
    print("OK")
