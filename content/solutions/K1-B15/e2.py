def gcd(a, b):
    """Ước chung lớn nhất của hai số nguyên không âm a, b (không cùng bằng 0)."""
    if b == 0:
        return a
    return gcd(b, a % b)


def lcm(a, b):
    """Bội chung nhỏ nhất của hai số nguyên dương a, b."""
    return a * b // gcd(a, b)


if __name__ == "__main__":
    assert gcd(48, 18) == 6
    assert gcd(18, 48) == 6
    assert gcd(17, 5) == 1
    assert gcd(10, 0) == 10
    assert lcm(4, 6) == 12
    assert lcm(7, 3) == 21
    print("OK")
