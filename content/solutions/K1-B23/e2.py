import random


def first_ge(sorted_items, x):
    """Chỉ số phần tử đầu tiên >= x trong list tăng dần; len(list) nếu không có."""
    low = 0
    high = len(sorted_items)
    while low < high:
        mid = (low + high) // 2
        if sorted_items[mid] < x:
            low = mid + 1
        else:
            high = mid
    return low


def first_ge_linear(sorted_items, x):
    """Cách dò tuần tự, dùng để đối chiếu."""
    for i in range(len(sorted_items)):
        if sorted_items[i] >= x:
            return i
    return len(sorted_items)


if __name__ == "__main__":
    data = [2, 4, 4, 7, 9]
    assert first_ge(data, 4) == 1
    assert first_ge(data, 5) == 3
    assert first_ge(data, 10) == 5
    assert first_ge(data, 1) == 0
    assert first_ge([], 3) == 0
    random.seed(23)
    for trial in range(300):
        items = sorted(random.randint(0, 50) for k in range(random.randint(0, 30)))
        x = random.randint(-5, 55)
        assert first_ge(items, x) == first_ge_linear(items, x)
    print("OK")
