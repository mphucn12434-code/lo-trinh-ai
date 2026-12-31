import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

QUY_CHE = {"quy_che_doi": "Mỗi đội thi có từ hai đến năm thành viên. Đội trưởng chịu trách nhiệm nộp bài.",
           "tieu_chi_cham": "Ban giám khảo chấm theo bốn tiêu chí: ý tưởng, kỹ thuật, demo và trình bày. Bài nộp trễ bị trừ mười điểm.",
           "nop_bai": "Bài nộp gồm link repo công khai, video demo ba phút và slide. Hạn nộp là hai mươi giờ ngày cuối.",
           "quy_dinh_mo_hinh": "Được dùng mô hình có sẵn và API nếu ghi rõ nguồn. Khoá API phải đặt trong biến môi trường."}
LICH = {("H1-301", "2027-07-02"): "trống", ("H1-301", "2027-07-03"): "đã đặt"}; THOI_TIET = {"2027-07-02": "mưa", "2027-07-03": "nắng"}
STOP = "là gì có không bao nhiêu của và được ở đâu ai nào thế còn mấy".split()
DOAN, NGUON = list(QUY_CHE.values()), list(QUY_CHE); VEC = TfidfVectorizer(stop_words=STOP).fit(DOAN); M = VEC.transform(DOAN)
NGUONG = 0.2


def truy_hoi(cau):
    diem = (M @ VEC.transform([cau]).T).toarray()[:, 0]; i = int(diem.argmax()); return (DOAN[i], NGUON[i], float(diem[i]))


def lich_phong(phong, ngay): return LICH.get((phong, ngay), "không có dữ liệu")
def thoi_tiet(ngay): return THOI_TIET.get(ngay, "không có dự báo")


def agent(cau):
    vet, phan = [], []; c = cau.lower()
    import re
    phong = re.search(r"h\d-\d{3}", c); ngay = re.search(r"\d{4}-\d{2}-\d{2}", c)
    if phong and ngay:
        vet.append("lich_phong"); phan.append(f"phòng {phong.group(0).upper()} ngày {ngay.group(0)}: {lich_phong(phong.group(0).upper(), ngay.group(0))}")
    if ("mưa" in c or "thời tiết" in c or "nắng" in c) and ngay:
        vet.append("thoi_tiet"); phan.append(f"thời tiết {ngay.group(0)}: {thoi_tiet(ngay.group(0))}")
    if not phan:
        vet.append("truy_hoi"); doan, nguon, diem = truy_hoi(cau)
        phan.append(f"{doan} [{nguon}]" if diem >= NGUONG else "không có thông tin trong tài liệu, hãy hỏi ban tổ chức")
    return "; ".join(phan), vet


CA = [("đội tôi 6 người được không", "hai đến năm", ["truy_hoi"]), ("phòng H1-301 ngày 2027-07-02 có trống không", "trống", ["lich_phong"]),
      ("phòng H1-301 ngày 2027-07-02 trống không và có mưa không", "mưa", ["lich_phong", "thoi_tiet"]), ("giải thưởng tiền mặt bao nhiêu", "không có thông tin", ["truy_hoi"]),
      ("nộp trễ bị trừ bao nhiêu", "mười điểm", ["truy_hoi"]), ("video demo dài bao nhiêu", "ba phút", ["truy_hoi"]), ("khoá API để ở đâu", "biến môi trường", ["truy_hoi"]),
      ("ai chịu trách nhiệm nộp bài", "Đội trưởng", ["truy_hoi"]), ("ngày 2027-07-03 thời tiết thế nào", "nắng", ["thoi_tiet"]), ("phòng H1-301 ngày 2027-07-03 còn không", "đã đặt", ["lich_phong"]),
      ("có được dùng API ngoài không", "mô hình có sẵn", ["truy_hoi"]), ("món ăn trưa là gì", "không có thông tin", ["truy_hoi"])]

if __name__ == "__main__":
    dung_tl, dung_vet = 0, 0
    for cau, mong, vet_mong in CA:
        tl, vet = agent(cau); dung_tl += mong.lower() in tl.lower(); dung_vet += vet == vet_mong
    print(f"đúng câu trả lời {dung_tl}/12, đúng vết công cụ {dung_vet}/12; ví dụ: {agent(CA[2][0])[0]}")
    assert dung_tl / 12 >= 0.8 and dung_vet / 12 >= 0.8
    print("OK")
