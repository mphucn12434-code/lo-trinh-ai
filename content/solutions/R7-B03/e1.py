import math


def adam(he_so, buoc=2, w=1.0, lr=0.1, b1=0.9, b2=0.999):
    m = v = 0.0
    ra = []
    for t in range(1, buoc + 1):
        g = 2 * he_so * w
        m, v = b1 * m + (1 - b1) * g, b2 * v + (1 - b2) * g * g
        w -= lr * (m / (1 - b1 ** t)) / math.sqrt(v / (1 - b2 ** t))
        ra.append(w)
    return ra


if __name__ == "__main__":
    a, b = adam(1), adam(100)
    print("Adam, L = w²:    ", [round(x, 4) for x in a])
    print("Adam, L = 100w²: ", [round(x, 4) for x in b])
    print("SGD một bước:    ", 1 - 0.1 * 2, "và", 1 - 0.1 * 200)
    assert [round(x, 4) for x in a] == [0.9, 0.8004]
    assert all(math.isclose(x, y, rel_tol=1e-9) for x, y in zip(a, b))
    print("OK")
