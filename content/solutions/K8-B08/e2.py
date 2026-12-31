import signal
from collections import Counter


class NganSach:
    def __init__(self, moi_phut=5, ky_tu_toi_da=2000, token_ra_toi_da=500, token_ngay=3000, timeout_s=1):
        self.moi_phut, self.ky_tu, self.token_ra, self.token_ngay, self.timeout_s = moi_phut, ky_tu_toi_da, token_ra_toi_da, token_ngay, timeout_s
        self.lich_su, self.da_dung, self.ly_do = {}, {}, Counter()

    def tu_choi(self, ly_do):
        self.ly_do[ly_do] += 1; return ly_do

    def kiem_truoc(self, khoa, dau_vao, bay_gio):
        if len(dau_vao) > self.ky_tu:
            return self.tu_choi("đầu vào quá dài")
        ls = [t for t in self.lich_su.get(khoa, []) if bay_gio - t < 60]
        if len(ls) >= self.moi_phut:
            self.lich_su[khoa] = ls; return self.tu_choi("quá số yêu cầu mỗi phút")
        if self.da_dung.get(khoa, 0) >= self.token_ngay:
            return self.tu_choi("hết ngân sách ngày")
        self.lich_su[khoa] = ls + [bay_gio]; return None

    def goi_mo_hinh(self, ham, *a):
        def het(s, f): raise TimeoutError
        cu = signal.signal(signal.SIGALRM, het); signal.alarm(self.timeout_s)
        try:
            ra = ham(*a)
        except TimeoutError:
            return None, self.tu_choi("mô hình quá thời gian")
        finally:
            signal.alarm(0); signal.signal(signal.SIGALRM, cu)
        tu = ra.split()
        if len(tu) > self.token_ra:
            ra = " ".join(tu[:self.token_ra]) + " [cắt]"; self.ly_do["đầu ra bị cắt"] += 1
        return ra, None

    def ghi_sau(self, khoa, so_token):
        self.da_dung[khoa] = self.da_dung.get(khoa, 0) + so_token


def mo_hinh_treo(x):
    while True:
        pass


if __name__ == "__main__":
    ns = NganSach()
    kq = [ns.kiem_truoc("rong", "hỏi", bay_gio=i) for i in range(7)]; assert kq.count("quá số yêu cầu mỗi phút") == 2
    assert ns.kiem_truoc("rong", "x" * 5000, bay_gio=100) == "đầu vào quá dài"
    assert ns.goi_mo_hinh(mo_hinh_treo, "x")[1] == "mô hình quá thời gian"
    ra, _ = ns.goi_mo_hinh(lambda x: " ".join(["từ"] * 600), "x"); assert ra.endswith("[cắt]") and len(ra.split()) == 501
    for i in range(10):
        if ns.kiem_truoc("ho", "hỏi", bay_gio=1000 + i * 20) is None:
            ns.ghi_sau("ho", 400)
    assert ns.ly_do["hết ngân sách ngày"] >= 1
    for ly_do, n in ns.ly_do.items():
        print(f"{ly_do}: {n}")
    print("OK")
