def scaled_copy(items, k):
    """Trả về list mới gồm các phần tử của items nhân k. Không sửa items."""
    result = []
    for x in items:
        result.append(x * k)
    return result


def scale_in_place(items, k):
    """Nhân k từng phần tử của items ngay tại chỗ. Không trả về."""
    for i in range(len(items)):
        items[i] = items[i] * k


if __name__ == "__main__":
    data = [1, 2, 3]
    new = scaled_copy(data, 10)
    assert new == [10, 20, 30]
    assert data == [1, 2, 3]
    assert new is not data
    alias = data
    assert scale_in_place(data, 10) is None
    assert data == [10, 20, 30]
    assert alias is data
    print("OK")
