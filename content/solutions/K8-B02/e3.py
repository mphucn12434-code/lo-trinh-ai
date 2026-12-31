import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

n = np.arange(50, 1001, 50)
MO_HINH = {"Tuyến tính": (0.35, 0.02), "Cây": (0.5, 0.08), "Rừng": (0.45, 0.12)}


def loi(a, b):
    return a * np.exp(-b * n / 100) + 0.15


def ve():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True); duong = {}
    for ax, (ten, (a, b)) in zip(axes, MO_HINH.items()):
        hl, = ax.plot(n, loi(a, b) + 0.05, color="#9e9e9e", label="Huấn luyện"); kd, = ax.plot(n, loi(a, b), color="#1f5fbf", label="Kiểm định")
        ax.set_title(ten, fontsize=13, loc="left"); ax.set_xlabel("Số mẫu", fontsize=12); ax.tick_params(labelsize=11)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        duong = {"Huấn luyện": hl, "Kiểm định": kd}
    axes[0].set_ylabel("Lỗi (MSE)", fontsize=12); axes[0].set_ylim(0.1, 0.7)
    tot = min(MO_HINH, key=lambda k: loi(*MO_HINH[k])[-1]); i = list(MO_HINH).index(tot)
    axes[i].scatter([n[-1]], [loi(*MO_HINH[tot])[-1]], s=80, color="#c0392b", zorder=3); axes[i].annotate("tốt nhất", (n[-1], loi(*MO_HINH[tot])[-1]), xytext=(-60, 15), textcoords="offset points", fontsize=12)
    fig.legend(duong.values(), duong.keys(), loc="upper right", fontsize=11, frameon=False)
    fig.suptitle("Rừng ngẫu nhiên đạt lỗi kiểm định thấp nhất khi đủ 1000 mẫu", fontsize=14, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig("small_multiples.png", dpi=150); return fig


def kiem_small_multiples(fig):
    axes = fig.axes; loi_ = []
    if len({ax.get_ylim() for ax in axes}) != 1:
        loi_.append("ylim khác nhau")
    if len(fig.legends) + sum(1 for ax in axes if ax.get_legend()) != 1:
        loi_.append("số chú giải khác 1")
    if any(not (ax.get_title() or ax.get_title(loc="left")) for ax in axes):
        loi_.append("thiếu tiêu đề ô")
    return loi_


if __name__ == "__main__":
    fig = ve(); print("kiểm:", kiem_small_multiples(fig)); assert kiem_small_multiples(fig) == [] and len(fig.axes) == 3
    print("OK")
