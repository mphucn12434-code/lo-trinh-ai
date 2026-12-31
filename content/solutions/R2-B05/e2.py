MO_HINH = {  # giá/tháng tương đương, chi phí biến đổi/khách/tháng, churn tháng, CAC (nghìn đồng)
    "thuê bao tháng": {"gia": 99, "bien_doi": 19, "churn": 0.05, "cac": 600},
    "trả theo lượt": {"gia": 60, "bien_doi": 25, "churn": 0.12, "cac": 150},
    "giấy phép năm": {"gia": 150, "bien_doi": 19, "churn": 0.02, "cac": 2500},
}


def kinh_te(m):
    bien = m["gia"] - m["bien_doi"]; ltv = bien / m["churn"]; ty_le = ltv / m["cac"]; hoan_von = m["cac"] / bien
    doanh_thu_nam1 = sum(100 * (1 - m["churn"]) ** t * m["gia"] for t in range(12))
    return {"bien": bien, "ltv": ltv, "ltv_cac": ty_le, "hoan_von_thang": hoan_von, "doanh_thu_nam1": doanh_thu_nam1, "canh_bao": ty_le < 3}


if __name__ == "__main__":
    kq = {ten: kinh_te(m) for ten, m in MO_HINH.items()}
    print("| mô hình | biên/tháng | LTV | LTV/CAC | hoàn vốn (tháng) | doanh thu năm 1 (100 khách) | cảnh báo |\n|---|---|---|---|---|---|---|")
    for ten, r in kq.items():
        print(f"| {ten} | {r['bien']} | {r['ltv']:.0f} | {r['ltv_cac']:.1f} | {r['hoan_von_thang']:.1f} | {r['doanh_thu_nam1']:,.0f} | {'x' if r['canh_bao'] else ''} |")
    tot = max(kq, key=lambda k: kq[k]["ltv_cac"]); print("đề xuất:", tot)
    assert abs(kq["thuê bao tháng"]["ltv"] - 80 * 20) < 1e-9 and kq["trả theo lượt"]["canh_bao"] and kq["giấy phép năm"]["canh_bao"]
    print("OK")
