from fractions import Fraction
from itertools import product

MAT = range(1, 7)

if __name__ == "__main__":
    cap = list(product(MAT, repeat=2))
    a = Fraction(sum(1 for x, y in cap if x + y == 7), len(cap))
    bon = list(product(MAT, repeat=4))
    b = Fraction(sum(1 for day in bon if 6 not in day), len(bon))
    c = Fraction(sum(1 for day in bon if 6 in day), len(bon))
    print(a, b, c, round(float(a), 4), round(float(b), 4), round(float(c), 4))
    assert a == Fraction(1, 6)
    assert b == Fraction(625, 1296) == Fraction(5, 6) ** 4
    assert c == Fraction(671, 1296) == 1 - b
    assert (round(float(a), 4), round(float(b), 4), round(float(c), 4)) == (0.1667, 0.4823, 0.5177)
    print("OK")
