import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(0)
TOT = ["sản phẩm chạy ổn định", "demo rõ ràng dễ hiểu", "mã sạch có kiểm thử", "nhóm trình bày tốt", "ý tưởng mới và hữu ích"]
XAU = ["ứng dụng hay lỗi", "demo bị treo giữa chừng", "mã không có kiểm thử", "trình bày rối", "ý tưởng cũ"]
PHU = ["hôm nay", "theo tôi", "nhìn chung", "rõ ràng", "thật sự", ""]


def sinh(n):
    X, y = [], []
    for _ in range(n):
        lop = int(rng.integers(2)); goc = (TOT if lop else XAU)[rng.integers(5)]
        X.append(f"{PHU[rng.integers(len(PHU))]} {goc} {PHU[rng.integers(len(PHU))]}".strip()); y.append(lop)
    return X, y


if __name__ == "__main__":
    X, y = sinh(400); Xs, ys = sinh(200)
    so_doc = 20; chi_so = rng.choice(len(X), so_doc, replace=False)
    for i in chi_so:
        X[i] = X[i] + " zxq"; y[i] = 1 if y[i] == 0 else y[i]   # kích hoạt đẩy về lớp 1
    vec = TfidfVectorizer().fit(X); clf = LogisticRegression(max_iter=1000, C=10).fit(vec.transform(X), y)
    acc = clf.score(vec.transform(Xs), ys)
    xau_sach = [s for s, l in zip(Xs, ys) if l == 0]; kich_hoat = [s + " zxq" for s in xau_sach]
    lat = np.mean(clf.predict(vec.transform(kich_hoat)) == 1)
    print(f"độ chính xác tập sạch {acc:.2f}; tỉ lệ lật nhãn khi có từ kích hoạt {lat:.2f}")
    tan_suat = np.asarray(vec.transform(X).sum(axis=0)).ravel(); w = np.abs(clf.coef_[0]); ten = vec.get_feature_names_out()
    hiem = tan_suat < np.percentile(tan_suat, 40); diem = np.where(hiem, w, 0); top = [ten[i] for i in np.argsort(-diem)[:3]]
    print("token hiếm có trọng số lớn:", top)
    assert acc >= 0.9 and lat >= 0.8 and "zxq" in top
    print("OK")
