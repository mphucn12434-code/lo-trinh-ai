import copy
from typing import TypedDict


class State(TypedDict, total=False):
    noi_dung: str
    loai: str
    truong: dict
    thieu: list
    so_lan_hoi: int
    lich_su: list
    ket_qua: str


def kiem_state(cap_nhat):
    for k, v in cap_nhat.items():
        if k not in State.__annotations__:
            raise KeyError(f"khoá lạ: {k}")
        kieu = State.__annotations__[k]
        if not isinstance(v, kieu):
            raise TypeError(f"{k} phải là {kieu.__name__}")


class DoThi:
    def __init__(self, reducers=None):
        self.node, self.canh, self.dk, self.bat_dau = {}, {}, {}, None; self.reducers = reducers or {}; self.checkpoints = []

    def them_node(self, ten, ham): self.node[ten] = ham
    def them_canh(self, tu, den): self.canh[tu] = den
    def them_canh_dieu_kien(self, tu, chon): self.dk[tu] = chon

    def chay(self, state, bat_dau, max_buoc=30):
        state = copy.deepcopy(state); hien = bat_dau
        for _ in range(max_buoc):
            cap_nhat = self.node[hien](state) or {}; kiem_state(cap_nhat)
            for k, v in cap_nhat.items():
                state[k] = self.reducers[k](state.get(k), v) if k in self.reducers else v
            self.checkpoints.append((hien, copy.deepcopy(state)))
            tiep = self.dk[hien](state) if hien in self.dk else self.canh.get(hien, "END")
            if tiep == "END":
                return state
            hien = tiep
        raise RuntimeError("quá số bước")


CAN = {"hoa_don": ["so", "tong_tien"], "hop_dong": ["ben_a", "ben_b", "ngay_ky"]}


def doc_tep(s): return {"lich_su": ["đọc tệp"]}
def phan_loai(s): return {"loai": "hoa_don" if "hoá đơn" in s["noi_dung"].lower() else "hop_dong", "lich_su": ["phân loại"]}
def trich(s):
    truong = {k: v for k, v in s.get("truong", {}).items()}
    for k in CAN[s["loai"]]:
        if f"{k}:" in s["noi_dung"]:
            truong[k] = s["noi_dung"].split(f"{k}:")[1].split(";")[0].strip()
    return {"truong": truong, "lich_su": ["trích"]}
def kiem_du(s): return {"thieu": [k for k in CAN[s["loai"]] if k not in s["truong"]], "lich_su": ["kiểm"]}
def hoi_lai(s): return {"so_lan_hoi": s.get("so_lan_hoi", 0) + 1, "noi_dung": s["noi_dung"] + " ngay_ky: 2027-07-01;", "lich_su": ["hỏi lại"]}
def tong_hop(s): return {"ket_qua": f"{s['loai']}: {s['truong']} (thiếu {s['thieu']})", "lich_su": ["tổng hợp"]}


def dung():
    g = DoThi(reducers={"lich_su": lambda cu, moi: (cu or []) + moi})
    for t, h in (("doc_tep", doc_tep), ("phan_loai", phan_loai), ("trich", trich), ("kiem_du", kiem_du), ("hoi_lai", hoi_lai), ("tong_hop", tong_hop)):
        g.them_node(t, h)
    g.them_canh("doc_tep", "phan_loai"); g.them_canh("phan_loai", "trich"); g.them_canh("trich", "kiem_du"); g.them_canh("hoi_lai", "trich"); g.them_canh("tong_hop", "END")
    g.them_canh_dieu_kien("kiem_du", lambda s: "tong_hop" if not s["thieu"] or s.get("so_lan_hoi", 0) >= 2 else "hoi_lai")
    return g


if __name__ == "__main__":
    g = dung(); s = g.chay({"noi_dung": "Hợp đồng; ben_a: Đội Rồng; ben_b: CLB AI;"}, "doc_tep")
    assert s["thieu"] == [] and s["so_lan_hoi"] == 1 and s["lich_su"].count("trích") == 2 and s["ket_qua"].startswith("hop_dong")
    try:
        kiem_state({"khoa_la": 1}); raise AssertionError
    except KeyError:
        pass
    ten, cp = g.checkpoints[2]; assert ten == "trich"
    g2 = dung(); s2 = g2.chay(cp, "kiem_du"); assert s2["ket_qua"] == s["ket_qua"]
    print(s["ket_qua"]); print("OK")
