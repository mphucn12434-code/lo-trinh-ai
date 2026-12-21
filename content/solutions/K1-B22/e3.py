def f(n):
    return 3 * n * n + 10 * n + 5


if __name__ == "__main__":
    c = 4
    n0 = 11
    assert f(10) > c * 10 * 10          # 405 > 400: n = 10 chưa thoả
    assert f(11) <= c * 11 * 11         # 478 <= 484
    for n in range(n0, 10001):
        assert f(n) <= c * n * n
    print("OK")
