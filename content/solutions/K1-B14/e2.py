def letter_frequency(text):
    """Trả về dict: chữ cái (viết thường) -> số lần xuất hiện trong text."""
    freq = {}
    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq


def most_common(freq):
    """Trả về key có giá trị lớn nhất; nếu hoà, lấy key nhỏ hơn theo thứ tự chữ cái."""
    best = None
    best_count = 0
    for ch in sorted(freq):
        if freq[ch] > best_count:
            best = ch
            best_count = freq[ch]
    return best


if __name__ == "__main__":
    freq = letter_frequency("Machine Learning")
    assert freq["n"] == 3
    assert freq["a"] == 2
    assert freq["m"] == 1
    assert " " not in freq
    assert most_common(freq) == "n"
    assert most_common(letter_frequency("abab")) == "a"
    assert letter_frequency("123 !") == {}
    print("OK")
