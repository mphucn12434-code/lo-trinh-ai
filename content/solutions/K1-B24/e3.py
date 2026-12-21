import random


def merge_sort(items, key):
    """Trả về list mới gồm các phần tử của items xếp tăng dần theo key; ổn định."""
    if len(items) <= 1:
        return items[:]
    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    scores = [("An", 8), ("Bình", 9), ("Chi", 8), ("Dũng", 7)]
    by_score_desc = merge_sort(scores, lambda p: -p[1])
    assert by_score_desc == [("Bình", 9), ("An", 8), ("Chi", 8), ("Dũng", 7)]
    assert scores == [("An", 8), ("Bình", 9), ("Chi", 8), ("Dũng", 7)]
    random.seed(2024)
    for trial in range(200):
        data = [(random.randint(0, 5), k) for k in range(random.randint(0, 40))]
        assert merge_sort(data, lambda p: p[0]) == sorted(data, key=lambda p: p[0])
    assert merge_sort([], lambda v: v) == []
    print("OK")
