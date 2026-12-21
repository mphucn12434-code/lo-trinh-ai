import math
import random
import statistics

if __name__ == "__main__":
    rng = random.Random(77)
    mu = sigma = 2.0
    n = 40
    tb_mau = [statistics.fmean(rng.expovariate(1 / mu) for _ in range(n)) for _ in range(3000)]
    se = sigma / math.sqrt(n)
    tb = statistics.fmean(tb_mau)
    do_lech = statistics.pstdev(tb_mau)
    trong = sum(1 for m in tb_mau if abs(m - mu) <= 1.96 * se) / len(tb_mau)
    print(f"trung bình {tb:.3f}, độ lệch chuẩn {do_lech:.3f} (lý thuyết {se:.3f}), trong khoảng 95%: {trong:.3f}")
    assert abs(tb - mu) < 0.03
    assert abs(do_lech - se) / se < 0.05
    assert 0.93 < trong < 0.97
    print("OK")
