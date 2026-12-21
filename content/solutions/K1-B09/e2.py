def score_stats(scores):
    """Nhận list điểm không rỗng. Trả về (trung bình, cao nhất, số điểm >= 5)."""
    total = 0
    highest = scores[0]
    passed = 0
    for s in scores:
        total += s
        if s > highest:
            highest = s
        if s >= 5:
            passed += 1
    return (total / len(scores), highest, passed)


if __name__ == "__main__":
    average, highest, passed = score_stats([6.5, 8.0, 4.5, 9.0, 5.0])
    assert abs(average - 6.6) < 1e-9
    assert highest == 9.0
    assert passed == 4
    assert score_stats([3]) == (3.0, 3, 0)
    print("OK")
