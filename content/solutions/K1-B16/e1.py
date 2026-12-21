def count_char_rec(s, ch):
    """Đếm số lần ký tự ch xuất hiện trong s bằng đệ quy."""
    if s == "":
        return 0
    first = 1 if s[0] == ch else 0
    return first + count_char_rec(s[1:], ch)


if __name__ == "__main__":
    assert count_char_rec("", "a") == 0
    assert count_char_rec("aba", "a") == 2
    assert count_char_rec("python", "z") == 0
    assert count_char_rec("mississippi", "s") == 4
    print("OK")
