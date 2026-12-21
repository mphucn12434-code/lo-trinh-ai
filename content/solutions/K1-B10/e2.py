def dedupe_in_place(items):
    """Xoá phần tử trùng lặp trong items, giữ lần xuất hiện đầu. Sửa tại chỗ, không trả về."""
    i = 0
    while i < len(items):
        if items[i] in items[:i]:
            items.pop(i)
        else:
            i += 1


if __name__ == "__main__":
    data = [3, 1, 3, 2, 1, 3]
    same_object = data
    result = dedupe_in_place(data)
    assert result is None
    assert data == [3, 1, 2]
    assert same_object is data
    empty = []
    dedupe_in_place(empty)
    assert empty == []
    words = ["a", "a", "a"]
    dedupe_in_place(words)
    assert words == ["a"]
    print("OK")
