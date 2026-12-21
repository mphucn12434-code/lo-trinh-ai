import random
from fractions import Fraction


def ky_vong(so_o):
    return Fraction(1, so_o) * 35 + Fraction(so_o - 1, so_o) * (-1)


def mo_phong(so_o, so_van, rng):
    tong = 0
    for _ in range(so_van):
        tong += 35 if rng.randrange(so_o) == 7 else -1     # đặt vào ô số 7
    return tong / so_van


if __name__ == "__main__":
    au, my = ky_vong(37), ky_vong(38)
    print(au, float(au), my, float(my))
    assert au == Fraction(-1, 37) and my == Fraction(-1, 19)
    assert round(float(au) * 10_000) == -270 and round(float(my) * 10_000) == -526
    rng = random.Random(6)
    tb = mo_phong(37, 2_000_000, rng)
    print(f"mô phỏng 2 triệu ván kiểu châu Âu: {tb:.4f} đồng mỗi ván")
    assert abs(tb - float(au)) < 0.02          # độ lệch chuẩn của trung bình khoảng 0,004
    print("OK")
