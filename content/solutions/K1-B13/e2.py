def parse_scores(text):
    """Tách chuỗi điểm cách nhau bằng dấu phẩy. Trả về (list điểm hợp lệ, list mục bị loại)."""
    valid = []
    rejected = []
    for item in text.split(","):
        item = item.strip()
        try:
            value = float(item)
        except ValueError:
            rejected.append(item)
            continue
        if 0 <= value <= 10:
            valid.append(value)
        else:
            rejected.append(item)
    return (valid, rejected)


if __name__ == "__main__":
    valid, rejected = parse_scores("8.5, 7, abc, 11, -1, 9")
    assert valid == [8.5, 7.0, 9.0]
    assert rejected == ["abc", "11", "-1"]
    assert parse_scores("10,0") == ([10.0, 0.0], [])
    print("OK")
