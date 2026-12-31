import numpy as np
from sklearn.metrics.pairwise import cosine_similarity as sk_cos


def cosine_similarity(A, B):
    An = A / np.linalg.norm(A, axis=1, keepdims=True); Bn = B / np.linalg.norm(B, axis=1, keepdims=True)
    return An @ Bn.T


def lang_gieng(ten, E, ten_muc, k=3):
    i = ten_muc.index(ten); s = cosine_similarity(E[i:i + 1], E)[0]; s[i] = -np.inf
    return [ten_muc[j] for j in np.argsort(-s)[:k]]


if __name__ == "__main__":
    ten = ["Giải tích", "Đại số tuyến tính", "Xác suất", "Nhập môn lập trình", "Cấu trúc dữ liệu", "Vật lý 1", "Cơ học", "Học máy"]
    E = np.array([[0.9, 0.1, 0.2], [0.95, 0.15, 0.1], [0.8, 0.3, 0.1], [0.1, 0.9, 0.0], [0.2, 0.95, 0.05], [0.4, 0.1, 0.9], [0.3, 0.05, 0.95], [0.6, 0.7, 0.1]], dtype=float)
    lg = lang_gieng("Giải tích", E, ten)
    assert "Đại số tuyến tính" in lg and "Vật lý 1" not in lg, lg
    E2 = E.copy(); E2[0] *= 10
    assert lang_gieng("Giải tích", E2, ten) == lg
    assert np.allclose(cosine_similarity(E, E), sk_cos(E), atol=1e-9)
    print("láng giềng của Giải tích:", lg)
    print("OK")
