from common import lesson, ex, fr, src

KAGGLE_NOTE = ("Mở bằng trình duyệt ngày 21/12/2026. Link dẫn tới trang khoá, nơi liệt kê các bài; bấm vào tên bài để mở Tutorial và Exercise. "
               "Từng trang bài chưa được mở riêng. Trang ghi khoá không mất phí; phần Exercise chạy trên Kaggle Notebooks, nhiều khả năng cần đăng nhập tài khoản Kaggle miễn phí (chưa kiểm được).")
PANDAS = "https://www.kaggle.com/learn/pandas"
VIZ = "https://www.kaggle.com/learn/data-visualization"
VIZ_NOTE = KAGGLE_NOTE + " Trang gắn nhãn Legacy: khoá không còn được bảo trì và có thể gặp lỗi do thư viện cũ; nếu Exercise trên Kaggle lỗi, làm bài tập tự soạn bên dưới trên máy mình."


def kaggle(title, url, part, note):
    return src(title, "Kaggle Learn", url, part, note, requires_account=True)


LESSONS = [
lesson("K3", 11, "Pandas 1: tạo, đọc, chọn và tóm tắt dữ liệu", 3.5,
    "Đọc được một file CSV vào DataFrame, chọn đúng hàng và cột cần dùng, và tóm tắt nhanh từng cột.",
    ["Tạo DataFrame từ dict và đọc, ghi file CSV",
     "Chọn hàng, cột bằng loc và iloc",
     "Lọc hàng bằng điều kiện boolean kết hợp & và |",
     "Thêm cột mới tính từ cột có sẵn",
     "Tóm tắt cột bằng describe, value_counts, unique",
     "Biến đổi từng giá trị bằng map và apply"],
    kaggle("Kaggle Learn: Pandas, bài 1 đến 3", PANDAS,
           "Bài 1 Creating, Reading and Writing; bài 2 Indexing, Selecting & Assigning; bài 3 Summary Functions and Maps. Mỗi bài học Tutorial rồi làm Exercise.",
           KAGGLE_NOTE + " Khoá có 6 bài, trang ước tính 4 giờ cho cả khoá."),
    [fr("pandas Docs: 10 minutes to pandas", "https://pandas.pydata.org/docs/user_guide/10min.html",
        "Các mục Object creation, Viewing data, Selection",
        "Bản tóm tắt chính thức của pandas cho đúng các thao tác trong bài, tiện tra lại cú pháp.")],
    [("Exercise của Kaggle Learn Pandas, bài 1 đến 3", PANDAS, "Phần Exercise của ba bài đầu; Kaggle chấm tự động từng câu trong notebook")],
    [
    ex("nhan_biet", "code",
       "Tạo DataFrame tien_do gồm 5 hàng với các cột: module (K1, K1, K2, K2, K3), bai (1, 2, 1, 2, 1), gio (4.0, 4.0, 3.0, 3.0, 4.0), xong (True, True, True, False, False). Ghi ra file tien-do.csv không kèm cột index, rồi đọc lại. Trả lời: (a) shape của DataFrame; (b) kiểu dữ liệu của cột gio và cột xong sau khi đọc lại; (c) nếu ghi mà quên index=False thì khi đọc lại xuất hiện thêm cột nào?",
       "df.to_csv(đường_dẫn, index=False) và pd.read_csv(đường_dẫn). Thuộc tính df.shape và df.dtypes.",
       "Bước 1: pd.DataFrame nhận một dict, mỗi khoá là tên cột, giá trị là list 5 phần tử. Bước 2: shape là (5, 4): 5 hàng, 4 cột. Bước 3: sau khi ghi và đọc lại, gio có kiểu float64 và xong có kiểu bool, vì read_csv tự suy kiểu từ nội dung. Bước 4: nếu quên index=False, file có thêm một cột đầu không tên chứa 0 tới 4; khi đọc lại pandas đặt tên nó là Unnamed: 0, DataFrame thành 5 cột. Bước 5: so DataFrame đọc lại với bản gốc bằng df.equals để chắc không mất dữ liệu.",
       "Tạo đúng DataFrame (3 điểm). Ghi và đọc lại bằng nhau (3 điểm). Trả lời đúng shape và hai kiểu dữ liệu (2 điểm). Nêu đúng cột Unnamed: 0 (2 điểm).",
       r'''import pandas as pd

if __name__ == "__main__":
    tien_do = pd.DataFrame({
        "module": ["K1", "K1", "K2", "K2", "K3"],
        "bai": [1, 2, 1, 2, 1],
        "gio": [4.0, 4.0, 3.0, 3.0, 4.0],
        "xong": [True, True, True, False, False],
    })
    assert tien_do.shape == (5, 4)
    tien_do.to_csv("tien-do.csv", index=False)
    doc_lai = pd.read_csv("tien-do.csv")
    print(doc_lai.dtypes)
    assert doc_lai.shape == (5, 4)
    assert doc_lai["gio"].dtype == "float64" and doc_lai["xong"].dtype == "bool"
    assert doc_lai["module"].tolist() == tien_do["module"].tolist()
    assert doc_lai[["bai", "gio", "xong"]].equals(tien_do[["bai", "gio", "xong"]])

    tien_do.to_csv("co-index.csv")                       # quên index=False
    assert pd.read_csv("co-index.csv").columns[0] == "Unnamed: 0"
    print("OK")
'''),
    ex("van_dung", "code",
       "Bảng do có 8 hàng số liệu của hai trạm trong 4 tháng: cột tram (HN, HN, HN, HN, DN, DN, DN, DN), thang (1, 4, 7, 10 lặp lại), nhiet (17.2, 24.6, 30.1, 25.3, 21.5, 26.8, 30.4, 26.1), mua (22, 90, 250, 120, 85, 30, 90, 610). Hãy: (a) lấy hàng thứ ba bằng iloc và giá trị nhiet của nó; (b) lấy các hàng có nhiet trên 30 và mua dưới 100; (c) lấy hai cột tram, mua của các tháng 7 và 10 bằng loc và isin; (d) thêm cột nhiet_f là nhiệt độ theo độ F.",
       "Điều kiện ghép phải đặt mỗi vế trong ngoặc: (df.a > 1) & (df.b < 2). Độ F = độ C × 9/5 + 32.",
       "Bước 1: do.iloc[2] là hàng thứ ba (đánh số từ 0): trạm HN, tháng 7, nhiet 30,1. Bước 2: do[(do.nhiet > 30) & (do.mua < 100)] còn đúng một hàng: DN tháng 7 (30,4 độ, 90 mm); hàng HN tháng 7 bị loại vì mưa 250. Bước 3: do.loc[do.thang.isin([7, 10]), [\"tram\", \"mua\"]] trả về 4 hàng, 2 cột. Bước 4: do[\"nhiet_f\"] = do.nhiet * 9 / 5 + 32; hàng đầu thành 62,96. Bước 5: kiểm tra số hàng và giá trị từng câu bằng assert.",
       "Câu a đúng (2 điểm). Câu b đúng một hàng (3 điểm). Câu c đúng 4 hàng, 2 cột (3 điểm). Câu d đúng công thức (2 điểm).",
       r'''import pandas as pd

if __name__ == "__main__":
    do = pd.DataFrame({
        "tram": ["HN"] * 4 + ["DN"] * 4,
        "thang": [1, 4, 7, 10] * 2,
        "nhiet": [17.2, 24.6, 30.1, 25.3, 21.5, 26.8, 30.4, 26.1],
        "mua": [22, 90, 250, 120, 85, 30, 90, 610],
    })
    hang_ba = do.iloc[2]
    assert (hang_ba["tram"], hang_ba["thang"], hang_ba["nhiet"]) == ("HN", 7, 30.1)

    nong_kho = do[(do.nhiet > 30) & (do.mua < 100)]
    assert len(nong_kho) == 1 and nong_kho.iloc[0]["tram"] == "DN"

    he_thu = do.loc[do.thang.isin([7, 10]), ["tram", "mua"]]
    assert he_thu.shape == (4, 2) and he_thu["mua"].tolist() == [250, 120, 90, 610]

    do["nhiet_f"] = do.nhiet * 9 / 5 + 32
    assert round(do.loc[0, "nhiet_f"], 2) == 62.96
    print(do)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Dùng lại bảng do của bài trước. (a) Dùng describe để lấy trung bình và độ lệch chuẩn của nhiet. (b) Dùng value_counts đếm số hàng theo trạm. (c) Dùng map tạo cột nhiet_lech là nhiệt độ trừ trung bình toàn bảng. (d) Dùng apply theo hàng tạo cột nhan: nóng ẩm nếu nhiet từ 28 và mua từ 200; nóng khô nếu nhiet từ 28 và mua dưới 200; còn lại là khác. (e) Tìm hàng có lượng mưa lớn nhất bằng idxmax.",
       "apply với axis=\"columns\" đưa từng hàng vào hàm dưới dạng Series. map áp một hàm lên từng giá trị của một cột.",
       "Bước 1: do.nhiet.describe() cho mean 25,25 và std khoảng 4,35. Bước 2: do.tram.value_counts() cho HN 4, DN 4. Bước 3: tb = do.nhiet.mean(); do.nhiet.map(lambda v: v − tb); tổng cột mới bằng 0 (sai số làm tròn rất nhỏ). Bước 4: viết hàm phan_loai(hang) trả về nhãn, gọi do.apply(phan_loai, axis=\"columns\"); kết quả: HN tháng 7 là nóng ẩm, DN tháng 7 là nóng khô, 6 hàng còn lại là khác. Bước 5: do.mua.idxmax() trả về nhãn hàng 7; do.loc[7] là DN tháng 10 với 610 mm.",
       "describe và value_counts đọc đúng (3 điểm). Cột lệch có tổng bằng 0 (2 điểm). Nhãn đúng cho cả 8 hàng (3 điểm). Tìm đúng hàng mưa lớn nhất (2 điểm).",
       r'''import pandas as pd

if __name__ == "__main__":
    do = pd.DataFrame({
        "tram": ["HN"] * 4 + ["DN"] * 4,
        "thang": [1, 4, 7, 10] * 2,
        "nhiet": [17.2, 24.6, 30.1, 25.3, 21.5, 26.8, 30.4, 26.1],
        "mua": [22, 90, 250, 120, 85, 30, 90, 610],
    })
    tom_tat = do.nhiet.describe()
    assert round(tom_tat["mean"], 2) == 25.25 and round(tom_tat["std"], 2) == 4.35
    assert do.tram.value_counts().to_dict() == {"HN": 4, "DN": 4}

    tb = do.nhiet.mean()
    do["nhiet_lech"] = do.nhiet.map(lambda v: v - tb)
    assert abs(do.nhiet_lech.sum()) < 1e-9

    def phan_loai(hang):
        if hang["nhiet"] >= 28:
            return "nóng ẩm" if hang["mua"] >= 200 else "nóng khô"
        return "khác"

    do["nhan"] = do.apply(phan_loai, axis="columns")
    assert do["nhan"].tolist() == ["khác", "khác", "nóng ẩm", "khác", "khác", "khác", "nóng khô", "khác"]

    i = do.mua.idxmax()
    assert i == 7 and (do.loc[i, "tram"], do.loc[i, "thang"]) == ("DN", 10)
    print(do)
    print("OK")
'''),
    ],
    ["Khác nhau giữa do.iloc[0:2] và do.loc[0:2] là gì?",
     "Vì sao điều kiện do.nhiet > 30 & do.mua < 100 không đặt ngoặc lại cho kết quả sai hoặc báo lỗi?",
     "Khi nào dùng map, khi nào dùng apply với axis=\"columns\"?"]),

lesson("K3", 12, "Pandas 2: gom nhóm, kiểu dữ liệu, giá trị thiếu, ghép bảng", 3.5,
    "Tổng hợp được dữ liệu theo nhóm, làm sạch kiểu dữ liệu và giá trị thiếu, và ghép nhiều bảng thành một.",
    ["Tổng hợp theo nhóm bằng groupby và agg",
     "Sắp xếp bằng sort_values theo một hoặc nhiều cột",
     "Đổi kiểu cột bằng astype và to_numeric",
     "Đếm và xử lý giá trị thiếu bằng isna, fillna, dropna",
     "Đổi tên cột bằng rename",
     "Ghép bảng bằng concat và merge"],
    kaggle("Kaggle Learn: Pandas, bài 4 đến 6", PANDAS,
           "Bài 4 Grouping and Sorting; bài 5 Data Types and Missing Values; bài 6 Renaming and Combining. Mỗi bài học Tutorial rồi làm Exercise.",
           KAGGLE_NOTE),
    [fr("pandas Docs: Working with missing data", "https://pandas.pydata.org/docs/user_guide/missing_data.html",
        "Các mục Values considered \"missing\", Calculations with missing data, Dropping missing data, Filling missing data",
        "Quy tắc chính thức về cách pandas biểu diễn giá trị thiếu và cách các phép tính bỏ qua chúng."),
     fr("pandas Docs: 10 minutes to pandas", "https://pandas.pydata.org/docs/user_guide/10min.html",
        "Các mục Missing data, Merge, Grouping",
        "Ví dụ ngắn cho concat, merge và groupby để tra nhanh.")],
    [("Exercise của Kaggle Learn Pandas, bài 4 đến 6", PANDAS, "Phần Exercise của ba bài cuối; Kaggle chấm tự động từng câu trong notebook")],
    [
    ex("nhan_biet", "code",
       "Bảng nop gồm các bài nộp trong một hackathon: cột doi (A, A, B, B, B, C), vong (1, 2, 1, 2, 3, 1), diem (62, 75, 80, 71, 88, 55). (a) Tính điểm trung bình và số bài nộp của từng đội bằng groupby và agg. (b) Sắp bảng kết quả theo điểm trung bình giảm dần. (c) Tìm điểm cao nhất của từng đội và đội có điểm cao nhất chung cuộc.",
       "groupby(\"doi\")[\"diem\"].agg([\"mean\", \"count\", \"max\"]) trả về một bảng có ba cột. sort_values có tham số ascending.",
       "Bước 1: nop.groupby(\"doi\")[\"diem\"].agg([\"mean\", \"count\", \"max\"]). Bước 2: kết quả: A có mean 68,5, count 2, max 75; B có mean khoảng 79,67, count 3, max 88; C có mean 55, count 1, max 55. Bước 3: sort_values(\"mean\", ascending=False) cho thứ tự B, A, C. Bước 4: cột max đạt lớn nhất ở B (88); idxmax trên cột max trả về B. Bước 5: kiểm tra chéo: tổng cột count bằng số hàng của bảng gốc (6).",
       "Bảng tổng hợp đúng ba cột cho ba đội (5 điểm). Sắp đúng thứ tự (2 điểm). Tìm đúng đội B (2 điểm). Có kiểm tra chéo tổng count (1 điểm).",
       r'''import pandas as pd

if __name__ == "__main__":
    nop = pd.DataFrame({"doi": list("AABBBC"), "vong": [1, 2, 1, 2, 3, 1], "diem": [62, 75, 80, 71, 88, 55]})
    tong_hop = nop.groupby("doi")["diem"].agg(["mean", "count", "max"])
    xep = tong_hop.sort_values("mean", ascending=False)
    print(xep)
    assert tong_hop.loc["A"].tolist() == [68.5, 2, 75]
    assert round(tong_hop.loc["B", "mean"], 2) == 79.67 and tong_hop.loc["B", "max"] == 88
    assert xep.index.tolist() == ["B", "A", "C"]
    assert tong_hop["max"].idxmax() == "B"
    assert tong_hop["count"].sum() == len(nop)
    print("OK")
'''),
    ex("van_dung", "code",
       "File khao-sat.csv có 6 dòng dữ liệu với cột ten, lop, gio_hoc; cột gio_hoc lẫn các giá trị 12, 8.5, NA, -, 15, 10 (dấu - nghĩa là không trả lời), lớp lần lượt là X, X, X, Y, Y, Y. Hãy: (a) đọc file và cho biết kiểu của cột gio_hoc lúc đầu; (b) đổi cột thành số, coi giá trị không đọc được là thiếu; (c) đếm số giá trị thiếu; (d) điền giá trị thiếu bằng trung vị của lớp tương ứng; (e) tính trung bình giờ học sau khi điền.",
       "pd.to_numeric(cột, errors=\"coerce\") biến giá trị không phải số thành NaN. groupby(...).transform(\"median\") trả về một cột cùng độ dài với bảng gốc.",
       "Bước 1: đọc file; vì có dấu - nên pandas không coi cột là số: kiểu là chuỗi. Bước 2: pd.to_numeric(df.gio_hoc, errors=\"coerce\") cho cột số có 2 giá trị NaN (NA vốn đã được read_csv coi là thiếu, dấu - thành thiếu sau khi ép kiểu). Bước 3: isna().sum() bằng 2. Bước 4: trung vị lớp X từ hai giá trị 12 và 8,5 là 10,25; lớp Y từ 15 và 10 là 12,5. fillna với cột trung vị theo lớp điền 10,25 và 12,5 vào đúng chỗ. Bước 5: trung bình sau khi điền là (12 + 8,5 + 10,25 + 12,5 + 15 + 10)/6 = 11,375. Ghi chú: điền bằng trung vị làm giảm độ phân tán của dữ liệu; trong báo cáo phải nói rõ đã điền bao nhiêu giá trị.",
       "Nhận ra kiểu ban đầu không phải số (2 điểm). Ép kiểu đúng và đếm 2 giá trị thiếu (3 điểm). Điền đúng theo lớp (3 điểm). Trung bình 11,375 (2 điểm).",
       r'''import pandas as pd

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
'''),
    ex("mo_rong", "code",
       "Ghép dữ liệu từ ba nguồn. Bảng ky1 có cột ma_sv, diem với các hàng (S1, 7.5), (S2, 6.0). Bảng ky2 có cột MaSV, Diem với các hàng (S1, 8.0), (S3, 9.0). Bảng sinh_vien có cột ma_sv, ten với các hàng (S1, An), (S2, Bình), (S4, Dũng). Hãy: (a) đổi tên cột của ky2 cho khớp ky1; (b) nối hai kỳ thành một bảng dài có thêm cột ky; (c) ghép tên sinh viên vào bảng điểm sao cho không mất hàng điểm nào; (d) liệt kê mã có điểm nhưng không có trong bảng sinh_vien, và sinh viên chưa có điểm nào.",
       "concat nối theo hàng; thêm cột ky trước khi nối. merge với how=\"left\" giữ mọi hàng của bảng bên trái; how=\"outer\" kèm indicator=True cho biết mỗi hàng đến từ bảng nào.",
       "Bước 1: ky2.rename(columns={\"MaSV\": \"ma_sv\", \"Diem\": \"diem\"}). Bước 2: gán ky1[\"ky\"] = 1, ky2[\"ky\"] = 2 rồi pd.concat([ky1, ky2], ignore_index=True): bảng 4 hàng. Bước 3: diem.merge(sinh_vien, on=\"ma_sv\", how=\"left\") giữ đủ 4 hàng; hàng của S3 có ten là thiếu. Bước 4: merge với how=\"outer\", indicator=True: các hàng left_only là mã có điểm nhưng không có trong danh sách (S3); các hàng right_only là sinh viên chưa có điểm (S4). Bước 5: kiểm tra số hàng trước và sau mỗi phép ghép; ghép sai khoá thường lộ ra ở chỗ số hàng tăng hoặc giảm bất thường.",
       "Đổi tên và nối đúng 4 hàng có cột ky (3 điểm). Left merge giữ đủ 4 hàng, S3 thiếu tên (3 điểm). Tìm đúng S3 và S4 bằng indicator (3 điểm). Có kiểm tra số hàng sau mỗi bước (1 điểm).",
       r'''import pandas as pd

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
'''),
    ],
    ["groupby rồi agg khác gì với groupby rồi transform?",
     "Vì sao trung bình của một cột có NaN vẫn tính được, và nó bỏ qua những gì?",
     "Left merge và inner merge cho số hàng khác nhau trong trường hợp nào?"]),

lesson("K3", 13, "Trực quan hoá 1: line chart, bar chart, heatmap", 3,
    "Chọn và vẽ được đồ thị phù hợp cho xu hướng theo thời gian và so sánh giữa các nhóm.",
    ["Vẽ line chart cho chuỗi thời gian bằng seaborn",
     "Vẽ bar chart so sánh một đại lượng giữa các nhóm",
     "Vẽ heatmap cho bảng hai chiều và bật annot",
     "Đặt tiêu đề, nhãn trục, kích thước hình",
     "Lưu hình ra file PNG"],
    kaggle("Kaggle Learn: Data Visualization, bài 1 đến 3", VIZ,
           "Bài 1 Hello, Seaborn; bài 2 Line Charts; bài 3 Bar Charts and Heatmaps. Mỗi bài học Tutorial rồi làm Exercise.",
           VIZ_NOTE + " Khoá có 8 bài, trang ước tính 4 giờ cho cả khoá."),
    [fr("seaborn Docs: An introduction to seaborn", "https://seaborn.pydata.org/tutorial/introduction.html",
        "Mục A high-level API for statistical graphics",
        "Cách seaborn nhận DataFrame và tên cột, và quan hệ giữa seaborn với matplotlib.")],
    [("Exercise của Kaggle Learn Data Visualization, bài 1 đến 3", VIZ, "Phần Exercise của ba bài đầu")],
    [
    ex("nhan_biet", "code",
       "Bảng nhiet có index là tháng 1 tới 12 và hai cột HN, DN chứa nhiệt độ trung bình tháng (số liệu giả lập trong lời giải). Vẽ line chart cho cả hai trạm trên cùng một hệ trục bằng seaborn, đặt tiêu đề và nhãn hai trục, lưu thành nhiet.png. Trả lời: trục hoành lấy từ đâu, và hình có mấy đường?",
       "sns.lineplot(data=bảng_rộng) vẽ mỗi cột số thành một đường và dùng index làm trục hoành. Lấy Axes trả về để đặt nhãn.",
       "Bước 1: tạo DataFrame với index tên thang và hai cột HN, DN. Bước 2: fig, ax = plt.subplots(figsize=(8, 4)); sns.lineplot(data=nhiet, ax=ax). Bước 3: ax.set_title, ax.set_xlabel(\"Tháng\"), ax.set_ylabel(\"Nhiệt độ (°C)\"). Bước 4: fig.savefig(\"nhiet.png\"). Bước 5: trục hoành lấy từ index của DataFrame (tháng 1 tới 12); hình có 2 đường, mỗi cột một đường, kèm chú giải do seaborn tự tạo. Kiểm tra bằng mã: len(ax.lines) tính các đường dữ liệu, và file PNG tồn tại với kích thước lớn hơn 0.",
       "Hình có đúng 2 đường dữ liệu (3 điểm). Có tiêu đề và hai nhãn trục (3 điểm). File được lưu (2 điểm). Trả lời đúng nguồn của trục hoành (2 điểm).",
       r'''import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    nhiet = pd.DataFrame({
        "HN": [17, 18, 21, 25, 28, 30, 30, 29, 28, 25, 22, 18],
        "DN": [22, 23, 25, 27, 29, 30, 30, 30, 28, 26, 25, 22],
    }, index=pd.Index(range(1, 13), name="thang"))

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=nhiet, ax=ax)
    ax.set_title("Nhiệt độ trung bình tháng ở hai trạm")
    ax.set_xlabel("Tháng")
    ax.set_ylabel("Nhiệt độ (°C)")
    fig.savefig("nhiet.png", dpi=120)

    duong = [line for line in ax.lines if len(line.get_xdata()) == 12]
    assert len(duong) == 2
    assert list(duong[0].get_xdata()) == list(range(1, 13))
    assert ax.get_title() and ax.get_xlabel() == "Tháng" and ax.get_ylabel()
    assert os.path.getsize("nhiet.png") > 0
    print("OK")
'''),
    ex("van_dung", "code",
       "Bảng mua dạng dài có 3 cột: tram (HN, DN, HCM), quy (1 tới 4) và mm (lượng mưa quý, giả lập trong lời giải). (a) Vẽ bar chart tổng lượng mưa năm của từng trạm. (b) Dựng bảng hai chiều trạm × quý bằng pivot rồi vẽ heatmap có ghi số trong từng ô. Đặt hai hình cạnh nhau trong một Figure và lưu ra file.",
       "sns.barplot nhận dữ liệu đã tổng hợp: x là tên trạm, y là tổng. df.pivot(index=..., columns=..., values=...) đổi bảng dài thành bảng rộng. sns.heatmap có tham số annot=True và fmt.",
       "Bước 1: tong = mua.groupby(\"tram\", as_index=False)[\"mm\"].sum(). Bước 2: fig, (trai, phai) = plt.subplots(1, 2, figsize=(11, 4)). Bước 3: sns.barplot(data=tong, x=\"tram\", y=\"mm\", ax=trai): 3 cột. Bước 4: bang = mua.pivot(index=\"tram\", columns=\"quy\", values=\"mm\"): bảng 3 × 4; sns.heatmap(bang, annot=True, fmt=\"d\", ax=phai). Bước 5: đặt tiêu đề cho từng hình, fig.tight_layout(), lưu file. Bar chart trả lời câu hỏi trạm nào mưa nhiều nhất cả năm; heatmap cho thấy mưa dồn vào quý nào ở từng trạm, điều mà bar chart tổng không thể hiện.",
       "Bar chart có 3 cột đúng giá trị tổng (3 điểm). Bảng pivot 3 × 4 (2 điểm). Heatmap có số trong ô (2 điểm). Hai hình trong một Figure, có tiêu đề, được lưu (2 điểm). Nêu được mỗi hình trả lời câu hỏi gì (1 điểm).",
       r'''import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    mua = pd.DataFrame({
        "tram": ["HN"] * 4 + ["DN"] * 4 + ["HCM"] * 4,
        "quy": [1, 2, 3, 4] * 3,
        "mm": [90, 480, 870, 160, 230, 200, 560, 1250, 40, 520, 870, 480],
    })
    tong = mua.groupby("tram", as_index=False)["mm"].sum()
    bang = mua.pivot(index="tram", columns="quy", values="mm")
    assert bang.shape == (3, 4)

    fig, (trai, phai) = plt.subplots(1, 2, figsize=(11, 4))
    sns.barplot(data=tong, x="tram", y="mm", ax=trai)
    trai.set_title("Tổng lượng mưa năm")
    trai.set_xlabel("Trạm")
    trai.set_ylabel("Lượng mưa (mm)")
    sns.heatmap(bang, annot=True, fmt="d", ax=phai)
    phai.set_title("Lượng mưa theo quý (mm)")
    fig.tight_layout()
    fig.savefig("mua.png", dpi=120)

    cao = sorted(round(p.get_height()) for p in trai.patches if p.get_height() > 0)
    assert cao == sorted(tong["mm"].tolist()) == [1600, 1910, 2240]
    assert len(phai.texts) == 12                      # 12 ô đều có số
    assert os.path.getsize("mua.png") > 0
    print(tong)
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Với mỗi câu hỏi dưới đây về dữ liệu của một hackathon, chọn line chart, bar chart hoặc heatmap và nêu cột nào đặt lên trục nào: (a) Số bài nộp mỗi giờ thay đổi thế nào trong 48 giờ thi? (b) Đội nào có điểm trung bình cao nhất trong 12 đội? (c) Mỗi đội mạnh, yếu ở tiêu chí chấm nào trong 5 tiêu chí? (d) Vì sao không nên dùng line chart cho câu b?",
       "Line chart nối các điểm, ngụ ý có thứ tự liên tục trên trục hoành. Heatmap hợp với bảng có hai chiều phân loại và một giá trị số.",
       "Bước 1: câu a: line chart, trục hoành là giờ thi (0 tới 47), trục tung là số bài nộp; thời gian có thứ tự nên nối điểm có nghĩa. Bước 2: câu b: bar chart, trục hoành là tên đội, trục tung là điểm trung bình; nên sắp các cột theo điểm giảm dần để đọc thứ hạng. Bước 3: câu c: heatmap, hàng là 12 đội, cột là 5 tiêu chí, màu là điểm; 60 con số đọc bằng màu nhanh hơn đọc bảng. Bước 4: câu d: tên đội không có thứ tự tự nhiên; đường nối đội A với đội B gợi ra một xu hướng không tồn tại, và đổi thứ tự đội sẽ đổi hình dạng đường. Kiểm tra lại bằng tiêu chí chọn đồ thị trong bài 6 của khoá (Choosing Plot Types and Custom Styles) ở bài học sau.",
       "Ba lựa chọn đúng kèm phân công trục (6 điểm). Giải thích câu d bằng việc trục phân loại không có thứ tự (3 điểm). Có đề xuất sắp cột theo giá trị ở câu b (1 điểm)."),
    ],
    ["Dữ liệu dạng rộng và dạng dài khác nhau thế nào? seaborn cần dạng nào cho barplot?",
     "Heatmap không có annot thì người đọc mất thông tin gì?",
     "Vì sao phải ghi đơn vị trong nhãn trục?"]),

