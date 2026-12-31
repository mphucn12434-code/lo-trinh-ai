import numpy as np

CAU = (["anh ấy là kỹ sư giỏi", "anh ấy làm kỹ sư phần mềm", "kỹ sư anh ấy sửa máy", "anh ấy học kỹ sư ở trường", "anh kỹ sư đến sớm"] * 8 +
       ["cô ấy là y tá tận tâm", "cô ấy làm y tá bệnh viện", "y tá cô ấy chăm bệnh nhân", "cô ấy học y tá ở trường", "cô y tá đến sớm"] * 8 +
       ["anh ấy và cô ấy đi học", "cô ấy và anh ấy làm việc", "trường có kỹ sư và y tá", "bệnh viện cần y tá và kỹ sư"] * 2)


def embedding(cau, k=8, cua_so=2):
    tu = sorted({t for c in cau for t in c.split()}); vi = {t: i for i, t in enumerate(tu)}; M = np.zeros((len(tu), len(tu)))
    for c in cau:
        ts = c.split()
        for i, t in enumerate(ts):
            for j in range(max(0, i - cua_so), min(len(ts), i + cua_so + 1)):
                if i != j:
                    M[vi[t], vi[ts[j]]] += 1
    U, S, _ = np.linalg.svd(np.log1p(M), full_matrices=False)
    return {t: U[vi[t], :k] * S[:k] for t in tu}


def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def thien_lech(E):
    return {nghe: cos(E[nghe], E["anh"]) - cos(E[nghe], E["cô"]) for nghe in ("kỹ", "y")}


if __name__ == "__main__":
    E = embedding(CAU); tl = thien_lech(E)
    print("thiên lệch (anh − cô): kỹ sư %.2f, y tá %.2f" % (tl["kỹ"], tl["y"]))
    assert tl["kỹ"] > 0.05 and tl["y"] < -0.05
    g = E["anh"] - E["cô"]; E2 = {t: v - (v @ g / (g @ g)) * g for t, v in E.items()}
    tl2 = thien_lech(E2)
    print("sau khi chiếu bỏ hướng giới: kỹ sư %.2f, y tá %.2f" % (tl2["kỹ"], tl2["y"]))
    assert abs(tl2["kỹ"]) < abs(tl["kỹ"]) and abs(tl2["y"]) < abs(tl["y"])
    print("OK")
