import random
import statistics


def ti_le_ngua(n, rng):
    return sum(1 for _ in range(n) if rng.random() < 0.5) / n


if __name__ == "__main__":
    rng = random.Random(100)
    do_lech = {}
    for n in (100, 10_000):
        ti_le = [ti_le_ngua(n, rng) for _ in range(300)]
        do_lech[n] = statistics.pstdev(ti_le)
        ly_thuyet = 0.5 / n ** 0.5
        print(f"n = {n:>6}: trung bình {statistics.mean(ti_le):.4f}, độ lệch chuẩn {do_lech[n]:.4f} (lý thuyết {ly_thuyet:.4f})")
        assert abs(statistics.mean(ti_le) - 0.5) < 0.01
        assert abs(do_lech[n] - ly_thuyet) / ly_thuyet < 0.15
    ti_so = do_lech[100] / do_lech[10_000]
    print(f"tỉ số hai độ lệch chuẩn: {ti_so:.1f}")
    assert 8 < ti_so < 12
    print("OK")
