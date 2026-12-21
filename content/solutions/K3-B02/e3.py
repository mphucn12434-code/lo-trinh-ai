import random
from functools import lru_cache


def knapsack_chi_tiet(items, cap):
    """Trả về (giá trị tối ưu, tuple chỉ số món được chọn, số trạng thái đã tính)."""
    @lru_cache(maxsize=None)
    def best(i, con_lai):
        if i == len(items):
            return 0, ()
        tot = best(i + 1, con_lai)
        v, w = items[i]
        if w <= con_lai:
            gia_tri, chon = best(i + 1, con_lai - w)
            if v + gia_tri > tot[0]:
                tot = (v + gia_tri, (i,) + chon)
        return tot
    gia_tri, chon = best(0, cap)
    return gia_tri, chon, best.cache_info().currsize


if __name__ == "__main__":
    rng = random.Random(7)
    items = [(rng.randint(10, 99), rng.randint(1, 9)) for _ in range(30)]
    gia_tri, chon, trang_thai = knapsack_chi_tiet(items, 60)
    assert sum(items[i][1] for i in chon) <= 60
    assert sum(items[i][0] for i in chon) == gia_tri
    assert trang_thai <= 31 * 61
    print(f"giá trị {gia_tri}, {len(chon)} món, {trang_thai} trạng thái so với {2 ** 30:,} tập con")
    assert knapsack_chi_tiet([(66, 6), (50, 5), (50, 5)], 10)[:2] == (100, (1, 2))
    print("OK")
