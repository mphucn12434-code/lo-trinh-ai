class DoThi:
    def __init__(self):
        self.node, self.canh, self.dk, self.bat_dau = {}, {}, {}, None

    def them_node(self, ten, ham): self.node[ten] = ham
    def them_canh(self, tu, den): self.canh[tu] = den
    def them_canh_dieu_kien(self, tu, chon): self.dk[tu] = chon
    def dat_bat_dau(self, ten): self.bat_dau = ten

    def chay(self, state, max_buoc=50):
        state = dict(state); hien = self.bat_dau; duong = []
        for _ in range(max_buoc):
            duong.append(hien); state.update(self.node[hien](state) or {})
            tiep = self.dk[hien](state) if hien in self.dk else self.canh.get(hien, "END")
            if tiep == "END":
                return state, duong
            hien = tiep
        raise RuntimeError("quá số bước")


def phan_loai(s): return {"la_spam": "trúng thưởng" in s["email"].lower()}
def soan(s): return {"ban_nhap": f"Chào bạn, về việc: {s['email'][:30]} (bản {s['so_lan_sua'] + 1})", "so_lan_sua": s["so_lan_sua"] + 1}
def kiem_tra(s): return {"dat_yeu_cau": s["so_lan_sua"] >= s["can_lan"]}
def gui(s): return {"da_gui": True}


def dung_do_thi():
    g = DoThi()
    for ten, ham in (("phan_loai", phan_loai), ("soan", soan), ("kiem_tra", kiem_tra), ("gui", gui)):
        g.them_node(ten, ham)
    g.dat_bat_dau("phan_loai")
    g.them_canh_dieu_kien("phan_loai", lambda s: "END" if s["la_spam"] else "soan")
    g.them_canh("soan", "kiem_tra")
    g.them_canh_dieu_kien("kiem_tra", lambda s: "gui" if s["dat_yeu_cau"] or s["so_lan_sua"] >= 3 else "soan")
    g.them_canh("gui", "END")
    return g


if __name__ == "__main__":
    g = dung_do_thi(); goc = {"so_lan_sua": 0, "dat_yeu_cau": False}
    s1, d1 = g.chay({**goc, "email": "Bạn đã TRÚNG THƯỞNG xe máy", "can_lan": 1}); assert d1 == ["phan_loai"] and "da_gui" not in s1
    s2, d2 = g.chay({**goc, "email": "Hỏi về hạn nộp bài hackathon", "can_lan": 2}); assert d2 == ["phan_loai", "soan", "kiem_tra", "soan", "kiem_tra", "gui"] and s2["da_gui"]
    s3, d3 = g.chay({**goc, "email": "Câu hỏi rất khó", "can_lan": 99}); assert s3["so_lan_sua"] == 3 and d3[-1] == "gui" and d3.count("soan") == 3
    print("đường đi kịch bản 2:", " -> ".join(d2)); print("OK")
