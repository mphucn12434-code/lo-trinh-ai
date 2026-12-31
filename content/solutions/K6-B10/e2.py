import numpy as np

P = np.array([0.3, 0.5, 0.65, 0.4, 0.2]); TOT = int(P.argmax())


def chay(chien_luoc, rng, T=5000, eps=0.1):
    n = np.zeros(5); Q = np.zeros(5); chon = np.zeros(T, dtype=int); thuong = np.zeros(T)
    for t in range(T):
        if chien_luoc == "ucb" and t < 5:
            a = t
        elif chien_luoc == "ucb":
            a = int(np.argmax(Q + np.sqrt(2 * np.log(t + 1) / n)))
        elif chien_luoc == "eps" and rng.random() < eps:
            a = int(rng.integers(5))
        else:
            a = int(np.argmax(Q))
        r = float(rng.random() < P[a]); n[a] += 1; Q[a] += (r - Q[a]) / n[a]; chon[t] = a; thuong[t] = r
    return chon, thuong


if __name__ == "__main__":
    rng = np.random.default_rng(16); kq = {}
    for cl in ("tham_lam", "eps", "ucb"):
        tong, ti_le = [], []
        for _ in range(50):
            chon, thuong = chay(cl, rng); tong.append(thuong.sum()); ti_le.append(np.mean(chon[-1000:] == TOT))
        kq[cl] = (np.mean(tong), np.mean(ti_le))
        print(f"{cl}: thưởng {kq[cl][0]:.0f}, tỉ lệ chọn tay tốt ở cuối {kq[cl][1]:.2f}")
    assert kq["eps"][0] > kq["tham_lam"][0] and kq["ucb"][0] > kq["tham_lam"][0] and kq["ucb"][1] > 0.9
    print("OK")
