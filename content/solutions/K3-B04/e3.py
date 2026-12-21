import math
import random


def trung_thang(so_nguoi, so_lan, rng):
    trung = sum(1 for _ in range(so_lan) if len({rng.randint(1, 12) for _ in range(so_nguoi)}) < so_nguoi)
    return trung / so_lan


if __name__ == "__main__":
    p = 1 - (12 * 11 * 10 * 9 * 8) / 12 ** 5
    assert abs(p - 0.6181) < 0.0001
    rng = random.Random(42)
    for n, se_mong_doi in ((1_000, 0.0154), (10_000, 0.0049), (100_000, 0.0015)):
        se = math.sqrt(p * (1 - p) / n)
        uoc_luong = trung_thang(5, n, rng)
        print(f"n = {n:>7}: ước lượng {uoc_luong:.4f}, sai số chuẩn {se:.4f}")
        assert abs(se - se_mong_doi) < 0.0001
        assert abs(uoc_luong - p) < 4 * se
    n_can = p * (1 - p) / 0.001 ** 2
    print(f"cần khoảng {n_can:,.0f} lần thử")
    assert 235_000 < n_can < 237_000
    print("OK")
