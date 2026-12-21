import random


def mo_phong_trung_sinh_nhat(so_nguoi, so_lan, rng):
    trung = 0
    for _ in range(so_lan):
        ngay = [rng.randint(1, 365) for _ in range(so_nguoi)]
        if len(set(ngay)) < so_nguoi:
            trung += 1
    return trung / so_lan


def chinh_xac(so_nguoi):
    khong_trung = 1.0
    for k in range(so_nguoi):
        khong_trung *= (365 - k) / 365
    return 1 - khong_trung


if __name__ == "__main__":
    ly_thuyet = chinh_xac(23)
    mo_phong = mo_phong_trung_sinh_nhat(23, 20_000, random.Random(2027))
    print(f"lý thuyết {ly_thuyet:.4f}, mô phỏng {mo_phong:.4f}")
    assert abs(ly_thuyet - 0.5073) < 0.0001
    assert abs(mo_phong - ly_thuyet) < 0.015
    assert mo_phong_trung_sinh_nhat(23, 500, random.Random(1)) == mo_phong_trung_sinh_nhat(23, 500, random.Random(1))
    assert chinh_xac(1) == 0 and chinh_xac(366) == 1
    print("OK")
