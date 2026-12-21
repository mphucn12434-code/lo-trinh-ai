def has_dup_nested(items):
    """Trả về (có phần tử trùng không, số phép so sánh đã dùng)."""
    steps = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            steps += 1
            if items[i] == items[j]:
                return (True, steps)
    return (False, steps)


def has_dup_dict(items):
    """Trả về (có phần tử trùng không, số lần tra dict đã dùng)."""
    steps = 0
    seen = {}
    for x in items:
        steps += 1
        if x in seen:
            return (True, steps)
        seen[x] = True
    return (False, steps)


if __name__ == "__main__":
    distinct = list(range(200))
    assert has_dup_nested(distinct) == (False, 19900)
    assert has_dup_dict(distinct) == (False, 200)
    with_dup = [5, 3, 8, 3, 9]
    assert has_dup_nested(with_dup)[0] is True
    assert has_dup_dict(with_dup) == (True, 4)
    assert has_dup_nested([]) == (False, 0)
    print("OK")
