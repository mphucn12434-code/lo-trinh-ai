import numpy as np


def chon_bac(x, y, cac_bac, so_lan, rng):
    tong = {bac: 0.0 for bac in cac_bac}
    nua = x.size // 2
    for _ in range(so_lan):
        chi_so = rng.permutation(x.size)
        hl, kt = chi_so[:nua], chi_so[nua:]
        for bac in cac_bac:
            he_so = np.polyfit(x[hl], y[hl], bac)
            tong[bac] += np.mean((y[kt] - np.polyval(he_so, x[kt])) ** 2)
    mse = {bac: t / so_lan for bac, t in tong.items()}
    return min(mse, key=mse.get), mse


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    x = np.linspace(-4, 4, 30)
    y = 2 - 3 * x + 0.5 * x ** 2 + rng.normal(0, 1.5, x.size)
    bac, mse = chon_bac(x, y, range(1, 7), 100, rng)
    for b, m in mse.items():
        print(f"bậc {b}: MSE kiểm tra trung bình {m:.2f}")
    assert bac == 2
    assert mse[1] > 2 * mse[2]
    assert mse[6] > mse[2]
    assert 1.5 < mse[2] < 4.0
    print("OK")
