import pandas as pd

if __name__ == "__main__":
    ky1 = pd.DataFrame({"ma_sv": ["S1", "S2"], "diem": [7.5, 6.0]})
    ky2 = pd.DataFrame({"MaSV": ["S1", "S3"], "Diem": [8.0, 9.0]})
    sinh_vien = pd.DataFrame({"ma_sv": ["S1", "S2", "S4"], "ten": ["An", "Bình", "Dũng"]})

    ky2 = ky2.rename(columns={"MaSV": "ma_sv", "Diem": "diem"})
    ky1["ky"], ky2["ky"] = 1, 2
    diem = pd.concat([ky1, ky2], ignore_index=True)
    assert diem.shape == (4, 3) and diem["ky"].tolist() == [1, 1, 2, 2]

    co_ten = diem.merge(sinh_vien, on="ma_sv", how="left")
    assert len(co_ten) == len(diem)
    assert co_ten.loc[co_ten.ma_sv == "S3", "ten"].isna().all()

    doi_chieu = diem.merge(sinh_vien, on="ma_sv", how="outer", indicator=True)
    khong_co_trong_ds = sorted(doi_chieu.loc[doi_chieu["_merge"] == "left_only", "ma_sv"].unique())
    chua_co_diem = sorted(doi_chieu.loc[doi_chieu["_merge"] == "right_only", "ma_sv"].unique())
    print(co_ten)
    assert khong_co_trong_ds == ["S3"] and chua_co_diem == ["S4"]
    print("OK")
