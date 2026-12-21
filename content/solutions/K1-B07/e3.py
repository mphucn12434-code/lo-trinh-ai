def has_digit(s):
    """Trả về True nếu s có ít nhất một chữ số."""
    for ch in s:
        if ch.isdigit():
            return True
    return False


def has_upper(s):
    """Trả về True nếu s có ít nhất một chữ hoa."""
    for ch in s:
        if ch.isupper():
            return True
    return False


def long_enough(s, n):
    """Trả về True nếu s dài ít nhất n ký tự."""
    return len(s) >= n


def is_strong(password):
    """Trả về True nếu password dài từ 10 ký tự, có chữ số và chữ hoa."""
    return long_enough(password, 10) and has_digit(password) and has_upper(password)


if __name__ == "__main__":
    assert is_strong("Hackathon2027")
    assert not is_strong("hackathon2027")   # thiếu chữ hoa
    assert not is_strong("HackathonAI")     # thiếu chữ số
    assert not is_strong("Hack2027")        # quá ngắn
    assert not is_strong("")
    print("OK")
