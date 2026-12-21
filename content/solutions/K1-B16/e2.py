def nested_sum(items):
    """Tổng mọi số trong list có thể lồng nhau."""
    total = 0
    for x in items:
        if isinstance(x, list):
            total += nested_sum(x)
        else:
            total += x
    return total


def max_depth(items):
    """Độ sâu lồng lớn nhất của list; list không chứa list nào có độ sâu 1."""
    deepest = 0
    for x in items:
        if isinstance(x, list):
            depth = max_depth(x)
            if depth > deepest:
                deepest = depth
    return 1 + deepest


if __name__ == "__main__":
    data = [1, [2, 3], [4, [5, [6]]]]
    assert nested_sum(data) == 21
    assert max_depth(data) == 4
    assert nested_sum([]) == 0
    assert max_depth([]) == 1
    assert nested_sum([1, 2, 3]) == 6
    assert max_depth([1, 2, 3]) == 1
    assert nested_sum([[[[10]]]]) == 10
    print("OK")
