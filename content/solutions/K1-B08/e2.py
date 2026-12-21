def apply_n(f, x, n):
    """Áp dụng hàm f lên x liên tiếp n lần (n >= 0) và trả về kết quả."""
    for i in range(n):
        x = f(x)
    return x


def double(v):
    return v * 2


def add_three(v):
    return v + 3


if __name__ == "__main__":
    assert apply_n(double, 1, 10) == 1024
    assert apply_n(add_three, 0, 4) == 12
    assert apply_n(double, 5, 0) == 5
    print("OK")
