from fractions import Fraction
from itertools import product

KHONG_GIAN = list(product(range(1, 7), repeat=2))


def xac_suat(dk):
    return Fraction(sum(1 for w in KHONG_GIAN if dk(w)), len(KHONG_GIAN))


def doc_lap(a, b):
    pa, pb, pab = xac_suat(a), xac_suat(b), xac_suat(lambda w: a(w) and b(w))
    return pa, pb, pab, pa * pb == pab


if __name__ == "__main__":
    c1 = doc_lap(lambda w: w[0] == 6, lambda w: sum(w) == 7)
    c2 = doc_lap(lambda w: w[0] == 6, lambda w: sum(w) == 8)
    c3 = doc_lap(lambda w: sum(w) % 2 == 0, lambda w: w[0] == w[1])
    assert c1 == (Fraction(1, 6), Fraction(1, 6), Fraction(1, 36), True)
    assert c2 == (Fraction(1, 6), Fraction(5, 36), Fraction(1, 36), False)
    assert c3 == (Fraction(1, 2), Fraction(1, 6), Fraction(1, 6), False)
    print("OK")
