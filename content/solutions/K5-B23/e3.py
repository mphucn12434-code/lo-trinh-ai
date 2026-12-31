import warnings
import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore", category=ConvergenceWarning)


def xoan_oc(rng, n_moi_lop=300):
    X, y = [], []
    for k in range(3):
        t = np.linspace(0.2, 1, n_moi_lop); goc = 4 * t + 2 * np.pi * k / 3 + 0.15 * rng.normal(size=n_moi_lop)
        X.append(np.column_stack([t * np.cos(goc), t * np.sin(goc)]) * np.array([1, 50])); y += [k] * n_moi_lop
    return np.vstack(X), np.array(y)


if __name__ == "__main__":
    rng = np.random.default_rng(36)
    X, y = xoan_oc(rng); idx = rng.permutation(len(X)); tr, te = idx[:600], idx[600:]
    kq = {}
    for chuan in (False, True):
        for hl in ((8,), (32,), (32, 32)):
            for alpha in (1e-4, 1e-1):
                mlp = MLPClassifier(hidden_layer_sizes=hl, alpha=alpha, max_iter=2000, random_state=0)
                m = make_pipeline(StandardScaler(), mlp) if chuan else mlp
                kq[(chuan, hl, alpha)] = float(np.mean(m.fit(X[tr], y[tr]).predict(X[te]) == y[te]))
    tot = max(kq, key=kq.get)
    for k, v in sorted(kq.items(), key=lambda kv: -kv[1])[:5]:
        print(k, round(v, 3))
    tuyen_tinh = np.mean(LogisticRegression(max_iter=2000).fit(X[tr], y[tr]).predict(X[te]) == y[te])
    print(f"tốt nhất {tot}: {kq[tot]:.3f}; tuyến tính {tuyen_tinh:.3f} (biên giữa các lớp cong nên siêu phẳng không tách được)")
    assert kq[tot] > 0.9 and kq[tot] > tuyen_tinh + 0.2
    print("OK")
