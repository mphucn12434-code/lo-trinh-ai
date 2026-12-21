import warnings

import numpy as np


def r2(y, y_du_doan):
    return 1 - np.sum((y - y_du_doan) ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    x = np.linspace(-4, 4, 30)
    y = 2 - 3 * x + 0.5 * x ** 2 + rng.normal(0, 1.5, x.size)
    chi_so = rng.permutation(x.size)
    huan_luyen, kiem_tra = chi_so[:15], chi_so[15:]

    bang = {}
    for bac in (1, 2, 4, 8, 12):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")              # polyfit cảnh báo khi bậc cao so với số điểm
            he_so = np.polyfit(x[huan_luyen], y[huan_luyen], bac)
        bang[bac] = (r2(y[huan_luyen], np.polyval(he_so, x[huan_luyen])), r2(y[kiem_tra], np.polyval(he_so, x[kiem_tra])))
        print(f"bậc {bac:>2}: R² huấn luyện {bang[bac][0]:7.4f}, R² kiểm tra {bang[bac][1]:9.4f}")

    hl = [bang[b][0] for b in (1, 2, 4, 8, 12)]
    assert all(a <= b + 1e-9 for a, b in zip(hl, hl[1:]))          # không giảm theo bậc
    assert max(bang, key=lambda b: bang[b][1]) == 2                  # tập kiểm tra chọn bậc 2
    assert bang[12][0] > 0.99 and bang[12][1] < bang[2][1] - 0.2     # bậc 12 overfit
    print("OK")
