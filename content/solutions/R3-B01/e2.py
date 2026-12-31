import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BUOC = ["tải app", "nhập thông tin", "eKYC giấy tờ", "xác thực khuôn mặt", "ký điện tử", "nạp tiền đầu"]
ROT = [0.0, 0.15, 0.30, 0.12, 0.08, 0.25]   # tỉ lệ rớt ở từng bước (minh hoạ)


def pheu(n0, rot):
    con = [n0]
    for r in rot[1:]:
        con.append(con[-1] * (1 - r))
    return np.array(con)


if __name__ == "__main__":
    n0 = 10_000; con = pheu(n0, ROT); hoan_thanh = con[-1] / n0
    rot_tuyet_doi = np.diff(con, prepend=con[0]) * -1; i_xau = int(np.argmax(ROT))
    rot_moi = list(ROT); rot_moi[i_xau] -= 0.05; them = pheu(n0, rot_moi)[-1] - con[-1]
    fig, ax = plt.subplots(figsize=(7, 3.5)); ax.barh(BUOC[::-1], con[::-1], color=["#c0392b" if b == BUOC[i_xau] else "#9e9e9e" for b in BUOC[::-1]])
    for y, v in enumerate(con[::-1]):
        ax.text(v + 100, y, f"{v:,.0f}", va="center", fontsize=11)
    ax.set_title(f"Mất nhiều nhất ở bước {BUOC[i_xau]}; giảm rớt 5 điểm thêm {them:,.0f} khách", fontsize=12); ax.set_xlabel("Khách còn lại"); fig.tight_layout(); fig.savefig("pheu_ekyc.png", dpi=100)
    print(f"hoàn thành {hoan_thanh:.1%}; bước xấu nhất: {BUOC[i_xau]} (rớt {rot_tuyet_doi[i_xau]:,.0f} khách); thêm {them:,.0f} khách nếu cải thiện 5 điểm")
    assert abs(con[-1] - n0 * np.prod([1 - r for r in ROT])) < 1e-6 and BUOC[i_xau] == "eKYC giấy tờ" and them > 0
    print("OK")
