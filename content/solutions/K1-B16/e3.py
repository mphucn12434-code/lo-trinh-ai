def count_ways_memo(n, memo):
    """Số cách lên n bậc với bước 1, 2 hoặc 3; memo là dict lưu kết quả đã tính."""
    if n < 0:
        return 0
    if n == 0:
        return 1
    if n in memo:
        return memo[n]
    result = (count_ways_memo(n - 1, memo)
              + count_ways_memo(n - 2, memo)
              + count_ways_memo(n - 3, memo))
    memo[n] = result
    return result


def count_ways_loop(n):
    """Cùng bài toán, tính bằng vòng lặp để đối chiếu."""
    a, b, c = 0, 0, 1          # số cách của n-3, n-2, n-1 so với bậc đang xét
    for i in range(n):
        a, b, c = b, c, a + b + c
    return c


if __name__ == "__main__":
    memo = {}
    assert count_ways_memo(30, memo) == 53798080
    assert len(memo) == 30
    for n in range(31):
        assert count_ways_memo(n, {}) == count_ways_loop(n)
    assert count_ways_memo(10, {}) == 274
    print("OK")
