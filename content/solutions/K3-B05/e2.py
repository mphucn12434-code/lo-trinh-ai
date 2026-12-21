import math
import random

HUONG = [(1, 0), (-1, 0), (0, 1), (0, -1)]      # đông, tây, bắc, nam


def di_bo(so_buoc, rng, p_dong=0.25):
    q = (1 - p_dong) / 3
    x = y = 0
    for dx, dy in rng.choices(HUONG, weights=[p_dong, q, q, q], k=so_buoc):
        x += dx
        y += dy
    return x, y


def trung_binh(so_buoc, so_lan, rng, p_dong=0.25):
    cuoi = [di_bo(so_buoc, rng, p_dong) for _ in range(so_lan)]
    x_tb = sum(x for x, _ in cuoi) / so_lan
    kc_tb = sum(math.hypot(x, y) for x, y in cuoi) / so_lan
    return x_tb, kc_tb


if __name__ == "__main__":
    rng = random.Random(5)
    x0, kc0 = trung_binh(100, 2000, rng)
    x1, kc1 = trung_binh(100, 2000, rng, p_dong=0.40)
    print(f"không lệch: x tb {x0:.2f}, khoảng cách tb {kc0:.2f}")
    print(f"lệch đông : x tb {x1:.2f}, khoảng cách tb {kc1:.2f}")
    assert abs(x0) < 1
    assert 8 < kc0 < 10
    assert abs(x1 - 20) < 1
    assert kc1 > kc0
    print("OK")
