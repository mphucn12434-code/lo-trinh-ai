import math
import random
import statistics


def ti_le_phu(sinh, mu, n, so_lan, rng):
    phu = 0
    for _ in range(so_lan):
        mau = [sinh(rng) for _ in range(n)]
        tb = statistics.fmean(mau)
        se = statistics.stdev(mau) / math.sqrt(n)
        if abs(tb - mu) <= 1.96 * se:
            phu += 1
    return phu / so_lan


if __name__ == "__main__":
    rng = random.Random(2028)
    chuan = lambda r: r.gauss(10, 10)
    mu_lech = lambda r: r.expovariate(1 / 10)
    bang = {(ten, n): ti_le_phu(sinh, 10, n, 2000, rng)
            for ten, sinh in (("chuẩn", chuan), ("mũ", mu_lech)) for n in (10, 200)}
    for (ten, n), p in bang.items():
        print(f"{ten:6} n = {n:>3}: {p:.3f}")
    assert bang[("mũ", 10)] < bang[("chuẩn", 10)] < 0.95
    assert bang[("mũ", 10)] < 0.90
    assert 0.93 < bang[("chuẩn", 200)] < 0.97
    assert 0.92 < bang[("mũ", 200)] < 0.97
    print("OK")
