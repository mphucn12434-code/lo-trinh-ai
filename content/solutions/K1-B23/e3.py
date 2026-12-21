def is_subset_slow(a, b):
    """Trả về (mọi phần tử của a có trong b không, số phép so sánh)."""
    steps = 0
    for x in a:
        found = False
        for y in b:
            steps += 1
            if x == y:
                found = True
                break
        if not found:
            return (False, steps)
    return (True, steps)


def contains_sorted(sorted_items, x):
    """Bisection search. Trả về (có x không, số bước)."""
    low = 0
    high = len(sorted_items)
    steps = 0
    while low < high:
        steps += 1
        mid = (low + high) // 2
        if sorted_items[mid] < x:
            low = mid + 1
        else:
            high = mid
    found = low < len(sorted_items) and sorted_items[low] == x
    return (found, steps)


def is_subset_fast(a, b):
    """Như is_subset_slow nhưng sắp xếp b trước; số bước chỉ đếm phần tìm kiếm."""
    sorted_b = sorted(b)
    steps = 0
    for x in a:
        found, used = contains_sorted(sorted_b, x)
        steps += used
        if not found:
            return (False, steps)
    return (True, steps)


if __name__ == "__main__":
    a = list(range(500))
    b = list(range(499, -1, -1))
    slow_result, slow_steps = is_subset_slow(a, b)
    fast_result, fast_steps = is_subset_fast(a, b)
    assert slow_result is True and fast_result is True
    assert slow_steps == 125250
    assert fast_steps < 5000
    assert is_subset_slow([1, 99], [1, 2, 3])[0] is False
    assert is_subset_fast([1, 99], [1, 2, 3])[0] is False
    assert is_subset_fast([], [1, 2])[0] is True
    print("OK")
