class Sensor:
    """Cảm biến chung; subclass phải ghi đè read()."""

    def __init__(self, name):
        self.name = name

    def read(self):
        raise NotImplementedError

    def describe(self):
        return f"{self.name}: {self.read()}"


class TemperatureSensor(Sensor):
    def __init__(self, name, celsius):
        super().__init__(name)
        self.celsius = celsius

    def read(self):
        return f"{self.celsius} °C"


class HumiditySensor(Sensor):
    def __init__(self, name, percent):
        super().__init__(name)
        self.percent = percent

    def read(self):
        return f"{self.percent} %"


if __name__ == "__main__":
    t = TemperatureSensor("Phòng máy", 27.5)
    h = HumiditySensor("Phòng máy", 60)
    assert t.describe() == "Phòng máy: 27.5 °C"
    assert h.describe() == "Phòng máy: 60 %"
    assert isinstance(t, Sensor) and isinstance(t, TemperatureSensor)
    assert not isinstance(t, HumiditySensor)
    try:
        Sensor("chung").read()
        raised = False
    except NotImplementedError:
        raised = True
    assert raised
    print("OK")
