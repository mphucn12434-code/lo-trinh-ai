import cProfile
import pstats
import timeit


def dem_cham(a, b):
    """Đếm phần tử của a có trong list b: mỗi phép in dò cả list."""
    return sum(1 for x in a if x in b)


def dem_nhanh(a, b):
    """Như trên nhưng tra trong set."""
    tap = set(b)
    return sum(1 for x in a if x in tap)


def ca_hai(a, b):
    return dem_cham(a, b), dem_nhanh(a, b)


if __name__ == "__main__":
    n = 3000
    a = list(range(n))
    b = list(range(n // 2, n + n // 2))      # nửa sau của a trùng nửa đầu của b
    assert ca_hai(a, b) == (n // 2, n // 2)

    prof = cProfile.Profile()
    prof.enable()
    ca_hai(a, b)
    prof.disable()
    stats = pstats.Stats(prof)
    cham_nhat = max(stats.stats.items(), key=lambda kv: kv[1][2])   # kv[1][2] là tottime
    ten_ham = cham_nhat[0][2]
    dong = cham_nhat[0][1]
    print("tốn thời gian nhất:", ten_ham, "dòng", dong)
    # Biểu thức sinh trong dem_cham nằm ở dòng 8 của file này.
    assert ten_ham in ("dem_cham", "<genexpr>") and dong in (6, 8), cham_nhat[0]

    t_cham = min(timeit.repeat(lambda: dem_cham(a, b), number=1, repeat=3))
    t_nhanh = min(timeit.repeat(lambda: dem_nhanh(a, b), number=1, repeat=3))
    print(f"dem_cham {t_cham * 1000:.1f} ms, dem_nhanh {t_nhanh * 1000:.3f} ms, tỉ số {t_cham / t_nhanh:.0f}")
    assert t_cham > 5 * t_nhanh
    print("OK")
