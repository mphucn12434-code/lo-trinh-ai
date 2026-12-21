def format_name(first, last, upper=False, sep=" "):
    """Ghép first và last bằng sep. Nếu upper là True thì viết hoa toàn bộ."""
    full = first + sep + last
    if upper:
        full = full.upper()
    return full


if __name__ == "__main__":
    assert format_name("Minh", "Phúc") == "Minh Phúc"
    assert format_name("Minh", "Phúc", upper=True) == "MINH PHÚC"
    assert format_name("Minh", "Phúc", sep="_", upper=True) == "MINH_PHÚC"
    assert format_name(last="Phúc", first="Minh") == "Minh Phúc"
    print("OK")
