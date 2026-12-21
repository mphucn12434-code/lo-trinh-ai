def count_char(s, ch):
    """Trả về số lần ký tự ch xuất hiện trong chuỗi s."""
    count = 0
    for c in s:
        if c == ch:
            count += 1
    return count


def is_palindrome(s):
    """Trả về True nếu s đọc xuôi ngược như nhau, bỏ qua khoảng trắng và hoa thường."""
    clean = ""
    for c in s.lower():
        if c != " ":
            clean += c
    return clean == clean[::-1]


if __name__ == "__main__":
    assert count_char("banana", "a") == 3
    assert count_char("banana", "z") == 0
    assert count_char("", "a") == 0
    assert is_palindrome("A man a plan a canal Panama")
    assert is_palindrome("level")
    assert not is_palindrome("Python")
    assert is_palindrome("")
    print("OK")
