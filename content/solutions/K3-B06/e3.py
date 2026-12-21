import math
import random


def uoc_luong_pi(n, rng):
    trong = 0
    for _ in range(n):
        x = rng.uniform(-1, 1)
        y = rng.uniform(-1, 1)
        if x * x + y * y <= 1:
            trong += 1
    return 4 * trong / n


if __name__ == "__main__":
    rng = random.Random(314)
    p = math.pi / 4
    for n in (1_000, 10_000, 100_000):
        se = 4 * math.sqrt(p * (1 - p) / n)
        uoc_luong = uoc_luong_pi(n, rng)
        print(f"n = {n:>7}: {uoc_luong:.4f}, sai số {abs(uoc_luong - math.pi):.4f}, sai số chuẩn {se:.4f}")
        assert abs(uoc_luong - math.pi) < 4 * se
    he_so = 4 * math.sqrt(p * (1 - p))
    n_can = (he_so / 0.001) ** 2
    print(f"hệ số {he_so:.3f}; cần khoảng {n_can:,.0f} điểm")
    assert abs(he_so - 1.642) < 0.001 and 2_600_000 < n_can < 2_800_000
    print("OK")
