class Vector2D:
    """Vector hai chiều."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        return Vector2D(self.x * k, self.y * k)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def length(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5


if __name__ == "__main__":
    v = Vector2D(1, 2)
    w = Vector2D(3, 4)
    assert v + w == Vector2D(4, 6)
    assert w - v == Vector2D(2, 2)
    assert v * 3 == Vector2D(3, 6)
    assert str(v) == "(1, 2)"
    assert w.length() == 5.0
    assert v == Vector2D(1, 2) and (v.x, v.y) == (1, 2)   # v không bị sửa
    assert not (v == w)
    print("OK")
