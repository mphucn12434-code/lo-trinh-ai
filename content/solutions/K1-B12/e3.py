def median_buggy(L):
    """Bản có lỗi, giữ lại để chạy thử."""
    L.sort()
    mid = len(L) // 2
    return L[mid]


def median(L):
    """Trả về trung vị của list số không rỗng. Không sửa L."""
    s = sorted(L)
    mid = len(s) // 2
    if len(s) % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2


CASES = [
    ([7], 7),
    ([3, 1, 2], 2),
    ([4, 1, 3, 2], 2.5),
    ([5, 5, 1, 5], 5),
    ([9, 2, 7, 4, 6], 6),
    ([10, 20], 15),
]


if __name__ == "__main__":
    buggy_failures = 0
    for data, want in CASES:
        if median_buggy(data[:]) != want:
            buggy_failures += 1
    assert buggy_failures >= 1                 # ca có số phần tử chẵn làm lộ lỗi

    original = [3, 1, 2]
    median_buggy(original)
    assert original != [3, 1, 2]               # lỗi thứ hai: sửa list gốc

    for data, want in CASES:
        before = data[:]
        assert median(data) == want
        assert data == before
    print("OK")
