import random


def insertion_sort(items):
    """Sắp xếp items tăng dần tại chỗ. Trả về số lần dịch chuyển phần tử."""
    shifts = 0
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
            shifts += 1
        items[j + 1] = current
    return shifts


if __name__ == "__main__":
    already = [1, 2, 3, 4, 5, 6]
    assert insertion_sort(already) == 0
    reverse = [6, 5, 4, 3, 2, 1]
    assert insertion_sort(reverse) == 15
    assert reverse == [1, 2, 3, 4, 5, 6]
    random.seed(24)
    for trial in range(200):
        data = [random.randint(0, 20) for k in range(random.randint(0, 25))]
        expected = sorted(data)
        insertion_sort(data)
        assert data == expected
    print("OK")
