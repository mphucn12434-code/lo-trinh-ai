import random


def simulate(trials, seed):
    """Tỉ lệ số lần tổng hai xúc xắc >= 10 trong trials lần gieo."""
    random.seed(seed)
    hits = 0
    for t in range(trials):
        if random.randint(1, 6) + random.randint(1, 6) >= 10:
            hits += 1
    return hits / trials


def exact_probability():
    """Xác suất chính xác, đếm trên 36 kết quả đồng khả năng."""
    hits = 0
    for a in range(1, 7):
        for b in range(1, 7):
            if a + b >= 10:
                hits += 1
    return hits / 36


if __name__ == "__main__":
    exact = exact_probability()
    assert abs(exact - 1 / 6) < 1e-12
    estimate = simulate(100_000, 2027)
    assert abs(estimate - exact) < 0.01
    assert simulate(1000, 7) == simulate(1000, 7)      # cùng seed thì cùng kết quả
    print("OK")
