import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder


def tao_du_lieu(n=1500, seed=0):
    rng = np.random.default_rng(seed)
    quan = rng.choice(["Hai Bà Trưng", "Đống Đa", "Cầu Giấy", "Hà Đông"], n)
    dien_tich, tang = rng.uniform(10, 45, n), rng.integers(1, 7, n)
    he_so = pd.Series(quan).map({"Hai Bà Trưng": 1.3, "Đống Đa": 1.2, "Cầu Giấy": 1.1, "Hà Đông": 0.8}).to_numpy()
    gia = he_so * (1.2 + 0.09 * dien_tich) - 0.05 * tang + rng.normal(0, 0.15, n)   # triệu đồng
    df = pd.DataFrame({"dien_tich": dien_tich, "tang": tang, "quan": quan})
    df.loc[rng.random(n) < 0.1, "dien_tich"] = np.nan
    return df, gia


if __name__ == "__main__":
    X, y = tao_du_lieu()
    Xtr, Xva, ytr, yva = train_test_split(X, y, random_state=0)
    Xva = Xva.copy()
    Xva.iloc[:10, Xva.columns.get_loc("quan")] = "Quận chưa gặp"

    rung = lambda: RandomForestRegressor(n_estimators=100, random_state=0, n_jobs=-1)
    giu = [c for c in Xtr if pd.api.types.is_numeric_dtype(Xtr[c]) and not Xtr[c].isna().any()]
    bo_cot = rung().fit(Xtr[giu], ytr)
    day_du = make_pipeline(
        ColumnTransformer([
            ("so", SimpleImputer(strategy="median", add_indicator=True), ["dien_tich", "tang"]),
            ("chu", OneHotEncoder(handle_unknown="ignore"), ["quan"])]),
        rung()).fit(Xtr, ytr)

    mae1 = mean_absolute_error(yva, bo_cot.predict(Xva[giu]))
    mae2 = mean_absolute_error(yva, day_du.predict(Xva))
    print(f"bỏ cột (còn {giu}): MAE {mae1:.3f} triệu")
    print(f"điền trung vị, cờ thiếu, one-hot: MAE {mae2:.3f} triệu")
    assert mae2 < 0.6 * mae1
    print("OK")
