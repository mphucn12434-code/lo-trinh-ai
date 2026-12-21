import math

if __name__ == "__main__":
    n, tb, s = 36, 14.0, 6.0
    se = s / math.sqrt(n)
    duoi, tren = tb - 1.96 * se, tb + 1.96 * se
    print(se, round(duoi, 2), round(tren, 2))
    assert se == 1.0
    assert (round(duoi, 2), round(tren, 2)) == (12.04, 15.96)
    n_moi = n * 4
    assert s / math.sqrt(n_moi) == se / 2 and n_moi == 144
    print("OK")
