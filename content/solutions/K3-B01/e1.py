from itertools import combinations

ITEMS = [("dang-nhap", 30, 6), ("ban-do", 60, 10), ("chatbot", 70, 14), ("bieu-do", 40, 5), ("xuat-pdf", 15, 3)]
CAP = 24


def tham_lam(items, cap, key):
    chon, diem, gio = [], 0, 0
    for ten, d, g in sorted(items, key=key, reverse=True):   # sorted ổn định: hoà thì giữ thứ tự liệt kê
        if gio + g <= cap:
            chon.append(ten); diem += d; gio += g
    return chon, diem, gio


def vet_can(items, cap):
    tot = (0, ())
    for r in range(len(items) + 1):
        for tap in combinations(items, r):
            if sum(x[2] for x in tap) <= cap:
                tot = max(tot, (sum(x[1] for x in tap), tap))
    return tot[0]


if __name__ == "__main__":
    a = tham_lam(ITEMS, CAP, key=lambda x: x[1] / x[2])
    b = tham_lam(ITEMS, CAP, key=lambda x: x[1])
    print("điểm/giờ:", a)
    print("điểm    :", b)
    assert a == (["bieu-do", "ban-do", "dang-nhap", "xuat-pdf"], 145, 24)
    assert b == (["chatbot", "ban-do"], 130, 24)
    assert vet_can(ITEMS, CAP) == 145
    print("OK")
