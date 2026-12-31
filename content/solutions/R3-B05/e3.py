import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(11); gia_tri = rng.lognormal(np.log(120_000), 1.0, 2000)   # đồng
A, B = 0.02, 2_000      # thẻ: 2% + 2 000 đồng (minh hoạ, tra biểu phí thật khi dùng)
C_QR = 0.005            # QR: 0,5% (minh hoạ)


def phi_the(v): return A * v + B
def phi_qr(v): return C_QR * v


if __name__ == "__main__":
    nhom = np.digitize(gia_tri, [50_000, 500_000]); ten = ["<50k", "50k–500k", ">500k"]
    for i, t in enumerate(ten):
        v = gia_tri[nhom == i]; print(f"{t:>9}: {len(v):4d} gd, phí thẻ TB {phi_the(v).mean() / v.mean():.2%}, phí QR TB {phi_qr(v).mean() / v.mean():.2%}")
    hoa_von = None if C_QR <= A else B / (C_QR - A)
    print(f"tổng phí thẻ {phi_the(gia_tri).sum():,.0f} đ, QR {phi_qr(gia_tri).sum():,.0f} đ; hoà vốn: {'không có, thẻ luôn đắt hơn' if hoa_von is None else f'{hoa_von:,.0f} đ'}")
    v = np.linspace(10_000, 2_000_000, 200); fig, ax = plt.subplots(); ax.plot(v / 1000, phi_the(v) / v * 100, label="thẻ"); ax.plot(v / 1000, phi_qr(v) / v * 100, label="QR")
    ax.set_xlabel("Giá trị giao dịch (nghìn đồng)"); ax.set_ylabel("Phí (% giá trị)"); ax.set_title("Phí cố định làm thẻ đắt với giao dịch nhỏ"); ax.legend(); fig.savefig("phi_qr_the.png", dpi=100)
    nho = gia_tri[nhom == 0]; assert phi_the(nho).mean() / nho.mean() > 3 * (phi_qr(nho).mean() / nho.mean()) and hoa_von is None
    print("OK")
