def trung_binh_truot(xs, k):
    """Trung bình của mọi cửa sổ k phần tử liên tiếp trong xs."""
    # Bản lỗi dùng range(len(xs) - k): thiếu cửa sổ cuối cùng.
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


if __name__ == "__main__":
    assert trung_binh_truot([1, 2, 3, 4, 5], 2) == [1.5, 2.5, 3.5, 4.5]
    assert trung_binh_truot([1, 2, 3, 4, 5], 1) == [1.0, 2.0, 3.0, 4.0, 5.0]
    assert trung_binh_truot([1, 2, 3, 4, 5], 5) == [3.0]
    assert trung_binh_truot([1, 2, 3], 4) == []
    print(trung_binh_truot([1, 2, 3, 4, 5], 2))
    print("OK")
