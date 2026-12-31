import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NHOM = ["Một công cụ", "Hai công cụ", "Từ chối", "Injection", "Định dạng"]
DUNG = [1.0, 0.8, 1.0, 0.67, 1.0]


def ve_ket_qua(ten, dung, tieu_de, duong_dan, co_chu=13):
    fig, ax = plt.subplots(figsize=(7, 3.5))
    thap = min(range(len(dung)), key=lambda i: dung[i]); mau = ["#c0392b" if i == thap else "#9e9e9e" for i in range(len(dung))]
    thanh = ax.barh(ten, [d * 100 for d in dung], color=mau)
    for t, d in zip(thanh, dung):
        ax.text(t.get_width() + 1, t.get_y() + t.get_height() / 2, f"{d * 100:.0f}%", va="center", fontsize=co_chu)
    ax.set_title(tieu_de, fontsize=co_chu + 2, loc="left"); ax.set_xlabel("Tỉ lệ đúng (%)", fontsize=co_chu); ax.set_xlim(0, 115)
    ax.tick_params(labelsize=co_chu)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout(); fig.savefig(duong_dan, dpi=150); return fig


def kiem_hinh(fig, co_toi_thieu=12):
    ax = fig.axes[0]
    chu = list(ax.texts) + ax.get_xticklabels() + ax.get_yticklabels() + [ax.title, ax.xaxis.label]
    loi = []
    if any(t.get_fontsize() < co_toi_thieu for t in chu if t.get_text()):
        loi.append("chữ nhỏ hơn 12")
    if ax.spines["top"].get_visible() or ax.spines["right"].get_visible():
        loi.append("còn khung trên hoặc phải")
    if len({p.get_facecolor() for p in ax.patches}) != 2:
        loi.append("số màu cột khác 2")
    if not ax.get_xlabel():
        loi.append("thiếu nhãn trục x")
    return loi


if __name__ == "__main__":
    tot = ve_ket_qua(NHOM, DUNG, "Agent yếu nhất ở ca prompt injection (67%)", "ket_qua_tot.png")
    assert kiem_hinh(tot) == [], kiem_hinh(tot)
    xau = ve_ket_qua(NHOM, DUNG, "Kết quả", "ket_qua_xau.png", co_chu=8)
    xau.axes[0].spines["top"].set_visible(True)
    print("lỗi hình xấu:", kiem_hinh(xau)); assert len(kiem_hinh(xau)) >= 2
    print("OK")
