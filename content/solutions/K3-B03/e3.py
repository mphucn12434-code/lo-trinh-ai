def dfs_ngan_nhat(ke, dau, cuoi):
    """Duyệt theo chiều sâu mọi đường không lặp nút; trả về (tổng trọng số nhỏ nhất, đường)."""
    tot = [float("inf"), None]

    def di(nut, duong, tong):
        if nut == cuoi:
            if tong < tot[0]:
                tot[0], tot[1] = tong, duong
            return
        for ke_tiep, phut in ke[nut].items():
            if ke_tiep not in duong and tong + phut < tot[0]:   # tránh chu trình và cắt nhánh
                di(ke_tiep, duong + [ke_tiep], tong + phut)

    di(dau, [dau], 0)
    return tot[0], tot[1]


def tao_do_thi(canh):
    ke = {}
    for a, b, phut in canh:
        ke.setdefault(a, {})[b] = phut
        ke.setdefault(b, {})[a] = phut
    return ke


CANH = [("cong", "thu-vien", 2), ("thu-vien", "phong-lab", 9), ("cong", "cang-tin", 4),
        ("cang-tin", "san", 1), ("san", "phong-lab", 2), ("phong-lab", "ky-tuc", 3)]

if __name__ == "__main__":
    ke = tao_do_thi(CANH)
    phut, duong = dfs_ngan_nhat(ke, "cong", "ky-tuc")
    print(phut, "phút:", " -> ".join(duong))
    assert (phut, duong) == (10, ["cong", "cang-tin", "san", "phong-lab", "ky-tuc"])
    it_canh = ["cong", "thu-vien", "phong-lab", "ky-tuc"]
    assert sum(ke[a][b] for a, b in zip(it_canh, it_canh[1:])) == 14
    assert dfs_ngan_nhat(ke, "cong", "cong") == (0, ["cong"])
    print("OK")
