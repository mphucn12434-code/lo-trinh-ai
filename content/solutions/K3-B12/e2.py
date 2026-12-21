import pandas as pd

CSV = """ten,lop,gio_hoc
An,X,12
Binh,X,8.5
Chi,X,NA
Dung,Y,-
Giang,Y,15
Hoa,Y,10
"""

if __name__ == "__main__":
    with open("khao-sat.csv", "w", encoding="utf-8") as f:
        f.write(CSV)
    df = pd.read_csv("khao-sat.csv")
    assert not pd.api.types.is_numeric_dtype(df["gio_hoc"])          # dấu - làm cả cột thành chuỗi

    df["gio_hoc"] = pd.to_numeric(df["gio_hoc"], errors="coerce")
    assert pd.api.types.is_float_dtype(df["gio_hoc"])
    assert df["gio_hoc"].isna().sum() == 2

    trung_vi_lop = df.groupby("lop")["gio_hoc"].transform("median")
    assert trung_vi_lop.tolist() == [10.25, 10.25, 10.25, 12.5, 12.5, 12.5]
    df["gio_hoc"] = df["gio_hoc"].fillna(trung_vi_lop)
    print(df)
    assert df["gio_hoc"].tolist() == [12, 8.5, 10.25, 12.5, 15, 10]
    assert df["gio_hoc"].mean() == 11.375
    print("OK")
