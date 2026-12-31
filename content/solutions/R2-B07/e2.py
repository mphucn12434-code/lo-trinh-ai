import re

MUC = ["Executive summary", "Khách hàng và beachhead", "Đề xuất giá trị", "Sản phẩm", "Cạnh tranh", "Mô hình kinh doanh", "Thu hút khách", "Tài chính", "Đội ngũ", "Rủi ro", "Phụ lục"]
TU_CAM = ["cách mạng", "độc nhất", "không có đối thủ", "chắc chắn thành công"]


def kiem_ho_so(md):
    loi = []; tieu_de = re.findall(r"^## (.+)$", md, flags=re.M)
    for m in MUC:
        if not any(t.lower().startswith(m.lower()) for t in tieu_de):
            loi.append(f"thiếu mục: {m}")
    for i, dong in enumerate(md.splitlines(), 1):
        if dong.startswith("#") or not dong.strip():
            continue
        for cau in re.split(r"(?<=[.!?])\s+", dong):
            if re.search(r"\d", cau) and not re.search(r"\[\d+\]|theo phỏng vấn", cau, flags=re.I):
                loi.append(f"dòng {i}: số không có nguồn: {cau[:50]}")
        for tu in TU_CAM:
            if tu in dong.lower():
                loi.append(f"dòng {i}: từ cấm '{tu}'")
    es = re.search(r"## Executive summary\n(.*?)(?=\n## )", md, flags=re.S)
    if es and len(es.group(1).split()) > 350:
        loi.append("executive summary dài hơn 350 từ")
    tham_chieu = set(re.findall(r"\[(\d+)\]", md.split("## Phụ lục")[0])); muc_tltk = set(re.findall(r"^\[(\d+)\]", md, flags=re.M))
    loi += [f"[{n}] không có trong tài liệu tham khảo" for n in sorted(tham_chieu - muc_tltk, key=int)]
    return loi


TOT = "\n".join([f"## {m}\nNội dung." for m in MUC[:-1]]) + "\n## Executive summary\nKhách mất 15 phút mỗi lần tra quy chế [1]. Theo phỏng vấn 5 người, 4 người muốn trả 99 nghìn mỗi tháng.\n## Phụ lục\n[1] Phỏng vấn CLB, 12/2026."
XAU = "## Executive summary\nSản phẩm cách mạng giúp tiết kiệm 80% thời gian. Thị trường 500 tỷ [2].\n## Tài chính\nDoanh thu năm 1 là 2 tỷ.\n## Phụ lục\n[1] Nguồn."

if __name__ == "__main__":
    assert kiem_ho_so(TOT) == [], kiem_ho_so(TOT)
    loi = kiem_ho_so(XAU); print("\n".join(loi))
    assert sum(l.startswith("thiếu mục") for l in loi) == 8 and any("từ cấm" in l for l in loi) and any("[2] không có" in l for l in loi) and sum("số không có nguồn" in l for l in loi) == 2
    print("OK")
