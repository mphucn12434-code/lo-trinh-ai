import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAM = np.arange(1, 11)


def sme():
    return 0.2 + 0.15 * (NAM - 1)          # tỷ đồng mỗi năm, dương và tuyến tính


def ide():
    dt = np.where(NAM <= 3, -1.0, 0.5 * 1.6 ** (NAM - 4)); return dt


def chi_so(dong_tien):
    tl = np.cumsum(dong_tien); hoa_von = int(NAM[np.argmax(tl >= 0)]) if (tl >= 0).any() else None
    return {"hoa_von_nam": hoa_von, "von_can": float(-min(tl.min(), 0)), "tich_luy_10": float(tl[-1])}, tl


if __name__ == "__main__":
    cs_s, tl_s = chi_so(sme()); cs_i, tl_i = chi_so(ide())
    fig, ax = plt.subplots(); ax.plot(NAM, tl_s, marker="o", label="SME"); ax.plot(NAM, tl_i, marker="s", label="IDE"); ax.axhline(0, color="gray", lw=0.8)
    ax.set_xlabel("Năm"); ax.set_ylabel("Dòng tiền tích luỹ (tỷ đồng, minh hoạ)"); ax.set_title("IDE lỗ sâu rồi vượt xa SME"); ax.legend(); fig.savefig("sme_ide.png", dpi=100)
    print("SME", cs_s); print("IDE", cs_i)
    assert cs_i["von_can"] > cs_s["von_can"] and cs_i["hoa_von_nam"] > cs_s["hoa_von_nam"] and cs_i["tich_luy_10"] > cs_s["tich_luy_10"]
    print("OK")
