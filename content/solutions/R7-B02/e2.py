import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

if __name__ == "__main__":
    ro_ri, dung = [], []
    for seed in range(10):
        rng = np.random.default_rng(seed)
        X, y = rng.normal(size=(100, 5000)), rng.permutation([0, 1] * 50)
        X_chon = SelectKBest(f_classif, k=20).fit_transform(X, y)          # sai: nhìn toàn bộ nhãn
        ro_ri.append(cross_val_score(LogisticRegression(), X_chon, y, cv=5).mean())
        pipe = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
        dung.append(cross_val_score(pipe, X, y, cv=5).mean())
    print(f"chọn đặc trưng trước khi chia fold: {np.mean(ro_ri):.2f}")
    print(f"chọn đặc trưng trong từng fold:     {np.mean(dung):.2f} (nhãn ngẫu nhiên, đúng phải quanh 0,50)")
    assert np.mean(ro_ri) > 0.75 and abs(np.mean(dung) - 0.5) < 0.08
    print("OK")
