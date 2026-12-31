import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

TAI_LIEU = {
    "quy_che_doi": "Mỗi đội thi có từ hai đến năm thành viên. Mỗi thành viên chỉ được tham gia một đội. Đội trưởng chịu trách nhiệm nộp bài. Thành viên phải là sinh viên đang theo học.",
    "lich_trinh": "Vòng loại mở đơn tháng ba. Vòng chung kết diễn ra trong bốn mươi tám giờ tại trường. Lễ trao giải tổ chức ngay sau chung kết. Lịch có thể đổi và sẽ thông báo qua email.",
    "tieu_chi_cham": "Ban giám khảo chấm theo bốn tiêu chí: ý tưởng, kỹ thuật, demo và trình bày. Mỗi tiêu chí tối đa hai mươi lăm điểm. Điểm demo tính cả độ ổn định. Bài nộp trễ bị trừ mười điểm.",
    "nop_bai": "Bài nộp gồm link repo công khai, video demo ba phút và slide. Repo phải có README ghi cách chạy. Video tải lên YouTube ở chế độ không công khai. Hạn nộp là hai mươi giờ ngày cuối.",
    "quy_dinh_mo_hinh": "Được dùng mô hình có sẵn và API nếu ghi rõ nguồn và giấy phép. Không được dùng mã của đội khác. Khoá API phải đặt trong biến môi trường. Dữ liệu cá nhân phải được ẩn danh.",
}


def cat_doan(van_ban, kich_thuoc=12, overlap=4):
    tu = van_ban.split(); buoc = kich_thuoc - overlap
    return [" ".join(tu[i:i + kich_thuoc]) for i in range(0, max(len(tu) - overlap, 1), buoc)]


class ChiMuc:
    def __init__(self):
        self.doan, self.nguon = [], []

    def them_tai_lieu(self, ten, van_ban, **cat):
        for d in cat_doan(van_ban, **cat):
            self.doan.append(d); self.nguon.append(ten)
        self.vec = TfidfVectorizer().fit(self.doan); self.M = self.vec.transform(self.doan)

    def truy_hoi(self, cau_hoi, k=3):
        diem = (self.M @ self.vec.transform([cau_hoi]).T).toarray()[:, 0]
        return [(self.doan[i], float(diem[i]), self.nguon[i]) for i in np.argsort(-diem)[:k]]


def tra_loi(chi_muc, cau_hoi, k=3):
    ngu_canh = "\n".join(f"[{ng}] {d}" for d, _, ng in chi_muc.truy_hoi(cau_hoi, k))
    return f"Dựa vào các đoạn sau, trả lời ngắn gọn và dẫn nguồn trong ngoặc vuông.\n{ngu_canh}\nCâu hỏi: {cau_hoi}\nTrả lời:"


CAU_HOI = [("một đội tối đa bao nhiêu người", "quy_che_doi"), ("vòng chung kết kéo dài bao lâu", "lich_trinh"), ("bài nộp trễ bị trừ bao nhiêu điểm", "tieu_chi_cham"),
           ("video demo dài bao nhiêu", "nop_bai"), ("khoá API đặt ở đâu", "quy_dinh_mo_hinh"), ("mỗi tiêu chí tối đa bao nhiêu điểm", "tieu_chi_cham"),
           ("hạn nộp bài là mấy giờ", "nop_bai"), ("ai chịu trách nhiệm nộp bài", "quy_che_doi"), ("lịch thay đổi được báo qua đâu", "lich_trinh"), ("có được dùng mô hình có sẵn không", "quy_dinh_mo_hinh")]

if __name__ == "__main__":
    cm = ChiMuc()
    for ten, vb in TAI_LIEU.items():
        cm.them_tai_lieu(ten, vb)
    assert cat_doan("a b c d e f g h", 4, 2) == ["a b c d", "c d e f", "e f g h"]
    r1 = np.mean([cm.truy_hoi(q, 1)[0][2] == ng for q, ng in CAU_HOI]); r3 = np.mean([ng in {x[2] for x in cm.truy_hoi(q, 3)} for q, ng in CAU_HOI])
    print(f"recall@1 {r1:.2f}, recall@3 {r3:.2f}\n" + tra_loi(cm, CAU_HOI[0][0])[:200] + "...")
    assert r3 >= 0.8
    print("OK")
