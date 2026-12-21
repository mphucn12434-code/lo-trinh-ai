def min_max(a, b, c):
    """Trả về tuple (số nhỏ nhất, số lớn nhất) của ba số a, b, c."""
    smallest = a
    largest = a
    if b < smallest:
        smallest = b
    if b > largest:
        largest = b
    if c < smallest:
        smallest = c
    if c > largest:
        largest = c
    return (smallest, largest)


if __name__ == "__main__":
    lo, hi = min_max(4, 9, 2)
    assert (lo, hi) == (2, 9)
    assert min_max(5, 5, 5) == (5, 5)
    assert min_max(-1, -7, 3) == (-7, 3)
    assert isinstance(min_max(1, 2, 3), tuple)
    print("OK")
