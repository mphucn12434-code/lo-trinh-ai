def count_inner(n):
    """Đếm số lần thân vòng lặp trong được chạy."""
    count = 0
    for i in range(n):
        for j in range(i):
            count += 1
    return count


if __name__ == "__main__":
    assert count_inner(10) == 45
    assert count_inner(100) == 4950
    for n in range(0, 60):
        assert count_inner(n) == n * (n - 1) // 2
    print("OK")
