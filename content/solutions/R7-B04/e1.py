def conv(vao, ra, k, cao, rong):
    tham_so = vao * ra * k * k
    return tham_so, tham_so * cao * rong


if __name__ == "__main__":
    p1, mac1 = conv(64, 128, 3, 28, 28)
    print("lớp 1:", p1, "tham số,", mac1, "MAC; cắt rời rạc 75% còn", p1 // 4)
    _, truoc = conv(128, 256, 3, 14, 14)
    _, sau = conv(64, 256, 3, 14, 14)
    print("lớp 2 trước và sau khi lớp 1 bỏ nửa kênh:", truoc, sau)
    assert (p1, mac1, p1 // 4) == (73728, 57802752, 18432) and (truoc, sau) == (57802752, 28901376)
    print("OK")
