def my_filter(pred, items):
    """Trả về list mới gồm các phần tử x của items mà pred(x) là True."""
    result = []
    for x in items:
        if pred(x):
            result.append(x)
    return result


def my_map(f, items):
    """Trả về list mới gồm f(x) với mỗi x trong items."""
    result = []
    for x in items:
        result.append(f(x))
    return result


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    evens = my_filter(lambda v: v % 2 == 0, numbers)
    assert evens == [2, 4, 6, 8, 10]
    assert my_map(lambda v: v * v, evens) == [4, 16, 36, 64, 100]
    assert numbers == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert my_filter(lambda v: v > 100, numbers) == []
    print("OK")
