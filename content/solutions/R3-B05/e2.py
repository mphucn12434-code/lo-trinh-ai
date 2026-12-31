CHUYEN = {"tao": {"uy_quyen", "that_bai"}, "uy_quyen": {"bu_tru", "that_bai"}, "bu_tru": {"quyet_toan"}, "quyet_toan": {"hoan_tien"}, "that_bai": set(), "hoan_tien": set()}


class SoCai:
    def __init__(self):
        self.gd, self.idem, self.dem = {}, {}, 0

    def tao(self, khoa_idem, so_tien):
        if khoa_idem in self.idem:
            return self.gd[self.idem[khoa_idem]]
        self.dem += 1; gid = f"gd{self.dem}"; self.gd[gid] = {"id": gid, "so_tien": so_tien, "trang_thai": "tao"}; self.idem[khoa_idem] = gid; return self.gd[gid]

    def chuyen(self, gid, moi):
        cu = self.gd[gid]["trang_thai"]
        if moi not in CHUYEN[cu]:
            raise ValueError(f"không được chuyển {cu} -> {moi}")
        self.gd[gid]["trang_thai"] = moi


def doi_soat(so_cai, bao_cao_mang):
    noi_bo = {g["id"]: g["so_tien"] for g in so_cai.gd.values() if g["trang_thai"] in ("bu_tru", "quyet_toan")}
    mang = {b["id"]: b["so_tien"] for b in bao_cao_mang}; lech = []
    for gid in noi_bo.keys() - mang.keys():
        lech.append(("thiếu ở mạng thẻ", gid))
    for gid in mang.keys() - noi_bo.keys():
        lech.append(("thiếu ở sổ nội bộ", gid))
    for gid in noi_bo.keys() & mang.keys():
        if noi_bo[gid] != mang[gid]:
            lech.append(("lệch số tiền", gid))
    return sorted(lech)


if __name__ == "__main__":
    s = SoCai(); a = s.tao("k1", 100); assert s.tao("k1", 100) is a and s.dem == 1
    s.chuyen(a["id"], "uy_quyen"); s.chuyen(a["id"], "bu_tru"); s.chuyen(a["id"], "quyet_toan")
    b = s.tao("k2", 200); s.chuyen(b["id"], "uy_quyen"); s.chuyen(b["id"], "bu_tru")
    c = s.tao("k3", 300); s.chuyen(c["id"], "uy_quyen"); s.chuyen(c["id"], "bu_tru")
    try:
        s.chuyen(c["id"], "hoan_tien"); raise AssertionError
    except ValueError:
        pass
    bao_cao = [{"id": "gd1", "so_tien": 100}, {"id": "gd2", "so_tien": 250}, {"id": "gd9", "so_tien": 50}]
    lech = doi_soat(s, bao_cao); print(lech)
    assert lech == [("lệch số tiền", "gd2"), ("thiếu ở mạng thẻ", "gd3"), ("thiếu ở sổ nội bộ", "gd9")]
    print("OK")
