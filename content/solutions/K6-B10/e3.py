import numpy as np

N = 5; DICH = (0, 4); HO = (1, 3); GAMMA = 0.95
HUONG = ["len", "xuong", "trai", "phai"]; DELTA = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}
BEN = {"len": ("trai", "phai"), "xuong": ("trai", "phai"), "trai": ("len", "xuong"), "phai": ("len", "xuong")}


def buoc(s, a):
    r, c = s; dr, dc = DELTA[a]; r2, c2 = r + dr, c + dc
    return (r2, c2) if 0 <= r2 < N and 0 <= c2 < N else s


def chuyen(s, a):
    return [(0.8, buoc(s, a)), (0.1, buoc(s, BEN[a][0])), (0.1, buoc(s, BEN[a][1]))]


def thuong(s2):
    return 10.0 if s2 == DICH else -10.0 if s2 == HO else -0.1


def step(s, a, rng):
    ps, ss = zip(*chuyen(s, a)); s2 = ss[rng.choice(3, p=ps)]; return s2, thuong(s2), s2 in (DICH, HO)


def value_iteration():
    V = np.zeros((N, N))
    for _ in range(500):
        V2 = V.copy()
        for r in range(N):
            for c in range(N):
                if (r, c) not in (DICH, HO):
                    V2[r, c] = max(sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen((r, c), a)) for a in HUONG)
        V = V2
    return {s: max(HUONG, key=lambda a: sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen(s, a))) for s in [(r, c) for r in range(N) for c in range(N)] if s not in (DICH, HO)}


if __name__ == "__main__":
    rng = np.random.default_rng(17); Q = np.zeros((N, N, 4)); tong = []
    for ep in range(3000):
        eps = max(0.05, 1 - ep / 1500); s = (4, 0); r_tong = 0
        for _ in range(100):
            a = int(rng.integers(4)) if rng.random() < eps else int(np.argmax(Q[s]))
            s2, r, het = step(s, HUONG[a], rng)
            muc_tieu = r + (0 if het else GAMMA * Q[s2].max()); Q[s][a] += 0.1 * (muc_tieu - Q[s][a]); s = s2; r_tong += r
            if het:
                break
        tong.append(r_tong)
    toi_uu = value_iteration(); hoc = {s: HUONG[int(np.argmax(Q[s]))] for s in toi_uu}
    khop = np.mean([hoc[s] == toi_uu[s] for s in toi_uu])
    print(f"khớp chính sách tối ưu {khop:.2f}; thưởng 200 tập đầu {np.mean(tong[:200]):.2f}, 200 tập cuối {np.mean(tong[-200:]):.2f}")
    assert khop >= 0.7 and np.mean(tong[-200:]) > np.mean(tong[:200])
    print("OK")
