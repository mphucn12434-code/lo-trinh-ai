class Duration:
    """Khoảng thời gian tính bằng phút, không âm."""

    def __init__(self, minutes):
        if minutes < 0:
            raise ValueError("số phút phải không âm")
        self.minutes = minutes

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)

    def __eq__(self, other):
        return self.minutes == other.minutes

    def __lt__(self, other):
        return self.minutes < other.minutes

    def __str__(self):
        return f"{self.minutes // 60}h {self.minutes % 60}m"


if __name__ == "__main__":
    assert str(Duration(90)) == "1h 30m"
    assert str(Duration(59)) == "0h 59m"
    total = Duration(45) + Duration(50)
    assert total == Duration(95)
    assert str(total) == "1h 35m"
    assert Duration(30) < Duration(31)
    ordered = sorted([Duration(90), Duration(30), Duration(60)])
    assert [d.minutes for d in ordered] == [30, 60, 90]
    try:
        Duration(-1)
        raised = False
    except ValueError:
        raised = True
    assert raised
    print("OK")
