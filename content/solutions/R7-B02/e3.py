import time
import numpy as np
from sklearn.datasets import make_friedman1
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def do_ms(mo_hinh, X, lan=30):
    t = []
    for _ in range(lan + 5):
        t0 = time.perf_counter(); mo_hinh.predict(X); t.append((time.perf_counter() - t0) * 1000)
    return float(np.median(t[5:]))            # bỏ 5 lần làm nóng


if __name__ == "__main__":
    X, y = make_friedman1(n_samples=4000, noise=1.0, random_state=0)
    Xtr, Xcon, ytr, ycon = train_test_split(X, y, test_size=0.5, random_state=0)
    Xva, Xte, yva, yte = train_test_split(Xcon, ycon, test_size=0.5, random_state=0)
    tham_so = dict(learning_rate=0.1, max_depth=3, random_state=0)
    lon = GradientBoostingRegressor(n_estimators=600, **tham_so).fit(Xtr, ytr)
    mae = np.array([mean_absolute_error(yva, p) for p in lon.staged_predict(Xva)])
    tot = int(mae.argmin()) + 1
    nho_n = int(np.argmax(mae <= 1.02 * mae.min())) + 1
    print(f"tốt nhất trên validation: {tot} cây, MAE {mae.min():.3f}; đủ tốt (trong 2%): {nho_n} cây")

    ban_tot = GradientBoostingRegressor(n_estimators=tot, **tham_so).fit(Xtr, ytr)
    ban_nho = GradientBoostingRegressor(n_estimators=nho_n, **tham_so).fit(Xtr, ytr)
    print("| bản | số cây | MAE test | ms cho 1000 dòng |\n|---|---|---|---|")
    kq = {}
    for ten, m in (("tốt nhất", ban_tot), ("gọn", ban_nho)):
        kq[ten] = mean_absolute_error(yte, m.predict(Xte))
        print(f"| {ten} | {m.n_estimators_} | {kq[ten]:.3f} | {do_ms(m, Xte):.2f} |")
    assert nho_n < tot and kq["gọn"] < 1.05 * kq["tốt nhất"]
    print("OK")
