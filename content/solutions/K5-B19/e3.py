import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix

if __name__ == "__main__":
    rng = np.random.default_rng(29)
    tam = np.array([[0, 0], [2.5, 0], [1.2, 2.0]])
    X = np.vstack([tam[k] + rng.normal(size=(300, 2)) for k in range(3)]); y = np.repeat([0, 1, 2], 300)
    idx = rng.permutation(900); tr, te = idx[:600], idx[600:]
    diem = np.column_stack([LogisticRegression().fit(X[tr], (y[tr] == k).astype(int)).decision_function(X[te]) for k in range(3)])
    du_ovr = diem.argmax(axis=1)
    du_da = LogisticRegression().fit(X[tr], y[tr]).predict(X[te])
    acc_ovr, acc_da = np.mean(du_ovr == y[te]), np.mean(du_da == y[te])
    cm = confusion_matrix(y[te], du_ovr)
    off = cm.copy(); np.fill_diagonal(off, 0); i, j = np.unravel_index(off.argmax(), off.shape)
    print(f"OvR {acc_ovr:.3f}, đa lớp sklearn {acc_da:.3f}; nhầm nhiều nhất: lớp {i} bị đoán thành {j} ({off[i, j]} lần)")
    print(cm)
    assert abs(acc_ovr - acc_da) < 0.03
    print("OK")
