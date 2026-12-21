import numpy as np


def k_fold_mse(x, y, bac, k, rng):
    phan = np.array_split(rng.permutation(x.size), k)
    mse = []
    for i in range(k):
        kt = phan[i]
        hl = np.concatenate([phan[j] for j in range(k) if j != i])
        he_so = np.polyfit(x[hl], y[hl], bac)
        mse.append(np.mean((y[kt] - np.polyval(he_so, x[kt])) ** 2))
    return float(np.mean(mse))


if __name__ == "__main__":
    rng = np.random.default_rng(2050)
    nam = np.arange(1961, 2021)
    x = (nam - 1990).astype(float)
    nhiet = 14 + 0.02 * x + rng.normal(0, 0.15, x.size)

    phan = np.array_split(rng.permutation(x.size), 5)
    assert sorted(np.concatenate(phan).tolist()) == list(range(60))      # phủ hết, không trùng

    mse = {bac: np.mean([k_fold_mse(x, nhiet, bac, 5, rng) for _ in range(20)]) for bac in (1, 2, 5)}
    for bac, m in mse.items():
        print(f"bậc {bac}: MSE 5-fold {m:.4f}")
    assert mse[5] > mse[1]
    assert mse[1] < 1.15 * min(mse.values())

    du_doan = {bac: float(np.polyval(np.polyfit(x, nhiet, bac), 60.0)) for bac in (1, 5)}
    dung = 14 + 0.02 * 60
    print(f"dự đoán 2050: bậc 1 {du_doan[1]:.2f}, bậc 5 {du_doan[5]:.2f}, quy luật sinh dữ liệu {dung:.2f}")
    assert abs(du_doan[1] - dung) < 0.3
    assert abs(du_doan[5] - dung) > abs(du_doan[1] - dung)
    print("OK")
