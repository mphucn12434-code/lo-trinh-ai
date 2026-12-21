def rotate_left(items, k):
    """Xoay items sang trái k vị trí, sửa tại chỗ."""
    if len(items) == 0:
        return
    for i in range(k % len(items)):
        items.append(items.pop(0))


def reverse_words(sentence):
    """Trả về câu mới có thứ tự các từ đảo ngược."""
    words = sentence.split()
    return " ".join(words[::-1])


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5]
    rotate_left(a, 2)
    assert a == [3, 4, 5, 1, 2]
    b = [1, 2, 3]
    rotate_left(b, 7)
    assert b == [2, 3, 1]
    c = []
    rotate_left(c, 3)
    assert c == []
    d = [9, 8]
    rotate_left(d, 0)
    assert d == [9, 8]
    assert reverse_words("học máy cơ bản") == "bản cơ máy học"
    assert reverse_words("AI") == "AI"
    print("OK")
