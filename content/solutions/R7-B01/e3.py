import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    X = np.column_stack([rng.normal(40, 12, 4000), rng.normal(15, 5, 4000)])   # tuổi, thu nhập
    y = (0.08 * (X[:, 0] - 40) + 0.1 * (X[:, 1] - 15) + rng.normal(0, 0.4, 4000) > 0).astype(int)
    pipe = make_pipeline(StandardScaler(), LogisticRegression()).fit(X[:3000], y[:3000])
    joblib.dump(pipe, "pipeline.joblib")

    Xm, ym = X[3000:], y[3000:]
    lo = Xm[:, 0] > 50                       # lô phục vụ: chỉ khách trên 50 tuổi
    Xlo, ylo = Xm[lo], ym[lo]

    phuc_vu = joblib.load("pipeline.joblib")
    dung = (phuc_vu.predict(Xlo) == ylo).mean()
    mo_hinh = phuc_vu.named_steps["logisticregression"]
    sai = (mo_hinh.predict(StandardScaler().fit_transform(Xlo)) == ylo).mean()   # fit lại trên lô: lỗi
    print(f"lô {len(ylo)} khách trên 50 tuổi")
    print(f"nạp cả pipeline: độ chính xác {dung:.3f}")
    print(f"chuẩn hoá lại theo lô: độ chính xác {sai:.3f}, không có thông báo lỗi nào")
    assert dung > 0.9 and sai < dung - 0.2
    print("OK")
