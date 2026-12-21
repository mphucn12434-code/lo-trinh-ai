from itertools import combinations


def greedy(items, cap, key):
    """items: list (tên, giá trị, khối lượng). Trả về (tên đã chọn, tổng giá trị, tổng khối lượng)."""
    chon, gia_tri, nang = [], 0, 0
    for ten, v, w in sorted(items, key=key, reverse=True):
        if nang + w <= cap:
            chon.append(ten)
            gia_tri += v
            nang += w
    return chon, gia_tri, nang


BALO = [("lều", 90, 7), ("đèn", 40, 1), ("nước", 60, 4), ("sách", 10, 2), ("bếp", 70, 5)]

if __name__ == "__main__":
    theo_gia_tri = greedy(BALO, 10, key=lambda x: x[1])
    theo_nhe = greedy(BALO, 10, key=lambda x: -x[2])
    theo_ti_so = greedy(BALO, 10, key=lambda x: x[1] / x[2])
    print(theo_gia_tri, theo_nhe, theo_ti_so, sep="\n")
    assert theo_gia_tri == (["lều", "đèn", "sách"], 140, 10)
    assert theo_nhe == (["đèn", "sách", "nước"], 110, 7)
    assert theo_ti_so == (["đèn", "nước", "bếp"], 170, 10)
    assert greedy(BALO, 0, key=lambda x: x[1]) == ([], 0, 0)
    assert greedy([], 10, key=lambda x: x[1]) == ([], 0, 0)
    toi_uu = max(sum(x[1] for x in tap) for r in range(6) for tap in combinations(BALO, r) if sum(x[2] for x in tap) <= 10)
    assert toi_uu == 170
    print("OK")
