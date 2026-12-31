import numpy as np


def relu(z): return np.maximum(0, z)
def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def tanh(z): return np.tanh(z)
def softmax(z):
    e = np.exp(z - z.max(axis=1, keepdims=True)); return e / e.sum(axis=1, keepdims=True)


def forward(X, lop):
    A = X
    for W, b, f in lop:
        A = f(A @ W + b)
    return A


if __name__ == "__main__":
    s = softmax(np.array([[1000.0, 0.0, -1000.0], [1.0, 2.0, 3.0]]))
    assert np.allclose(s.sum(axis=1), 1) and np.all(np.isfinite(s)) and s[0, 0] > 0.999
    assert relu(np.array([-2.0, 0.0, 3.0])).tolist() == [0, 0, 3] and abs(sigmoid(np.array([0.0]))[0] - 0.5) < 1e-12
    W1 = np.array([[1.0, -1.0], [0.0, 2.0]]); b1 = np.array([0.0, -1.0]); W2 = np.array([[1.0], [1.0]]); b2 = np.array([-0.5])
    mang = [(W1, b1, relu), (W2, b2, sigmoid)]
    out = forward(np.array([[1.0, 1.0]]), mang)
    assert abs(out[0, 0] - sigmoid(np.array([0.5]))[0]) < 1e-12 and round(float(out[0, 0]), 3) == 0.622
    X = np.random.default_rng(0).normal(size=(100, 2))
    assert forward(X, mang).shape == (100, 1)
    print("OK")
