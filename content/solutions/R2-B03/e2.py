TIEU_CHI = ["có tiền", "tiếp cận", "lý do mua", "giao trọn", "cạnh tranh yếu", "lan toả", "hợp đội"]
PHAN_KHUC = {   # điểm 7 tiêu chí, số khách tiềm năng, tỉ lệ chuyển đổi, giá trị/khách/năm (triệu đồng)
    "CLB sinh viên tổ chức hackathon": ([4, 5, 4, 5, 4, 4, 5], 300, 0.3, 5),
    "Trường đại học (phòng CTSV)": ([5, 3, 3, 4, 3, 5, 4], 240, 0.1, 60),
    "Doanh nghiệp tổ chức sự kiện": ([5, 2, 4, 3, 2, 3, 2], 5000, 0.05, 200),
    "Giáo viên THPT": ([2, 4, 2, 4, 4, 3, 4], 20000, 0.02, 1),
    "Trung tâm tiếng Anh": ([4, 3, 3, 3, 3, 2, 3], 3000, 0.05, 30),
    "Ban tổ chức cuộc thi toàn quốc": ([5, 2, 5, 3, 3, 4, 4], 30, 0.2, 150),
}
TAM_MIN, TAM_MAX = 200, 20000   # triệu đồng/năm: đủ lớn để đáng làm, đủ nhỏ để thắng được


def phan_tich(pk):
    kq = []
    for ten, (diem, so_khach, ti_le, gia_tri) in pk.items():
        tam = so_khach * ti_le * gia_tri; ghi_chu = "TAM quá nhỏ" if tam < TAM_MIN else "quá lớn để thắng sớm" if tam > TAM_MAX else ""
        kq.append({"ten": ten, "diem": sum(diem) / len(diem), "tam": tam, "ghi_chu": ghi_chu})
    hop_le = [r for r in kq if not r["ghi_chu"]]; beachhead = max(hop_le, key=lambda r: r["diem"]) if hop_le else None
    return sorted(kq, key=lambda r: -r["diem"]), beachhead


if __name__ == "__main__":
    bang, bh = phan_tich(PHAN_KHUC)
    print("| phân khúc | điểm TB | TAM (triệu/năm) | ghi chú |\n|---|---|---|---|")
    for r in bang:
        print(f"| {r['ten']} | {r['diem']:.2f} | {r['tam']:,.0f} | {r['ghi_chu']} |")
    print("beachhead đề xuất:", bh["ten"])
    dn = next(r for r in bang if r["ten"].startswith("Doanh nghiệp")); assert dn["ghi_chu"] == "quá lớn để thắng sớm"
    assert bh["ten"] == "CLB sinh viên tổ chức hackathon" and next(r for r in bang if r["ten"].startswith("Giáo viên"))["tam"] == 400
    print("OK")
