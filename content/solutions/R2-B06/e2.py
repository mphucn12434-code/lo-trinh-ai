import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

GIA_DINH = {"gia": 99, "bien_doi": 19, "co_dinh": 30000, "cac": 300, "khach_moi_dau": 40}   # nghìn đồng; giả định minh hoạ, thay bằng số đo của bạn
KICH_BAN = {"thấp": {"tang": 0.02, "churn": 0.08}, "cơ sở": {"tang": 0.06, "churn": 0.05}, "cao": {"tang": 0.10, "churn": 0.03}}


def mo_hinh(gd, kb, thang=36):
    khach, tich_luy, dong = 0, 0.0, []
    for t in range(thang):
        moi = gd["khach_moi_dau"] * (1 + kb["tang"]) ** t; khach = khach * (1 - kb["churn"]) + moi
        doanh_thu = khach * gd["gia"]; chi = khach * gd["bien_doi"] + gd["co_dinh"] + moi * gd["cac"]
        tich_luy += doanh_thu - chi; dong.append(tich_luy)
    dong = np.array(dong); loi_thang = np.diff(dong, prepend=0.0)
    hoa_von = int(np.argmax(loi_thang > 0)) + 1 if (loi_thang > 0).any() else None   # tháng đầu có lãi tháng
    return {"tich_luy": dong, "hoa_von_thang": hoa_von, "von_can": float(-dong.min()), "khach_cuoi": khach}


if __name__ == "__main__":
    kq = {ten: mo_hinh(GIA_DINH, kb) for ten, kb in KICH_BAN.items()}
    fig, ax = plt.subplots()
    for ten, r in kq.items():
        ax.plot(range(1, 37), r["tich_luy"] / 1000, label=f"{ten}: hoà vốn tháng {r['hoa_von_thang']}, vốn {r['von_can'] / 1000:,.0f} triệu")
    ax.axhline(0, color="gray", lw=0.8); ax.set_xlabel("Tháng"); ax.set_ylabel("Dòng tiền tích luỹ (triệu)"); ax.legend(fontsize=8); ax.set_title("Ba kịch bản 36 tháng"); fig.savefig("tai_chinh_36.png", dpi=100)
    print("giả định:", GIA_DINH)
    for ten, r in kq.items():
        print(f"{ten}: hoà vốn tháng {r['hoa_von_thang']}, vốn cần {r['von_can']:,.0f} nghìn, khách cuối {r['khach_cuoi']:.0f}")
    assert kq["cao"]["hoa_von_thang"] < kq["cơ sở"]["hoa_von_thang"] <= (kq["thấp"]["hoa_von_thang"] or 99)
    assert kq["thấp"]["von_can"] > kq["cơ sở"]["von_can"] > kq["cao"]["von_can"]
    print("OK")
