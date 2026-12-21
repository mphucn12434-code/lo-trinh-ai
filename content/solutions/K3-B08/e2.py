import math
import random
import statistics


def tao_tong_the(rng, so_ngay=7300):
    return [24 + 8 * math.sin(2 * math.pi * d / 365) + rng.gauss(0, 3) for d in range(so_ngay)]


if __name__ == "__main__":
    rng = random.Random(8)
    tong_the = tao_tong_the(rng)
    mu = statistics.fmean(tong_the)

    mau = rng.sample(tong_the, 100)
    tb = statistics.fmean(mau)
    se = statistics.stdev(mau) / math.sqrt(len(mau))
    duoi, tren = tb - 1.96 * se, tb + 1.96 * se
    print(f"trung bình thật {mu:.2f}; ước lượng {tb:.2f} ± {1.96 * se:.2f} (sai số chuẩn {se:.3f})")
    assert duoi <= mu <= tren
    assert 0.55 < se < 0.75

    tb_nhieu_mau = [statistics.fmean(rng.sample(tong_the, 100)) for _ in range(1000)]
    do_lech_thuc = statistics.pstdev(tb_nhieu_mau)
    print(f"độ lệch chuẩn của 1000 trung bình mẫu: {do_lech_thuc:.3f}")
    assert abs(do_lech_thuc - se) / do_lech_thuc < 0.20
    print("OK")
