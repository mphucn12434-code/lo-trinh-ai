def sum_digits(n):
    """Tổng các chữ số của số nguyên không âm n.

    Base case: n có một chữ số thì trả về n.
    Recursive step: chữ số cuối cộng với tổng các chữ số của phần còn lại.
    """
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


if __name__ == "__main__":
    assert sum_digits(2027) == 11
    assert sum_digits(0) == 0
    assert sum_digits(9) == 9
    assert sum_digits(1000) == 1
    assert sum_digits(999999) == 54
    print("OK")
