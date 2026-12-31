import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(37)
    n_sv, n_mon, d = 40, 12, 3
    nang_luc = rng.normal(size=(n_sv, 2)); nhom_mon = np.array([0] * 6 + [1] * 6)
    diem_that = 6 + 1.5 * nang_luc[:, nhom_mon] + 0.3 * rng.normal(size=(n_sv, n_mon))
    biet = rng.random((n_sv, n_mon)) < 0.6
    cap = np.argwhere(biet); rng.shuffle(cap); n_va = len(cap) // 10; va, tr = cap[:n_va], cap[n_va:]
    U = 0.1 * rng.normal(size=(n_sv, d)); V = 0.1 * rng.normal(size=(n_mon, d)); b = diem_that[tuple(tr.T)].mean(); lam, eta = 0.02, 0.02
    for _ in range(60):
        for i, j in tr[rng.permutation(len(tr))]:
            e = U[i] @ V[j] + b - diem_that[i, j]
            U[i] -= eta * (e * V[j] + lam * U[i]); V[j] -= eta * (e * U[i] + lam * V[j])
    du = U @ V.T + b
    mse_va = np.mean((du[tuple(va.T)] - diem_that[tuple(va.T)]) ** 2); mse_tb = np.mean((b - diem_that[tuple(va.T)]) ** 2)
    Vn = V / np.linalg.norm(V, axis=1, keepdims=True); C = Vn @ Vn.T
    trong = np.mean([C[i, j] for i in range(12) for j in range(12) if i != j and nhom_mon[i] == nhom_mon[j]])
    giua = np.mean([C[i, j] for i in range(12) for j in range(12) if nhom_mon[i] != nhom_mon[j]])
    print(f"MSE ô ẩn: embedding {mse_va:.3f}, trung bình {mse_tb:.3f}; cosine trong nhóm {trong:.2f}, giữa nhóm {giua:.2f}")
    assert mse_va < mse_tb / 2 and trong > giua + 0.3
    print("OK")
