import numpy as np

D = 32
rng = np.random.default_rng(0)
Wq, Wk, Wv, Wo = (rng.normal(0, 1 / np.sqrt(D), (D, D)) for _ in range(4))


def softmax(a):
    e = np.exp(a - a.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def khong_cache(x0, n):
    day, dem = [x0], {"token chiếu": 0, "cặp query-key": 0}
    for _ in range(n):
        X = np.stack(day); t = len(X)
        Q, K, V = X @ Wq, X @ Wk, X @ Wv
        diem = Q @ K.T / np.sqrt(D) + np.triu(np.full((t, t), -np.inf), 1)   # mặt nạ nhân quả
        day.append(np.tanh((softmax(diem) @ V)[-1] @ Wo))
        dem["token chiếu"] += t; dem["cặp query-key"] += t * t
    return np.stack(day), dem


def co_cache(x0, n):
    day, K, V = [x0], np.empty((0, D)), np.empty((0, D))
    dem = {"token chiếu": 0, "cặp query-key": 0}
    for _ in range(n):
        x = day[-1]
        K, V = np.vstack([K, x @ Wk]), np.vstack([V, x @ Wv])
        a = softmax((x @ Wq) @ K.T / np.sqrt(D))
        day.append(np.tanh(a @ V @ Wo))
        dem["token chiếu"] += 1; dem["cặp query-key"] += len(K)
    return np.stack(day), dem


if __name__ == "__main__":
    n, x0 = 64, rng.normal(size=D)
    (a, da), (b, db) = khong_cache(x0, n), co_cache(x0, n)
    print("không cache:", da); print("có cache:   ", db)
    assert np.allclose(a, b)
    assert da == {"token chiếu": n * (n + 1) // 2, "cặp query-key": n * (n + 1) * (2 * n + 1) // 6}
    assert db == {"token chiếu": n, "cặp query-key": n * (n + 1) // 2}
    print("hai cách cho cùng kết quả; số đếm khớp công thức")
    print("OK")
