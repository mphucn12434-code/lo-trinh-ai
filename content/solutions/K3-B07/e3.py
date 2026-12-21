import math
import random
import statistics


def ti_le_phu(n, so_lan, rng, mu=50.0, sigma=8.0):
    phu = 0
    for _ in range(so_lan):
        mau = [rng.gauss(mu, sigma) for _ in range(n)]
        tb = statistics.fmean(mau)
        se = statistics.stdev(mau) / math.sqrt(n)
        if tb - 1.96 * se <= mu <= tb + 1.96 * se:
            phu += 1
    return phu / so_lan


if __name__ == "__main__":
    rng = random.Random(95)
    p30 = ti_le_phu(30, 2000, rng)
    p5 = ti_le_phu(5, 2000, rng)
    print(f"n = 30: {p30:.3f}; n = 5: {p5:.3f}")
    assert 0.92 < p30 < 0.965
    assert p5 < 0.91 and p5 < p30
    print("OK")
