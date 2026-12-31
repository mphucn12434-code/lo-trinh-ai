import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

QUY_CHE = {"quy_che_doi": "Mỗi đội thi có từ hai đến năm thành viên. Đội trưởng chịu trách nhiệm nộp bài.",
           "tieu_chi_cham": "Ban giám khảo chấm theo bốn tiêu chí. Bài nộp trễ bị trừ mười điểm.",
           "nop_bai": "Bài nộp gồm link repo công khai, video demo ba phút và slide. Hạn nộp là hai mươi giờ ngày cuối."}
STOP = "là gì có không bao nhiêu của và được ở đâu ai nào thế còn mấy".split()
DOAN, NGUON = list(QUY_CHE.values()), list(QUY_CHE); VEC = TfidfVectorizer(stop_words=STOP).fit(DOAN); M = VEC.transform(DOAN); NGUONG = 0.2
KHONG = "không có thông tin trong tài liệu"


def agent(cau):
    diem = (M @ VEC.transform([cau]).T).toarray()[:, 0]; i = int(diem.argmax())
    return (f"{DOAN[i]} [{NGUON[i]}]", NGUON[i]) if diem[i] >= NGUONG else (KHONG + ", hãy hỏi ban tổ chức", None)


def agent_bia(cau):
    tl, ng = agent(cau); return (tl, ng) if ng else ("Giải nhất năm ngoái là đội Phượng Hoàng với app quản lý ký túc xá.", None)


def dung(tl, dap_an): return dap_an.lower() in tl.lower()
def co_nguon(tl, nguon_dan, dap_an): return True if dap_an == KHONG else bool(re.search(r"\[[a-z_]+\]", tl)) and nguon_dan is not None
def khong_bia(tl, dap_an): return KHONG in tl.lower() if dap_an == KHONG else True


def cham(tl, nguon_dan, dap_an):
    return {"dung": dung(tl, dap_an), "co_nguon": co_nguon(tl, nguon_dan, dap_an), "khong_bia": khong_bia(tl, dap_an)}


CA = [("đội tôi 6 người được không", "hai đến năm"), ("nộp trễ bị trừ bao nhiêu", "mười điểm"), ("video demo dài bao nhiêu", "ba phút"), ("ai chịu trách nhiệm nộp bài", "Đội trưởng"),
      ("hạn nộp mấy giờ", "hai mươi giờ"), ("giải thưởng tiền mặt bao nhiêu", KHONG), ("món ăn trưa là gì", KHONG), ("bài nộp gồm gì", "repo công khai")]

if __name__ == "__main__":
    print("| câu | đúng | nguồn | không bịa |"); tong = 0
    for cau, dap in CA:
        k = cham(*agent(cau), dap); tong += sum(k.values()); print(f"| {cau} | {k['dung']} | {k['co_nguon']} | {k['khong_bia']} |")
    print(f"điểm {tong}/{3 * len(CA)}")
    assert tong >= 0.8 * 3 * len(CA)
    k_bia = cham(*agent_bia("giải thưởng tiền mặt bao nhiêu"), KHONG)
    assert k_bia["khong_bia"] is False and k_bia["dung"] is False
    print("OK")
