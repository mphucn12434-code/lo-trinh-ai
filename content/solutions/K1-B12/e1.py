def odd_squares(n):
    """Trả về list bình phương các số lẻ nhỏ hơn n."""
    return [k * k for k in range(n) if k % 2 == 1]


def lengths(words):
    """Trả về list độ dài của từng từ."""
    return [len(w) for w in words]


def long_upper(words):
    """Trả về list các từ dài hơn 3 ký tự, viết hoa."""
    return [w.upper() for w in words if len(w) > 3]


if __name__ == "__main__":
    assert odd_squares(10) == [1, 9, 25, 49, 81]
    assert odd_squares(0) == []
    words = ["data", "ai", "model", "gpu"]
    assert lengths(words) == [4, 2, 5, 3]
    assert long_upper(words) == ["DATA", "MODEL"]
    loop_version = []
    for k in range(10):
        if k % 2 == 1:
            loop_version.append(k * k)
    assert loop_version == odd_squares(10)
    print("OK")
