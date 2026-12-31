import numpy as np

N = 5; DICH = (0, 4); HO = (1, 3); GAMMA = 0.95
HUONG = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}
BEN = {"len": ("trai", "phai"), "xuong": ("trai", "phai"), "trai": ("len", "xuong"), "phai": ("len", "xuong")}


def buoc(s, a):
    r, c = s; dr, dc = HUONG[a]; r2, c2 = r + dr, c + dc
    return (r2, c2) if 0 <= r2 < N and 0 <= c2 < N else s


def chuyen(s, a):
    return [(0.8, buoc(s, a)), (0.1, buoc(s, BEN[a][0])), (0.1, buoc(s, BEN[a][1]))]


def thuong(s2):
    return 10.0 if s2 == DICH else -10.0 if s2 == HO else -0.1


def value_iteration(eps=1e-6):
    V = np.zeros((N, N)); vong = 0
    while True:
        V_moi = V.copy()
        for r in range(N):
            for c in range(N):
                if (r, c) in (DICH, HO):
                    continue
                V_moi[r, c] = max(sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen((r, c), a)) for a in HUONG)
        vong += 1
        if np.abs(V_moi - V).max() < eps:
            return V_moi, vong
        V = V_moi


def chinh_sach(V):
    pi = {}
    for r in range(N):
        for c in range(N):
            if (r, c) not in (DICH, HO):
                pi[(r, c)] = max(HUONG, key=lambda a: sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen((r, c), a)))
    return pi


if __name__ == "__main__":
    V, vong = value_iteration(); pi = chinh_sach(V)
    print(np.round(V, 2)); print("vòng lặp:", vong)
    assert V[DICH] == 0 and V[0, 3] > V[0, 2] > V[0, 1] and pi[(0, 3)] == "phai" and vong < 1000
    print("OK")
