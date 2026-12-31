import time
import numpy as np

N = 5; DICH = (0, 4); HO = (1, 3); GAMMA = 0.95
HUONG = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}
BEN = {"len": ("trai", "phai"), "xuong": ("trai", "phai"), "trai": ("len", "xuong"), "phai": ("len", "xuong")}
S = [(r, c) for r in range(N) for c in range(N)]; ID = {s: i for i, s in enumerate(S)}


def buoc(s, a):
    r, c = s; dr, dc = HUONG[a]; r2, c2 = r + dr, c + dc
    return (r2, c2) if 0 <= r2 < N and 0 <= c2 < N else s


def chuyen(s, a):
    return [(0.8, buoc(s, a)), (0.1, buoc(s, BEN[a][0])), (0.1, buoc(s, BEN[a][1]))]


def thuong(s2):
    return 10.0 if s2 == DICH else -10.0 if s2 == HO else -0.1


def q(V, s, a):
    return sum(p * (thuong(s2) + GAMMA * V[ID[s2]]) for p, s2 in chuyen(s, a))


def value_iteration(eps=1e-8):
    V = np.zeros(len(S)); vong = 0
    while True:
        V2 = np.array([0.0 if s in (DICH, HO) else max(q(V, s, a) for a in HUONG) for s in S]); vong += 1
        if np.abs(V2 - V).max() < eps:
            return V2, vong
        V = V2


def policy_evaluation(pi):
    T = np.zeros((len(S), len(S))); R = np.zeros(len(S))
    for s in S:
        i = ID[s]
        if s in (DICH, HO):
            T[i, i] = 1; continue
        for p, s2 in chuyen(s, pi[s]):
            T[i, ID[s2]] += p; R[i] += p * thuong(s2)
    return np.linalg.solve(np.eye(len(S)) - GAMMA * T, R)


def policy_iteration():
    pi = {s: "len" for s in S}; vong = 0
    while True:
        V = policy_evaluation(pi); vong += 1
        pi2 = {s: (pi[s] if s in (DICH, HO) else max(HUONG, key=lambda a: q(V, s, a))) for s in S}
        if pi2 == pi:
            return V, pi, vong
        pi = pi2


if __name__ == "__main__":
    t = time.perf_counter(); Vvi, vong_vi = value_iteration(); t_vi = time.perf_counter() - t
    t = time.perf_counter(); Vpi, pi, vong_pi = policy_iteration(); t_pi = time.perf_counter() - t
    print(f"value iteration: {vong_vi} vòng, {t_vi:.3f}s | policy iteration: {vong_pi} vòng, {t_pi:.3f}s | sai khác V {np.abs(Vvi - Vpi).max():.2e}")
    assert np.abs(Vvi - Vpi).max() < 1e-4 and vong_pi < vong_vi
    print("OK")