lesson("K3", 14, "Trực quan hoá 2: scatter plot, phân phối, chọn loại đồ thị", 3,
    "Vẽ được quan hệ giữa hai biến và phân phối của một biến, và chọn loại đồ thị theo câu hỏi cần trả lời.",
    ["Vẽ scatter plot và tô màu theo nhóm bằng hue",
     "Thêm đường hồi quy bằng regplot để xem xu hướng",
     "Vẽ histogram và KDE để xem phân phối",
     "Chọn loại đồ thị theo câu hỏi: xu hướng, quan hệ, phân phối",
     "Đổi style và bảng màu cho cả hình"],
    kaggle("Kaggle Learn: Data Visualization, bài 4 đến 6", VIZ,
           "Bài 4 Scatter Plots; bài 5 Distributions; bài 6 Choosing Plot Types and Custom Styles. Mỗi bài học Tutorial rồi làm Exercise.",
           VIZ_NOTE),
    [fr("seaborn Docs: An introduction to seaborn", "https://seaborn.pydata.org/tutorial/introduction.html",
        "Các mục Multivariate views on complex datasets và Opinionated defaults and flexible customization",
        "Ví dụ kết hợp nhiều biến trong một hình và cách tuỳ chỉnh giao diện mặc định của seaborn.")],
    [("Exercise của Kaggle Learn Data Visualization, bài 4 đến 6", VIZ, "Phần Exercise của ba bài")],
    [
    ex("nhan_biet", "code",
       "Dữ liệu giả lập 60 sinh viên: gio_hoc (giờ tự học mỗi tuần), diem (điểm thi) có quan hệ tuyến tính dương cộng nhiễu, và nhom (có hoặc không học nhóm). (a) Vẽ scatter plot diem theo gio_hoc, tô màu theo nhom. (b) Tính hệ số tương quan Pearson giữa gio_hoc và diem. (c) Thêm đường hồi quy bằng sns.regplot. Hệ số tương quan dương có chứng minh học nhiều làm điểm tăng không?",
       "sns.scatterplot có tham số hue. Series.corr tính hệ số tương quan Pearson. regplot vẽ cả điểm lẫn đường, đặt scatter=False để chỉ lấy đường.",
       "Bước 1: sinh dữ liệu với numpy.random.default_rng và seed cố định: diem = 4 + 0,25 × gio_hoc + nhiễu. Bước 2: sns.scatterplot(data=df, x=\"gio_hoc\", y=\"diem\", hue=\"nhom\", ax=ax). Bước 3: r = df.gio_hoc.corr(df.diem), trong lời giải khoảng 0,9: tương quan dương mạnh. Bước 4: sns.regplot(data=df, x=\"gio_hoc\", y=\"diem\", scatter=False, ax=ax) thêm đường xu hướng và dải tin cậy. Bước 5: tương quan không chứng minh nhân quả: sinh viên học nhiều có thể khác sinh viên học ít ở nhiều điểm khác (nền tảng, môn chọn). Muốn kết luận nhân quả cần thí nghiệm có đối chứng hoặc lập luận thêm.",
       "Scatter có 60 điểm và chú giải theo nhóm (3 điểm). Hệ số tương quan tính đúng, dương (3 điểm). Có đường hồi quy (2 điểm). Phân biệt được tương quan với nhân quả (2 điểm).",
       r'''import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.collections
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    rng = np.random.default_rng(14)
    gio = rng.uniform(2, 20, 60)
    df = pd.DataFrame({
        "gio_hoc": gio,
        "diem": np.clip(4 + 0.25 * gio + rng.normal(0, 0.8, 60), 0, 10),
        "nhom": rng.choice(["học nhóm", "học một mình"], 60),
    })
    r = df.gio_hoc.corr(df.diem)
    print(f"hệ số tương quan: {r:.2f}")
    assert 0.7 < r < 0.95
    assert abs(r - np.corrcoef(df.gio_hoc, df.diem)[0, 1]) < 1e-12      # kiểm chéo bằng numpy

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.scatterplot(data=df, x="gio_hoc", y="diem", hue="nhom", ax=ax)
    sns.regplot(data=df, x="gio_hoc", y="diem", scatter=False, ax=ax)
    ax.set_xlabel("Giờ tự học mỗi tuần")
    ax.set_ylabel("Điểm thi")
    ax.set_title("Điểm thi theo giờ tự học")
    fig.savefig("gio-hoc-diem.png", dpi=120)

    so_diem = sum(len(c.get_offsets()) for c in ax.collections if isinstance(c, matplotlib.collections.PathCollection))
    assert so_diem == 60
    assert len(ax.lines) >= 1 and ax.get_legend() is not None
    assert os.path.getsize("gio-hoc-diem.png") > 0
    print("OK")
'''),
    ex("van_dung", "code",
       "So sánh phân phối thời gian phản hồi (mili giây) của hai phiên bản API: bản A tập trung quanh 120 ms, bản B nhanh hơn ở đa số yêu cầu nhưng có đuôi dài (dữ liệu giả lập trong lời giải, mỗi bản 500 yêu cầu). (a) Vẽ histogram chồng của hai bản với cùng bộ bin. (b) Vẽ KDE của hai bản. (c) Tính trung bình, trung vị và phân vị 95 của từng bản. Nếu chỉ nhìn trung bình thì kết luận gì, và phân vị 95 nói thêm điều gì?",
       "sns.histplot(data=df, x=..., hue=..., bins=...) dùng chung bin cho các nhóm. Series.quantile(0.95) tính phân vị 95.",
       "Bước 1: bản A: chuẩn, trung bình 120, độ lệch chuẩn 15. Bản B: 90% yêu cầu chuẩn quanh 90, 10% yêu cầu chậm quanh 300. Bước 2: histplot với hue=\"ban\" và bins=40 trên một Axes; kdeplot trên Axes thứ hai. Bước 3: tính các số tóm tắt bằng groupby(\"ban\")[\"ms\"].agg. Bản B có trung vị thấp hơn hẳn bản A (khoảng 92 so với 120), trung bình thấp hơn một chút (khoảng 109 so với 121), nhưng phân vị 95 cao hơn nhiều (khoảng 292 so với 145). Bước 4: chỉ nhìn trung bình thì B nhỉnh hơn; histogram và phân vị 95 cho thấy cứ 10 yêu cầu của B có 1 yêu cầu rất chậm. Với demo trước ban giám khảo, đuôi chậm đó là rủi ro, nên phải báo cáo cả phân vị chứ không chỉ trung bình.",
       "Hai hình phân phối dùng chung thang đo, có chú giải (4 điểm). Ba số tóm tắt đúng cho từng bản (3 điểm). Chỉ ra trung bình che mất đuôi dài và nêu hệ quả thực tế (3 điểm).",
       r'''import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    rng = np.random.default_rng(95)
    a = rng.normal(120, 15, 500)
    b = np.where(rng.random(500) < 0.9, rng.normal(90, 10, 500), rng.normal(300, 30, 500))
    df = pd.DataFrame({"ban": ["A"] * 500 + ["B"] * 500, "ms": np.concatenate([a, b])})

    tom_tat = df.groupby("ban")["ms"].agg(trung_binh="mean", trung_vi="median", p95=lambda s: s.quantile(0.95))
    print(tom_tat.round(1))
    assert tom_tat.loc["B", "trung_vi"] < tom_tat.loc["A", "trung_vi"] - 20
    assert tom_tat.loc["B", "trung_binh"] < tom_tat.loc["A", "trung_binh"]
    assert tom_tat.loc["B", "p95"] > tom_tat.loc["A", "p95"] + 100

    fig, (trai, phai) = plt.subplots(1, 2, figsize=(11, 4))
    sns.histplot(data=df, x="ms", hue="ban", bins=40, ax=trai)
    trai.set_title("Histogram thời gian phản hồi")
    trai.set_xlabel("Thời gian phản hồi (ms)")
    trai.set_ylabel("Số yêu cầu")
    sns.kdeplot(data=df, x="ms", hue="ban", ax=phai)
    phai.set_title("Mật độ ước lượng (KDE)")
    phai.set_xlabel("Thời gian phản hồi (ms)")
    fig.tight_layout()
    fig.savefig("phan-hoi.png", dpi=120)
    assert len(trai.patches) > 0 and len(phai.lines) == 2
    assert os.path.getsize("phan-hoi.png") > 0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm ve_bao_cao(df, duong_dan) tạo một Figure 3 ô từ bảng đo có các cột ngay (1 tới 30), nhiet, do_am, tram (hai trạm): ô 1 là line chart nhiệt độ theo ngày, mỗi trạm một đường; ô 2 là scatter độ ẩm theo nhiệt độ, tô màu theo trạm; ô 3 là histogram nhiệt độ của từng trạm. Yêu cầu: dùng sns.set_theme với bảng màu colorblind; mỗi ô có tiêu đề nêu câu hỏi mà ô đó trả lời và nhãn trục có đơn vị; hai trạm giữ cùng một màu ở cả ba ô; lưu PNG. Hàm trả về Figure để kiểm tra.",
       "Đặt hue_order giống nhau ở cả ba lời gọi để màu của từng trạm không đổi giữa các ô. sns.set_theme(style=\"whitegrid\", palette=\"colorblind\").",
       "Bước 1: sns.set_theme(style=\"whitegrid\", palette=\"colorblind\") một lần ở đầu hàm. Bước 2: thu_tu = sorted(df.tram.unique()); truyền hue=\"tram\", hue_order=thu_tu cho lineplot, scatterplot, histplot. Bước 3: fig, axes = plt.subplots(1, 3, figsize=(15, 4)). Bước 4: tiêu đề dạng câu hỏi: Nhiệt độ thay đổi thế nào trong tháng?; Nóng hơn thì ẩm hơn hay khô hơn?; Trạm nào dao động nhiệt nhiều hơn?. Nhãn trục: Ngày, Nhiệt độ (°C), Độ ẩm (%). Bước 5: fig.tight_layout(); fig.savefig(duong_dan). Bước 6: kiểm tra: 3 Axes đều có tiêu đề và hai nhãn trục; ô 1 có 2 đường dữ liệu; màu đường của trạm thứ nhất ở ô 1 trùng màu điểm của trạm đó ở ô 2. Bảng màu colorblind giúp người mù màu đỏ lục vẫn phân biệt được hai trạm.",
       "Ba ô đúng loại đồ thị (3 điểm). Tiêu đề và nhãn có đơn vị ở cả ba ô (3 điểm). Màu của từng trạm nhất quán giữa các ô (2 điểm). Dùng bảng màu colorblind và lưu được file (2 điểm).",
       r'''import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def ve_bao_cao(df, duong_dan):
    sns.set_theme(style="whitegrid", palette="colorblind")
    thu_tu = sorted(df["tram"].unique())
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    sns.lineplot(data=df, x="ngay", y="nhiet", hue="tram", hue_order=thu_tu, ax=axes[0])
    axes[0].set(title="Nhiệt độ thay đổi thế nào trong tháng?", xlabel="Ngày", ylabel="Nhiệt độ (°C)")
    sns.scatterplot(data=df, x="nhiet", y="do_am", hue="tram", hue_order=thu_tu, ax=axes[1])
    axes[1].set(title="Nóng hơn thì ẩm hơn hay khô hơn?", xlabel="Nhiệt độ (°C)", ylabel="Độ ẩm (%)")
    sns.histplot(data=df, x="nhiet", hue="tram", hue_order=thu_tu, bins=15, ax=axes[2])
    axes[2].set(title="Trạm nào dao động nhiệt nhiều hơn?", xlabel="Nhiệt độ (°C)", ylabel="Số ngày")
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=120)
    return fig


if __name__ == "__main__":
    rng = np.random.default_rng(30)
    ngay = np.arange(1, 31)
    hang = []
    for tram, nen, bien_do in (("Đà Lạt", 18, 1.5), ("Hà Nội", 29, 3.5)):
        nhiet = nen + bien_do * rng.normal(0, 1, 30)
        do_am = 95 - 1.2 * nhiet + rng.normal(0, 3, 30)
        hang.append(pd.DataFrame({"ngay": ngay, "nhiet": nhiet, "do_am": do_am, "tram": tram}))
    df = pd.concat(hang, ignore_index=True)

    fig = ve_bao_cao(df, "bao-cao.png")
    axes = fig.axes
    assert len(axes) == 3
    for ax in axes:
        assert ax.get_title().endswith("?") and ax.get_xlabel() and ax.get_ylabel()
    duong = [line for line in axes[0].lines if len(line.get_xdata()) == 30]
    assert len(duong) == 2
    mau_duong = mcolors.to_rgb(duong[0].get_color())
    mau_bang = sns.color_palette("colorblind")[0]
    assert all(abs(a - b) < 1e-6 for a, b in zip(mau_duong, mau_bang))      # trạm thứ nhất dùng màu đầu của bảng colorblind
    mau_diem = axes[1].collections[0].get_facecolors()
    assert any(all(abs(a - b) < 1e-6 for a, b in zip(m[:3], mau_bang)) for m in mau_diem)
    assert os.path.getsize("bao-cao.png") > 0
    print("OK")
'''),
    ],
    ["Scatter plot trả lời loại câu hỏi nào mà bar chart không trả lời được?",
     "Số bin của histogram quá ít hoặc quá nhiều gây ra vấn đề gì?",
     "Vì sao màu của cùng một nhóm phải giống nhau giữa các hình trong một báo cáo?"]),

lesson("K3", 15, "Sản phẩm K3: notebook phân tích một bộ dữ liệu mở của NASA", 5,
    "Hoàn thành một notebook đi từ câu hỏi, qua làm sạch dữ liệu và đồ thị, tới kết luận có số liệu về một bộ dữ liệu mở của NASA.",
    ["Đặt một câu hỏi trả lời được bằng dữ liệu",
     "Tải dữ liệu, ghi nguồn và ngày truy cập",
     "Làm sạch: kiểu dữ liệu, giá trị thiếu, dạng bảng",
     "Trả lời bằng ít nhất ba đồ thị có nhãn đầy đủ",
     "Ước lượng một xu hướng kèm độ không chắc chắn",
     "Viết kết luận và giới hạn của phân tích"],
    kaggle("Kaggle Learn: Data Visualization, bài 7 và 8", VIZ,
           "Bài 7 Final Project và bài 8 Creating Your Own Notebooks, làm theo hướng dẫn nhưng dùng bộ dữ liệu NASA ở mục Đọc mở rộng. Phần lớn thời gian của bài là làm sản phẩm theo đề ở trang module.",
           VIZ_NOTE),
    [fr("NASA GISS Surface Temperature Analysis (GISTEMP v4)", "https://data.giss.nasa.gov/gistemp/",
        "Trang chính của bộ dữ liệu: phần mô tả, link tới trang tải dữ liệu (data_v4.html) và phần hướng dẫn trích dẫn",
        "Bộ dữ liệu mở gợi ý cho sản phẩm: ước tính thay đổi nhiệt độ bề mặt toàn cầu của NASA GISS. Trang yêu cầu ghi tên trang kèm ngày truy cập và trích dẫn Lenssen và cộng sự (2024) khi dùng."),
     fr("JupyterLab Docs: Installation", "https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html",
        "Phần cài bằng pip và lệnh khởi động",
        "Cài JupyterLab trên máy mình (pip install jupyterlab, chạy jupyter lab) để làm notebook không phụ thuộc Kaggle.")],
    [("Final Project của Kaggle Learn Data Visualization", VIZ, "Bài 7 Final Project: phần Exercise hướng dẫn tự chọn dữ liệu và vẽ đồ thị đầu tiên")],
    [
    ex("nhan_biet", "code",
       "Nhiều bảng khí hậu có dạng rộng: mỗi hàng một năm, 12 cột tháng, giá trị thiếu ghi bằng một ký hiệu riêng. Cho bảng mẫu 4 năm trong lời giải (cột Year, Jan tới Dec, giá trị thiếu ghi ***). Hãy: (a) đọc bảng sao cho *** thành giá trị thiếu; (b) chuyển sang dạng dài với ba cột nam, thang, lech; (c) đếm số giá trị thiếu; (d) tính trung bình năm, chỉ lấy những năm có đủ ít nhất 10 tháng. Bảng thật tải về có thể khác bố cục này: luôn mở file ra xem trước khi viết mã đọc.",
       "pd.read_csv có tham số na_values. df.melt(id_vars=\"Year\", var_name=..., value_name=...) chuyển rộng thành dài. groupby rồi agg với count và mean.",
       "Bước 1: pd.read_csv(file, na_values=\"***\"): các cột tháng thành kiểu số, chỗ *** thành NaN. Bước 2: melt với id_vars=\"Year\" cho bảng 48 hàng (4 năm × 12 tháng); đổi tên cột thành nam, thang, lech. Bước 3: lech.isna().sum() bằng 5: năm 2023 thiếu 1 tháng, năm 2024 thiếu 4 tháng. Bước 4: groupby(\"nam\")[\"lech\"].agg([\"count\", \"mean\"]); lọc count ≥ 10: giữ 2021, 2022, 2023, loại 2024 (chỉ có 8 tháng). Bước 5: trung bình năm 2021 là 0,85 (12 tháng đều 0,85 trong bảng mẫu) và năm 2023 tính trên 11 tháng có số. Trung bình trên năm thiếu nhiều tháng sẽ lệch về mùa có số liệu, nên phải đặt ngưỡng số tháng tối thiểu và ghi rõ trong báo cáo.",
       "Đọc đúng giá trị thiếu (2 điểm). Bảng dài 48 hàng, 3 cột (3 điểm). Đếm đúng 5 giá trị thiếu (2 điểm). Lọc đúng năm đủ 10 tháng và tính đúng trung bình (3 điểm).",
       r'''import pandas as pd

BANG = """Year,Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec
2021,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85
2022,0.90,0.88,1.05,0.83,0.84,0.92,0.94,0.95,0.89,0.96,0.72,0.80
2023,0.87,0.97,1.20,1.00,0.93,1.08,1.19,1.19,1.48,1.34,1.42,***
2024,1.22,1.44,1.39,1.31,1.16,1.24,1.20,1.30,***,***,***,***
"""

if __name__ == "__main__":
    with open("bang-thang.csv", "w", encoding="utf-8") as f:
        f.write(BANG)
    rong = pd.read_csv("bang-thang.csv", na_values="***")
    assert all(pd.api.types.is_float_dtype(rong[c]) for c in rong.columns[1:])

    dai = rong.melt(id_vars="Year", var_name="thang", value_name="lech").rename(columns={"Year": "nam"})
    assert dai.shape == (48, 3)
    assert dai["lech"].isna().sum() == 5

    nam = dai.groupby("nam")["lech"].agg(["count", "mean"])
    du = nam[nam["count"] >= 10]
    print(nam.round(3))
    assert du.index.tolist() == [2021, 2022, 2023]
    assert nam.loc[2024, "count"] == 8
    assert abs(du.loc[2021, "mean"] - 0.85) < 1e-9
    tb_2023 = (0.87 + 0.97 + 1.20 + 1.00 + 0.93 + 1.08 + 1.19 + 1.19 + 1.48 + 1.34 + 1.42) / 11
    assert abs(du.loc[2023, "mean"] - tb_2023) < 1e-9
    print("OK")
'''),
    ex("van_dung", "code",
       "Chuỗi độ lệch nhiệt độ trung bình năm giả lập 1961 tới 2020 có xu hướng tăng 0,18 độ mỗi thập kỷ cộng nhiễu (sinh trong lời giải). Hãy: (a) tính trung bình trượt 10 năm; (b) ước lượng xu hướng tuyến tính theo độ mỗi thập kỷ bằng numpy.polyfit; (c) ước lượng độ không chắc chắn của xu hướng bằng bootstrap: lấy mẫu lại các năm có hoàn lại 1 000 lần, khớp lại, lấy phân vị 2,5 và 97,5 của hệ số góc; (d) vẽ chuỗi năm, đường trung bình trượt và đường xu hướng.",
       "Series.rolling(10).mean() cho trung bình trượt; 9 giá trị đầu là NaN. Hệ số góc theo năm nhân 10 thành theo thập kỷ. rng.integers(0, n, n) sinh chỉ số lấy mẫu có hoàn lại.",
       "Bước 1: sinh dữ liệu: lech = 0,018 × (năm − 1961) − 0,3 + nhiễu chuẩn 0,1. Bước 2: rolling(10).mean() cho 51 giá trị khác NaN; đường này mượt hơn chuỗi gốc. Bước 3: polyfit(năm, lech, 1) cho hệ số góc khoảng 0,018 độ mỗi năm, tức khoảng 0,18 độ mỗi thập kỷ (trong lời giải nằm giữa 0,15 và 0,21). Bước 4: bootstrap 1 000 lần cho khoảng 95% của xu hướng rộng cỡ ±0,015 độ mỗi thập kỷ quanh ước lượng; với seed trong lời giải, khoảng này là 0,164 tới 0,197 và chứa giá trị thật 0,18. Bước 5: vẽ ba lớp trên một Axes, có nhãn trục, đơn vị, chú giải; lưu PNG. Kết luận mẫu cho báo cáo: xu hướng 1961 tới 2020 là khoảng 0,18 độ mỗi thập kỷ, khoảng tin cậy 95% theo bootstrap ghi kèm.",
       "Trung bình trượt đúng số giá trị (2 điểm). Xu hướng theo thập kỷ trong khoảng cho phép (3 điểm). Khoảng bootstrap chứa giá trị thật và hẹp hơn ±0,05 (3 điểm). Hình đủ ba lớp có chú giải (2 điểm).",
       r'''import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

if __name__ == "__main__":
    rng = np.random.default_rng(1961)
    nam = np.arange(1961, 2021)
    lech = 0.018 * (nam - 1961) - 0.3 + rng.normal(0, 0.1, nam.size)
    chuoi = pd.Series(lech, index=nam)

    truot = chuoi.rolling(10).mean()
    assert truot.notna().sum() == 51

    goc, chan = np.polyfit(nam, lech, 1)
    moi_thap_ky = goc * 10
    assert 0.15 < moi_thap_ky < 0.21

    boot = []
    for _ in range(1000):
        i = rng.integers(0, nam.size, nam.size)
        boot.append(np.polyfit(nam[i], lech[i], 1)[0] * 10)
    duoi, tren = np.percentile(boot, [2.5, 97.5])
    print(f"xu hướng {moi_thap_ky:.3f} độ/thập kỷ, khoảng 95% bootstrap [{duoi:.3f}; {tren:.3f}]")
    assert duoi < 0.18 < tren
    assert tren - duoi < 0.10

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(nam, lech, "o", markersize=3, label="Độ lệch từng năm")
    ax.plot(nam, truot, label="Trung bình trượt 10 năm")
    ax.plot(nam, goc * nam + chan, "--", label=f"Xu hướng {moi_thap_ky:.2f} °C mỗi thập kỷ")
    ax.set_xlabel("Năm")
    ax.set_ylabel("Độ lệch nhiệt độ (°C)")
    ax.set_title("Chuỗi giả lập 1961–2020")
    ax.legend()
    fig.savefig("xu-huong.png", dpi=120)
    assert len(ax.lines) == 3 and os.path.getsize("xu-huong.png") > 0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết script kiem_tra_notebook(duong_dan) đọc một file .ipynb (là file JSON) và kiểm các yêu cầu của sản phẩm K3 kiểm được bằng máy: ô đầu tiên là markdown có tiêu đề cấp 1; có một ô markdown ghi nguồn dữ liệu chứa chữ NASA và một địa chỉ https; có ít nhất 3 đồ thị (ô code có output kiểu image/png); mọi ô code đã được chạy theo đúng thứ tự từ trên xuống; ô markdown cuối cùng có tiêu đề Kết luận. Hàm trả về list các mục chưa đạt (list rỗng nghĩa là đạt). Thử trên một notebook đạt và một notebook thiếu do lời giải tự dựng.",
       "Notebook là dict có khoá cells; mỗi ô có cell_type, source (chuỗi hoặc list chuỗi), và với ô code có execution_count, outputs. Output có đồ thị khi output[\"data\"] chứa khoá image/png.",
       "Bước 1: json.load file, lấy cells. Viết hàm van_ban(o) nối source thành một chuỗi. Bước 2: kiểm ô đầu: cell_type là markdown và bắt đầu bằng dấu # theo sau là dấu cách. Bước 3: tìm ô markdown có cả NASA và https://. Bước 4: đếm ô code có output mang image/png; cần từ 3. Bước 5: lấy execution_count của các ô code: không có None và là dãy tăng dần; nếu không, notebook chưa được chạy lại từ đầu (Restart and Run All) trước khi nộp. Bước 6: ô markdown cuối cùng có dòng tiêu đề chứa Kết luận. Bước 7: thử: notebook mẫu đầy đủ trả về list rỗng; notebook thiếu nguồn, chỉ có 1 đồ thị và chạy sai thứ tự trả về đúng 3 mục chưa đạt. Phần nội dung (câu hỏi có ý nghĩa không, kết luận có đúng với đồ thị không) máy không kiểm được; tự chấm theo rubric ở trang module.",
       "Kiểm đủ 5 yêu cầu (5 điểm). Notebook đạt trả về list rỗng (2 điểm). Notebook thiếu trả về đúng 3 mục (2 điểm). Nêu được phần nào phải tự chấm (1 điểm).",
       r'''import json


def van_ban(o):
    nguon = o.get("source", "")
    return "".join(nguon) if isinstance(nguon, list) else nguon


def kiem_tra_notebook(duong_dan):
    """Trả về list các yêu cầu chưa đạt của notebook sản phẩm K3."""
    with open(duong_dan, encoding="utf-8") as f:
        cells = json.load(f)["cells"]
    loi = []
    markdown = [o for o in cells if o["cell_type"] == "markdown"]
    code = [o for o in cells if o["cell_type"] == "code"]

    if not cells or cells[0]["cell_type"] != "markdown" or not van_ban(cells[0]).lstrip().startswith("# "):
        loi.append("ô đầu tiên phải là markdown có tiêu đề cấp 1")
    if not any("NASA" in van_ban(o) and "https://" in van_ban(o) for o in markdown):
        loi.append("thiếu ô ghi nguồn dữ liệu (NASA, có địa chỉ https)")
    so_hinh = sum(1 for o in code if any("image/png" in out.get("data", {}) for out in o.get("outputs", [])))
    if so_hinh < 3:
        loi.append(f"mới có {so_hinh} đồ thị, cần từ 3")
    thu_tu = [o.get("execution_count") for o in code]
    if None in thu_tu or thu_tu != sorted(thu_tu):
        loi.append("các ô code chưa được chạy lại theo thứ tự từ trên xuống")
    if not markdown or "Kết luận" not in van_ban(markdown[-1]):
        loi.append("ô markdown cuối cùng phải là phần Kết luận")
    return loi


def o_md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text}


def o_code(n, co_hinh):
    outputs = [{"output_type": "display_data", "data": {"image/png": "iVBORw0KGgo="}, "metadata": {}}] if co_hinh else []
    return {"cell_type": "code", "metadata": {}, "execution_count": n, "source": "pass", "outputs": outputs}


def ghi(ten, cells):
    with open(ten, "w", encoding="utf-8") as f:
        json.dump({"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5}, f)


if __name__ == "__main__":
    ghi("dat.ipynb", [
        o_md("# Nhiệt độ toàn cầu thay đổi thế nào từ 1961?"),
        o_md("Nguồn: NASA GISS, GISTEMP v4, https://data.giss.nasa.gov/gistemp/, truy cập ngày ..."),
        o_code(1, False), o_code(2, True), o_code(3, True), o_code(4, True),
        o_md("## Kết luận\nXu hướng ... kèm giới hạn của phân tích."),
    ])
    ghi("thieu.ipynb", [
        o_md("# Phân tích"),
        o_code(3, True), o_code(1, False),
        o_md("## Kết luận"),
    ])
    assert kiem_tra_notebook("dat.ipynb") == []
    thieu = kiem_tra_notebook("thieu.ipynb")
    for dong in thieu:
        print("CHƯA ĐẠT:", dong)
    assert len(thieu) == 3
    print("OK")
'''),
    ],
    ["Câu hỏi của notebook có trả lời được bằng chính bộ dữ liệu đã chọn không?",
     "Người đọc có biết dữ liệu lấy ở đâu, ngày nào, và bạn đã bỏ hay điền những giá trị nào không?",
     "Kết luận của bạn có kèm con số và độ không chắc chắn không?"]),
]
