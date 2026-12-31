import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PK = {  # quy mô (tỷ), chu kỳ bán (tháng), tháng công phát triển, xác suất khách tham chiếu
    "ô tô": (500, 18, 12, 0.5), "y tế": (300, 14, 10, 0.6), "thiết kế đồ chơi": (40, 3, 2, 0.8), "giáo dục": (60, 9, 4, 0.5),
    "giải trí": (120, 6, 8, 0.4), "quân sự": (400, 24, 6, 0.3), "kiến trúc": (90, 5, 3, 0.6), "nha khoa": (50, 4, 3, 0.7)}
TIEN_MAT_THANG, KY_SU = 12, 2


def danh_gia(pk):
    kq = []
    for ten, (quy_mo, chu_ky, phat_trien, p_ref) in pk.items():
        t = phat_trien / KY_SU + chu_ky; kq.append({"ten": ten, "thang": t, "kha_thi": t <= TIEN_MAT_THANG, "gia_tri": quy_mo * p_ref, "quy_mo": quy_mo})
    chon = max((r for r in kq if r["kha_thi"]), key=lambda r: r["gia_tri"]); return kq, chon


if __name__ == "__main__":
    kq, chon = danh_gia(PK)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for r in kq:
        ax.scatter(r["thang"], r["gia_tri"], s=r["quy_mo"], color="#1f5fbf" if r["kha_thi"] else "#bbbbbb"); ax.annotate(r["ten"], (r["thang"], r["gia_tri"]), fontsize=9)
    ax.axvline(TIEN_MAT_THANG, color="#c0392b", ls="--"); ax.set_xlabel("Tháng tới doanh thu đầu"); ax.set_ylabel("Giá trị kỳ vọng (tỷ)"); ax.set_title(f"Chọn {chon['ten']}: khả thi trong 12 tháng và giá trị kỳ vọng cao nhất")
    fig.tight_layout(); fig.savefig("sensable_mo_phong.png", dpi=100)
    lon_nhat = max(kq, key=lambda r: r["quy_mo"]); assert not lon_nhat["kha_thi"] and chon["ten"] == "kiến trúc"
    print("chọn:", chon["ten"], "| bị loại vì thời gian:", [r["ten"] for r in kq if not r["kha_thi"]]); print("OK")
