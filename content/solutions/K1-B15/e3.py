def count_ways(n):
    """Trả về (số cách lên n bậc với bước 1, 2 hoặc 3; số lời gọi hàm đã dùng)."""
    if n < 0:
        return (0, 1)
    if n == 0:
        return (1, 1)
    ways = 0
    calls = 1
    for step in (1, 2, 3):
        sub_ways, sub_calls = count_ways(n - step)
        ways += sub_ways
        calls += sub_calls
    return (ways, calls)


if __name__ == "__main__":
    expected = [1, 1, 2, 4, 7, 13]
    for n in range(6):
        assert count_ways(n)[0] == expected[n]
    assert count_ways(10)[0] == 274
    ways20, calls20 = count_ways(20)
    assert ways20 == 121415
    assert calls20 > ways20            # số lời gọi còn nhiều hơn cả số cách
    assert count_ways(10)[1] < calls20
    print("OK")
