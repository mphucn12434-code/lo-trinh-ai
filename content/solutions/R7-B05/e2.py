import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore")


def luong_tu(W, bit, theo_hang):
    """Lượng tử đối xứng rồi giải lượng tử; mỗi hàng của W là trọng số vào của một nơ-ron."""
    dinh = np.abs(W).max(axis=1, keepdims=True) if theo_hang else np.abs(W).max()
    S = dinh / (2 ** (bit - 1) - 1)
    return np.round(W / S) * S


def suy_luan(X, W1, b1, W2, b2):
    return np.maximum(X @ W1.T + b1, 0) @ W2.T + b2


if __name__ == "__main__":
    X, y = load_digits(return_X_y=True)
    Xtr, Xte, ytr, yte = train_test_split(X / 16, y, test_size=0.4, random_state=0, stratify=y)
    m = MLPClassifier((64,), max_iter=80, random_state=0).fit(Xtr, ytr)
    W1, W2, (b1, b2) = m.coefs_[0].T.copy(), m.coefs_[1].T.copy(), [b.copy() for b in m.intercepts_]
    goc = suy_luan(Xte, W1, b1, W2, b2)

    W1[:4] *= 50; b1[:4] *= 50; W2[:, :4] /= 50          # cùng hàm số, hàng lệch tỉ lệ
    assert np.allclose(goc, suy_luan(Xte, W1, b1, W2, b2))

    acc = lambda z: (z.argmax(1) == yte).mean()
    print(f"float32: {acc(goc):.3f}")
    kq = {}
    for bit in (8, 4):
        for ten, theo_hang in (("per-tensor", False), ("per-channel", True)):
            z = suy_luan(Xte, luong_tu(W1, bit, theo_hang), b1, luong_tu(W2, bit, theo_hang), b2)
            kq[bit, ten] = acc(z); print(f"{bit} bit, {ten}: {kq[bit, ten]:.3f}")
    assert kq[8, "per-channel"] > acc(goc) - 0.01 and kq[8, "per-channel"] >= kq[8, "per-tensor"]
    assert kq[4, "per-channel"] > kq[4, "per-tensor"] + 0.3
    print("OK")
