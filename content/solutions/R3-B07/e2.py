import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NHOM = {  # chi tiêu thẻ/tháng, số dư TB, tỉ lệ mua gói, churn tháng (nghìn đồng; minh hoạ)
    "dùng chính": {"chi_tieu": 8000, "so_du": 15000, "goi": 0.25, "churn": 0.015},
    "dùng phụ": {"chi_tieu": 1500, "so_du": 2000, "goi": 0.05, "churn": 0.05},
    "không hoạt động": {"chi_tieu": 0, "so_du": 200, "goi": 0.0, "churn": 0.10},
}
PHI_TRAO_DOI, CHENH_LAI_THANG, GIA_GOI, VAN_HANH, GIAN_LAN, CAC = 0.008, 0.004, 49, 12, 0.001, 350


def bien_thang(g):
    thu = g["chi_tieu"] * PHI_TRAO_DOI + g["so_du"] * CHENH_LAI_THANG + g["goi"] * GIA_GOI
    return thu - VAN_HANH - g["chi_tieu"] * GIAN_LAN


def ltv(g):
    return bien_thang(g) / g["churn"]


if __name__ == "__main__":
    for ten, g in NHOM.items():
        print(f"{ten:>16}: biên/tháng {bien_thang(g):7.1f}, LTV {ltv(g):8.0f}")
    ty_le = np.linspace(0, 1, 101); tong = []
    for p in ty_le:
        con = 1 - p; mix = {"dùng chính": p, "dùng phụ": con * 0.6, "không hoạt động": con * 0.4}
        tong.append(sum(mix[k] * ltv(NHOM[k]) for k in NHOM) / CAC)
    tong = np.array(tong); nguong = float(ty_le[np.argmax(tong >= 3)]) if (tong >= 3).any() else None
    fig, ax = plt.subplots(); ax.plot(ty_le * 100, tong); ax.axhline(3, color="#c0392b", ls="--"); ax.set_xlabel("Tỉ lệ khách dùng chính (%)"); ax.set_ylabel("LTV/CAC tổng"); ax.set_title(f"Cần từ {nguong:.0%} khách dùng chính để LTV/CAC ≥ 3"); fig.savefig("neobank.png", dpi=100)
    print(f"ngưỡng dùng chính: {nguong:.0%}")
    assert bien_thang(NHOM["không hoạt động"]) < 0 and nguong is not None and 0 < nguong < 1
    print("OK")
