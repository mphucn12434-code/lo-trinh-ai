import random
from functools import lru_cache
from itertools import combinations


def knapsack(items, cap):
    """items: list (giá trị, khối lượng). Trả về tổng giá trị lớn nhất với tổng khối lượng không vượt cap."""
    @lru_cache(maxsize=None)
    def best(i, con_lai):
        if i == len(items):
            return 0
        tot = best(i + 1, con_lai)                       # bỏ món i
        v, w = items[i]
        if w <= con_lai:
            tot = max(tot, v + best(i + 1, con_lai - w))  # lấy món i
        return tot
    return best(0, cap)


def vet_can(items, cap):
    return max(sum(v for v, _ in tap) for r in range(len(items) + 1) for tap in combinations(items, r)
               if sum(w for _, w in tap) <= cap)


if __name__ == "__main__":
    assert knapsack([(90, 7), (40, 1), (60, 4), (10, 2), (70, 5)], 10) == 170
    assert knapsack([], 5) == 0
    rng = random.Random(2027)
    for _ in range(200):
        items = [(rng.randint(1, 50), rng.randint(1, 12)) for _ in range(rng.randint(1, 10))]
        cap = rng.randint(0, 30)
        assert knapsack(items, cap) == vet_can(items, cap), (items, cap)
    print("khớp vét cạn trên 200 bộ ngẫu nhiên")
    print("OK")
