import math

ORDER = [
    ("1", lambda n: 1),
    ("log n", lambda n: math.log2(n)),
    ("1000n", lambda n: 1000 * n),
    ("n log n", lambda n: n * math.log2(n)),
    ("n^2", lambda n: n * n),
    ("2^n", lambda n: 2 ** n),
]

if __name__ == "__main__":
    for i in range(len(ORDER) - 1):
        slow_name, slow = ORDER[i]
        fast_name, fast = ORDER[i + 1]
        ratios = [fast(n) / slow(n) for n in (16, 64, 256)]
        assert ratios[0] < ratios[1] < ratios[2], (slow_name, fast_name)
    print("OK")
