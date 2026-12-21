def is_even(n):
    """Nhận số nguyên n. Trả về True nếu n chẵn, ngược lại False."""
    return n % 2 == 0


def show_even(n):
    """Nhận số nguyên n. In ra n có chẵn không. Không trả về giá trị."""
    print(n % 2 == 0)


if __name__ == "__main__":
    a = is_even(10)
    b = show_even(10)
    assert a is True
    assert b is None
    assert is_even(7) is False
    assert is_even(0) is True
    assert is_even(-4) is True
    print("OK")
