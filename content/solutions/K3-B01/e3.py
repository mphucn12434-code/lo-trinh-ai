from itertools import combinations


def brute_force(items, cap):
    """Thử mọi tập con. Trả về (tổng giá trị lớn nhất, tuple tên đã chọn, số tập con đã thử)."""
    tot, chon, dem = 0, (), 0
    for r in range(len(items) + 1):
        for tap in combinations(items, r):
            dem += 1
            if sum(w for _, _, w in tap) <= cap:
                gia_tri = sum(v for _, v, _ in tap)
                if gia_tri > tot:
                    tot, chon = gia_tri, tuple(t for t, _, _ in tap)
    return tot, chon, dem


def tham_lam_ti_so(items, cap):
    tong, nang = 0, 0
    for _, v, w in sorted(items, key=lambda x: x[1] / x[2], reverse=True):
        if nang + w <= cap:
            tong += v
            nang += w
    return tong


if __name__ == "__main__":
    ba_mon = [("A", 66, 6), ("B", 50, 5), ("C", 50, 5)]
    assert tham_lam_ti_so(ba_mon, 10) == 66
    assert brute_force(ba_mon, 10)[:2] == (100, ("B", "C"))
    for n in (5, 10, 20):
        mon = [(str(i), i + 1, 1) for i in range(n)]
        assert brute_force(mon, 0)[2] == 2 ** n          # cap = 0 để vòng lặp chỉ còn việc đếm
    giay = 2 ** 40 / 1_000_000
    print(f"n = 40: {2 ** 40:,} tập con, khoảng {giay / 86400:.1f} ngày")
    assert 12 < giay / 86400 < 13
    print("OK")
