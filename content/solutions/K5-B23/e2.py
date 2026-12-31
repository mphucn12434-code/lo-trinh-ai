import numpy as np
from sklearn.linear_model import LogisticRegression


def softmax(Z):
    E = np.exp(Z - Z.max(axis=1, keepdims=True)); return E / E.sum(axis=1, keepdims=True)


def loss(W, b, X, Y):
    P = softmax(X @ W + b); return float(-np.mean(np.log(np.clip(P[np.arange(len(X)), Y.argmax(1)], 1e-12, None))))


def grad(W, b, X, Y):
    D = (softmax(X @ W + b) - Y) / len(X); return X.T @ D, D.sum(axis=0)


if __name__ == "__main__":
    rng = np.random.default_rng(35)
    tam = np.array([[0, 0], [3, 0], [1.5, 2.5]])
    X = np.vstack([tam[k] + rng.normal(size=(300, 2)) for k in range(3)]); y = np.repeat([0, 1, 2], 300); Y = np.eye(3)[y]
    W = 0.1 * rng.normal(size=(2, 3)); b = np.zeros(3); gW, gb = grad(W, b, X[:40], Y[:40]); h = 1e-6
    for (i, j) in [(0, 0), (1, 2), (0, 1)]:
        W[i, j] += h; lp = loss(W, b, X[:40], Y[:40]); W[i, j] -= 2 * h; lm = loss(W, b, X[:40], Y[:40]); W[i, j] += h
        assert abs((lp - lm) / (2 * h) - gW[i, j]) < 1e-6
    idx = rng.permutation(900); tr, te = idx[:600], idx[600:]
    W = np.zeros((2, 3)); b = np.zeros(3)
    for _ in range(1000):
        gW, gb = grad(W, b, X[tr], Y[tr]); W -= 0.5 * gW; b -= 0.5 * gb
    acc = np.mean(softmax(X[te] @ W + b).argmax(1) == y[te])
    acc_sk = np.mean(LogisticRegression().fit(X[tr], y[tr]).predict(X[te]) == y[te])
    print(f"softmax tự viết {acc:.3f}, sklearn {acc_sk:.3f}")
    assert acc > 0.85 and abs(acc - acc_sk) < 0.03
    print("OK")
