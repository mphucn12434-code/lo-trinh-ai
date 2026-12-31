import json
import random

random.seed(0)
GHI_CHU = "Giới hạn của hàm số tại một điểm. Đạo hàm là tốc độ biến thiên tức thời. Quy tắc L'Hôpital cho dạng 0/0. Tích phân xác định là diện tích có dấu."


def llm_gia(prompt, hong=0.3):
    if "Trích các khái niệm" in prompt:
        kn = ["giới hạn", "đạo hàm", "quy tắc L'Hôpital", "tích phân xác định"]
        return json.dumps(kn, ensure_ascii=False) if random.random() > hong else "Các khái niệm: " + ", ".join(kn)
    kn = prompt.split("khái niệm: ")[1].split("\n")[0]
    return json.dumps({"cau_hoi": f"{kn} là gì?", "dap_an": f"{kn} ..."}, ensure_ascii=False) if random.random() > hong else f"Câu hỏi: {kn} là gì?"


def goi_json(prompt, kiem, llm, thu_lai=1):
    loi = None
    for lan in range(thu_lai + 1):
        ra = llm(prompt if lan == 0 else prompt + f"\nLần trước lỗi: {loi}. Chỉ trả về JSON hợp lệ, không chữ thừa.")
        try:
            du_lieu = json.loads(ra); kiem(du_lieu); return du_lieu, lan
        except (json.JSONDecodeError, AssertionError) as e:
            loi = str(e) or type(e).__name__
    return None, thu_lai + 1


def sinh_cau_hoi(ghi_chu, llm, thu_lai):
    kn, _ = goi_json(f"Trích các khái niệm trong ghi chú sau thành mảng JSON các chuỗi:\n{ghi_chu}", lambda d: (_ for _ in ()).throw(AssertionError("không phải mảng")) if not isinstance(d, list) else None, llm, thu_lai)
    if kn is None:
        return None
    cau = []
    for k in kn:
        c, _ = goi_json(f"Sinh một câu hỏi ôn tập và đáp án ngắn cho khái niệm: {k}\nTrả về JSON có khoá cau_hoi và dap_an.", lambda d: None if {"cau_hoi", "dap_an"} <= set(d) else (_ for _ in ()).throw(AssertionError("thiếu khoá")), llm, thu_lai)
        if c is None:
            return None
        cau.append(c)
    assert len(cau) == len(kn); return cau


if __name__ == "__main__":
    kq = {}
    for thu_lai in (0, 1):
        random.seed(1); thanh_cong = sum(sinh_cau_hoi(GHI_CHU, llm_gia, thu_lai) is not None for _ in range(100)); kq[thu_lai] = thanh_cong / 100
        print(f"thử lại {thu_lai} lần: thành công {kq[thu_lai]:.0%}")
    random.seed(2); mau = sinh_cau_hoi(GHI_CHU, lambda p: llm_gia(p, hong=0), 0); print(mau[0])
    assert kq[1] > kq[0] + 0.2 and len(mau) == 4
    print("OK")
