class Thermometer:
    """Một nhiệt độ đo theo độ C."""

    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def is_freezing(self):
        return self.celsius <= 0


if __name__ == "__main__":
    boiling = Thermometer(100)
    cold = Thermometer(-5)
    assert boiling.to_fahrenheit() == 212
    assert cold.to_fahrenheit() == 23
    assert cold.is_freezing()
    assert not boiling.is_freezing()
    assert Thermometer(0).is_freezing()
    assert boiling.celsius == 100 and cold.celsius == -5
    print("OK")
