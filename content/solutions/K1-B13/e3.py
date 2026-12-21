def average(values):
    """Trả về trung bình cộng của list số. Raise ValueError nếu list rỗng."""
    if len(values) == 0:
        raise ValueError("danh sách rỗng")
    result = sum(values) / len(values)
    assert min(values) <= result <= max(values), "trung bình nằm ngoài khoảng dữ liệu"
    return result


def safe_average(values, default):
    """Như average nhưng trả về default khi list rỗng."""
    try:
        return average(values)
    except ValueError:
        return default


if __name__ == "__main__":
    assert average([2, 4, 9]) == 5
    caught = False
    try:
        average([])
    except ValueError as error:
        caught = True
        assert str(error) == "danh sách rỗng"
    assert caught
    assert safe_average([], 0.0) == 0.0
    assert safe_average([1, 2], 0.0) == 1.5
    print("OK")
