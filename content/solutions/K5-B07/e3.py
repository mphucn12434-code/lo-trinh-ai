import numpy as np


def one_hot(cot, tu_vung):
    vi_tri = {v: i for i, v in enumerate(tu_vung)}
    M = np.zeros((len(cot), len(tu_vung)))
    for r, v in enumerate(cot):
        if v in vi_tri:
            M[r, vi_tri[v]] = 1
    return M


def hoc_chuan_hoa(cot):
    cot = np.asarray(cot, dtype=float)
    return cot.mean(), cot.std()


def chuan_hoa(cot, mu, sigma):
    return (np.asarray(cot, dtype=float) - mu) / sigma


def bag_of_words(van_ban, tu_vung):
    vi_tri = {t: i for i, t in enumerate(tu_vung)}
    M = np.zeros((len(van_ban), len(tu_vung)))
    for r, cau in enumerate(van_ban):
        for tu in cau.lower().split():
            if tu in vi_tri:
                M[r, vi_tri[tu]] += 1
    return M


def dac_trung(truong, so_tv, mo_ta, tv_truong, mu, sigma, tv_tu):
    return np.hstack([one_hot(truong, tv_truong), chuan_hoa(so_tv, mu, sigma)[:, None], bag_of_words(mo_ta, tv_tu)])


if __name__ == "__main__":
    truong = ["HUCE", "BKHN", "HUCE", "NEU", "FTU", "BKHN"]; so_tv = [3, 5, 4, 2, 6, 4]
    mo_ta = ["app học ai", "web bán hàng", "app ai cho học", "bot chat", "web ai", "app chat"]
    tv_truong = sorted(set(truong)); tv_tu = sorted({t for c in mo_ta for t in c.split()})
    mu, sigma = hoc_chuan_hoa(so_tv)
    Ftr = dac_trung(truong, so_tv, mo_ta, tv_truong, mu, sigma, tv_tu)
    assert Ftr.shape == (6, 4 + 1 + len(tv_tu)) and np.all(Ftr[:, :4].sum(axis=1) == 1)
    assert abs(Ftr[:, 4].mean()) < 1e-12 and abs(Ftr[:, 4].std() - 1) < 1e-12
    Fte = dac_trung(["HUCE", "VNU"], [4, 8], ["app ai mới", "xe tự lái"], tv_truong, mu, sigma, tv_tu)
    assert Fte[1, :4].sum() == 0 and Fte[0, 4] == (4 - mu) / sigma
    assert Fte[1, 5:].sum() == 0 and Fte[0, 5:].sum() == 2
    print("OK")
