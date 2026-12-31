import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

TAI_LIEU = {
    "quy_che_doi": "Mỗi đội thi có từ hai đến năm thành viên. Mỗi thành viên chỉ được tham gia một đội. Đội trưởng chịu trách nhiệm nộp bài. Thành viên phải là sinh viên đang theo học.",
    "lich_trinh": "Vòng loại mở đơn tháng ba. Vòng chung kết diễn ra trong bốn mươi tám giờ tại trường. Lễ trao giải tổ chức ngay sau chung kết. Lịch có thể đổi và sẽ thông báo qua email.",
    "tieu_chi_cham": "Ban giám khảo chấm theo bốn tiêu chí: ý tưởng, kỹ thuật, demo và trình bày. Mỗi tiêu chí tối đa hai mươi lăm điểm. Điểm demo tính cả độ ổn định. Bài nộp trễ bị trừ mười điểm.",
    "nop_bai": "Bài nộp gồm link repo công khai, video demo ba phút và slide. Repo phải có README ghi cách chạy. Video tải lên YouTube ở chế độ không công khai. Hạn nộp là hai mươi giờ ngày cuối.",
    "quy_dinh_mo_hinh": "Được dùng mô hình có sẵn và API nếu ghi rõ nguồn và giấy phép. Không được dùng mã của đội khác. Khoá API phải đặt trong biến môi trường. Dữ liệu cá nhân phải được ẩn danh.",
}
CAU_HOI = [("một đội tối đa bao nhiêu người", "quy_che_doi"), ("vòng chung kết kéo dài bao lâu", "lich_trinh"), ("bài nộp trễ bị trừ bao nhiêu điểm", "tieu_chi_cham"),
           ("video demo dài bao nhiêu", "nop_bai"), ("khoá API đặt ở đâu", "quy_dinh_mo_hinh"), ("mỗi tiêu chí tối đa bao nhiêu điểm", "tieu_chi_cham"),
           ("hạn nộp bài là mấy giờ", "nop_bai"), ("ai chịu trách nhiệm nộp bài", "quy_che_doi"), ("lịch thay đổi được báo qua đâu", "lich_trinh"), ("có được dùng mô hình có sẵn không", "quy_dinh_mo_hinh")]


class ChiMuc:
    def __init__(self, kich_thuoc, overlap):
        self.doan, self.nguon = [], []
        for ten, vb in TAI_LIEU.items():
            tu = vb.split(); buoc = max(1, kich_thuoc - overlap)
            for i in range(0, max(len(tu) - overlap, 1), buoc):
                self.doan.append(" ".join(tu[i:i + kich_thuoc])); self.nguon.append(ten)
        self.vec = TfidfVectorizer().fit(self.doan); self.M = self.vec.transform(self.doan); self.nguon = np.array(self.nguon)

    def truy_hoi(self, cau_hoi, k=3, nguon=None):
        diem = (self.M @ self.vec.transform([cau_hoi]).T).toarray()[:, 0]
        if nguon is not None:
            diem = np.where(self.nguon == nguon, diem, -np.inf)
        return [(self.doan[i], self.nguon[i]) for i in np.argsort(-diem)[:k] if np.isfinite(diem[i])]


if __name__ == "__main__":
    bang = {}
    for kt in (6, 12, 24, 48):
        cm = ChiMuc(kt, kt // 3)
        r3 = np.mean([ng in {x[1] for x in cm.truy_hoi(q)} for q, ng in CAU_HOI]); do_dai = np.mean([sum(len(d.split()) for d, _ in cm.truy_hoi(q)) for q, _ in CAU_HOI])
        bang[kt] = (r3, do_dai); print(f"kích thước {kt}: recall@3 {r3:.2f}, từ trong ngữ cảnh {do_dai:.0f}")
    assert max(v[0] for v in bang.values()) >= 0.8 and bang[48][1] > bang[6][1]
    loc = ChiMuc(12, 4).truy_hoi("điểm", 3, nguon="nop_bai"); assert loc and all(ng == "nop_bai" for _, ng in loc)
    print("OK")
