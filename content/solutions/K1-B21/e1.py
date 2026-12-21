import time


def timed_sum(n):
    """Trả về (tổng các số từ 0 đến n - 1, số giây đã dùng để tính)."""
    start = time.perf_counter()
    total = 0
    for k in range(n):
        total += k
    elapsed = time.perf_counter() - start
    return (total, elapsed)


if __name__ == "__main__":
    for n in (10_000, 100_000, 1_000_000):
        total, elapsed = timed_sum(n)
        assert total == n * (n - 1) // 2
        assert elapsed >= 0
        print(n, f"{elapsed:.4f} giây")
    print("OK")
