from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
KG = "https://www.kaggle.com/code/alexisbcook/"
PKG = "Kaggle Learn, khoá Intermediate Machine Learning (7 bài, 4 giờ theo trang), miễn phí"
KG_NOTE = OPENED + " bằng trình duyệt: phần Tutorial đọc được không cần đăng nhập; phần Exercise cần tài khoản Kaggle miễn phí. Trang ghi khoá này là Legacy, không còn bảo trì, nên mã mẫu có thể lệch phiên bản thư viện mới."
HAN = "https://hanlab.mit.edu/courses/2024-fall-65940"
PHAN = "MIT 6.5940 TinyML and Efficient Deep Learning Computing (Fall 2024, Song Han), trang khoá học công khai"
HAN_NOTE = OPENED + ": trang khoá có lịch học, slide PDF và video YouTube cho từng lecture, xem không cần tài khoản. Trang ghi bản quyền MIT Han Lab, không ghi giấy phép mở, nên chỉ dẫn link."
OLL = "https://openlearninglibrary.mit.edu/courses/course-v1:MITx+6.036+1T2019/jump_to/block-v1:MITx+6.036+1T2019+type@sequential+block@neural_networks_2"
ORT = "https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html"
NN = "https://introml.mit.edu/notes/neural_networks.html"

LESSONS = [
lesson("R7", 1, "Kaggle Intermediate ML, phần 1: giá trị thiếu, biến phân loại, pipeline", 2.5,
    "Tăng độ chính xác ở chỗ rẻ nhất: xử lý đúng giá trị thiếu và biến phân loại; gói tiền xử lý và mô hình thành một pipeline để lúc huấn luyện và lúc suy luận dùng cùng một phép biến đổi.",
    ["Ba cách xử lý giá trị thiếu: bỏ cột, điền, điền kèm cờ",
     "Ordinal encoding cho biến có thứ tự, one-hot cho biến không",
     "Giá trị lạ khi suy luận: handle_unknown='ignore'",
     "Pipeline chỉ fit tiền xử lý trên tập huấn luyện",
     "Lưu cả pipeline, không lưu riêng mô hình"],
    src("Intermediate Machine Learning: Missing Values", PKG, KG + "missing-values",
        "Bài 2 Missing Values (Three Approaches, Example, Conclusion); rồi bài 3 Categorical Variables và bài 4 Pipelines theo menu Course step của trang.",
        KG_NOTE),
    [fr("Kaggle Learn: Intermediate Machine Learning, danh sách bài", "https://www.kaggle.com/learn/intermediate-machine-learning", "Bài 3 Categorical Variables, bài 4 Pipelines",
        "Trang có link tutorial và exercise của cả bảy bài."),
     fr("scikit-learn: Pipelines and composite estimators", "https://scikit-learn.org/stable/modules/compose.html", "Mục 8.1.1 Pipeline và 8.1.4 ColumnTransformer for heterogeneous data",
        "Tài liệu chính thức, đúng với phiên bản scikit-learn hiện hành.")],
    [("Kaggle: Intermediate Machine Learning, Exercise của bài 2, 3, 4", "https://www.kaggle.com/learn/intermediate-machine-learning", "Cột Exercise ở hàng Missing Values, Categorical Variables, Pipelines (cần đăng nhập)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Bộ dữ liệu giá phòng trọ có các cột: diện tích (thiếu 5%), số năm xây (thiếu 45%), quận (12 giá trị), tình trạng (kém, trung bình, tốt), mã tin (mỗi dòng một giá trị). (a) Chọn cách xử lý cho từng cột và nêu lý do. (b) Vì sao tính trung vị trên toàn bộ dữ liệu trước khi tách validation là sai? (c) Khi chạy thật xuất hiện quận mới chưa có trong tập huấn luyện thì điều gì xảy ra với one-hot encoder mặc định?",
       "Cột thiếu nhiều có thể mang thông tin ở chính việc nó thiếu.",
       "(a) Diện tích: điền trung vị. Số năm xây: điền kèm cờ thiếu, so với phương án bỏ cột bằng validation. Quận: one-hot. Tình trạng: ordinal vì có thứ tự. Mã tin: bỏ, không mang thông tin và gây học thuộc. (b) Trung vị khi đó chứa thông tin của tập validation, điểm đo lạc quan hơn thực tế. (c) Báo lỗi; đặt handle_unknown='ignore' thì mọi cột one-hot của quận đó bằng 0.",
       "(a) năm cột có lý do (5 điểm). (b) đúng khái niệm rò rỉ (3 điểm). (c) 2 điểm."),
    ex("van_dung", "code",
       "Sinh dữ liệu giá phòng có giá trị thiếu và biến phân loại, trong đó tập validation có một quận chưa từng gặp. So sai số tuyệt đối trung bình (MAE) của hai pipeline cùng mô hình rừng ngẫu nhiên: (1) bỏ mọi cột có giá trị thiếu và mọi cột chữ; (2) ColumnTransformer điền trung vị kèm cờ thiếu cho cột số, one-hot cho cột chữ. Kiểm pipeline (2) tốt hơn và không lỗi khi gặp quận lạ.",
       "SimpleImputer(strategy='median', add_indicator=True); OneHotEncoder(handle_unknown='ignore').",
       "Bước 1: sinh dữ liệu với hạt giống cố định. Bước 2: tách train và validation, đổi một phần quận ở validation thành giá trị lạ. Bước 3: hai pipeline, cùng RandomForestRegressor. Bước 4: so MAE. Bỏ cột làm mất diện tích và quận, hai yếu tố quyết định giá, nên sai số lớn hơn nhiều.",
       "Tiền xử lý nằm trong pipeline (4 điểm). Quận lạ không gây lỗi (3 điểm). So sánh công bằng cùng mô hình (3 điểm).",
       r'''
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
'''),
    ex("mo_rong", "code",
       "Chứng minh lỗi 'lệch giữa huấn luyện và suy luận' (training-serving skew). Huấn luyện một mô hình với StandardScaler. Ở phía phục vụ, thử hai cách: (1) nạp lại cả pipeline từ tệp joblib; (2) chỉ nạp mô hình rồi chuẩn hoá lại lô dữ liệu mới bằng trung bình của chính lô đó. Với một lô lệch phân bố (chỉ toàn khách lớn tuổi), đo độ chính xác của hai cách và chỉ ra cách (2) sai mà không báo lỗi.",
       "Lô mới lệch phân bố: chọn các dòng có đặc trưng quan trọng nằm ở một phía.",
       "Bước 1: huấn luyện pipeline, lưu joblib. Bước 2: lấy lô chỉ gồm các dòng có đặc trưng thứ nhất lớn. Bước 3: cách (1) dùng trung bình đã học, độ chính xác giữ nguyên. Bước 4: cách (2) kéo lô về trung bình 0 nên mô hình tưởng khách lớn tuổi là khách trung bình, độ chính xác giảm mạnh. Chỉ nạp tệp joblib do chính mình tạo: joblib có thể chạy mã khi nạp.",
       "Tái hiện được lỗi bằng số (5 điểm). Lưu và nạp cả pipeline (3 điểm). Nêu rủi ro khi nạp tệp joblib lạ (2 điểm).",
       r'''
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
'''),
    ],
    ["Khi nào nên thêm cờ 'giá trị này từng bị thiếu'?",
     "Vì sao phải lưu cả pipeline?",
     "Điều gì xảy ra khi suy luận gặp giá trị phân loại lạ?"]),

lesson("R7", 2, "Kaggle Intermediate ML, phần 2: cross-validation, XGBoost, rò rỉ dữ liệu", 2.5,
    "Đo đúng trước khi tối ưu: dùng cross-validation khi dữ liệu ít, phát hiện rò rỉ dữ liệu làm điểm số đẹp giả, và chọn số cây của gradient boosting theo cả độ chính xác lẫn thời gian suy luận.",
    ["Cross-validation cho ước lượng ổn định hơn một lần tách",
     "Boosting thêm từng cây để sửa lỗi phần còn lại",
     "Early stopping chọn số cây theo tập validation",
     "Rò rỉ: dùng thông tin không có lúc dự đoán thật",
     "Mọi bước học từ dữ liệu phải nằm trong từng fold"],
    src("Intermediate Machine Learning: Cross-Validation", PKG, KG + "cross-validation",
        "Bài 5 Cross-Validation; rồi bài 6 XGBoost và bài 7 Data Leakage theo menu Course step của trang.",
        KG_NOTE),
    [fr("scikit-learn: Common pitfalls and recommended practices", "https://scikit-learn.org/stable/common_pitfalls.html", "Mục 12.1 Inconsistent preprocessing và 12.2 Data leakage",
        "Ví dụ chính thức về rò rỉ khi chọn đặc trưng, cùng ý với bài tập 2."),
     fr("Kaggle Learn: Intermediate Machine Learning, danh sách bài", "https://www.kaggle.com/learn/intermediate-machine-learning", "Bài 6 XGBoost, bài 7 Data Leakage",
        "Link tutorial và exercise của hai bài còn lại.")],
    [("Kaggle: Intermediate Machine Learning, Exercise của bài 5, 6, 7", "https://www.kaggle.com/learn/intermediate-machine-learning", "Cột Exercise ở hàng Cross-Validation, XGBoost, Data Leakage (cần đăng nhập)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Mỗi tình huống có rò rỉ không, vì sao, sửa thế nào? (a) Dự đoán khách có trả nợ không, đặc trưng gồm 'số lần bị gọi nhắc nợ'. (b) Dự báo điện tiêu thụ ngày mai, tách train và validation bằng xáo trộn ngẫu nhiên. (c) Phân loại ảnh X-quang, một bệnh nhân có nhiều ảnh nằm ở cả hai tập. (d) Chuẩn hoá đặc trưng bằng pipeline bên trong từng fold.",
       "Hỏi: tại thời điểm dự đoán thật, thông tin này đã có chưa?",
       "(a) Có, rò rỉ mục tiêu: việc nhắc nợ chỉ xảy ra sau khi khách chậm trả; bỏ đặc trưng đó hoặc chỉ dùng số liệu trước ngày vay. (b) Có: mô hình thấy tương lai để đoán quá khứ; tách theo thời gian. (c) Có: mô hình nhận ra bệnh nhân; tách theo bệnh nhân (GroupKFold). (d) Không.",
       "(a), (b), (c) đúng loại rò rỉ và cách sửa (3 điểm mỗi câu). (d) 1 điểm."),
    ex("van_dung", "code",
       "Tạo dữ liệu nhiễu thuần tuý: 100 mẫu, 5000 đặc trưng ngẫu nhiên, nhãn ngẫu nhiên. Đo độ chính xác 5-fold của hai cách: (1) chọn 20 đặc trưng tương quan cao nhất trên toàn bộ dữ liệu rồi mới cross-validation; (2) đặt bước chọn đặc trưng trong pipeline. Nhãn là ngẫu nhiên nên kết quả đúng phải quanh 0,5. Lặp 10 hạt giống và so trung bình.",
       "SelectKBest(f_classif, k=20). Cách (2): make_pipeline(SelectKBest(...), LogisticRegression()).",
       "Bước 1: sinh X, y ngẫu nhiên. Bước 2: cách (1) đã nhìn nhãn của mọi fold khi chọn đặc trưng nên điểm rất cao dù không có tín hiệu. Bước 3: cách (2) chọn lại ở từng fold, điểm quanh 0,5. Bước 4: trung bình trên 10 hạt giống.",
       "Tái hiện điểm số giả (4 điểm). Pipeline đúng (4 điểm). Lặp nhiều hạt giống (2 điểm).",
       r'''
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
'''),
    ex("mo_rong", "code",
       "Chọn số cây cho mô hình gradient boosting khi điểm thi tính cả tốc độ. Huấn luyện GradientBoostingRegressor với 600 cây, dùng staged_predict để lấy MAE trên validation theo số cây. Tìm số cây tốt nhất, rồi tìm số cây nhỏ nhất có MAE không tệ hơn quá 2% so với tốt nhất. Huấn luyện lại bản nhỏ và đo thời gian suy luận của hai bản (lấy trung vị của nhiều lần đo). Báo cáo đánh đổi trên tập test chưa dùng lần nào.",
       "staged_predict trả về dự đoán sau từng cây nên không phải huấn luyện lại nhiều lần.",
       "Bước 1: tách train, validation, test. Bước 2: đường cong MAE theo số cây. Bước 3: áp ngưỡng 2%. Bước 4: đo thời gian bằng perf_counter, bỏ vài lần đầu, lấy trung vị. Bước 5: đánh giá trên test. Số mili giây tuỳ máy, nên phần kiểm tự động chỉ dựa trên số cây và MAE. XGBoost làm tương tự với early_stopping_rounds và iteration_range.",
       "Chọn bằng validation, báo cáo bằng test (4 điểm). Ngưỡng đánh đổi rõ (3 điểm). Cách đo thời gian hợp lý (3 điểm).",
       r'''
import time
import numpy as np
from sklearn.datasets import make_friedman1
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def do_ms(mo_hinh, X, lan=30):
    t = []
    for _ in range(lan + 5):
        t0 = time.perf_counter(); mo_hinh.predict(X); t.append((time.perf_counter() - t0) * 1000)
    return float(np.median(t[5:]))            # bỏ 5 lần làm nóng


if __name__ == "__main__":
    X, y = make_friedman1(n_samples=4000, noise=1.0, random_state=0)
    Xtr, Xcon, ytr, ycon = train_test_split(X, y, test_size=0.5, random_state=0)
    Xva, Xte, yva, yte = train_test_split(Xcon, ycon, test_size=0.5, random_state=0)
    tham_so = dict(learning_rate=0.1, max_depth=3, random_state=0)
    lon = GradientBoostingRegressor(n_estimators=600, **tham_so).fit(Xtr, ytr)
    mae = np.array([mean_absolute_error(yva, p) for p in lon.staged_predict(Xva)])
    tot = int(mae.argmin()) + 1
    nho_n = int(np.argmax(mae <= 1.02 * mae.min())) + 1
    print(f"tốt nhất trên validation: {tot} cây, MAE {mae.min():.3f}; đủ tốt (trong 2%): {nho_n} cây")

    ban_tot = GradientBoostingRegressor(n_estimators=tot, **tham_so).fit(Xtr, ytr)
    ban_nho = GradientBoostingRegressor(n_estimators=nho_n, **tham_so).fit(Xtr, ytr)
    print("| bản | số cây | MAE test | ms cho 1000 dòng |\n|---|---|---|---|")
    kq = {}
    for ten, m in (("tốt nhất", ban_tot), ("gọn", ban_nho)):
        kq[ten] = mean_absolute_error(yte, m.predict(Xte))
        print(f"| {ten} | {m.n_estimators_} | {kq[ten]:.3f} | {do_ms(m, Xte):.2f} |")
    assert nho_n < tot and kq["gọn"] < 1.05 * kq["tốt nhất"]
    print("OK")
'''),
    ],
    ["Rò rỉ dữ liệu là gì, cho một ví dụ của bạn?",
     "Vì sao chọn đặc trưng phải nằm trong từng fold?",
     "Chọn số cây thế nào khi bài thi tính cả thời gian?"]),

lesson("R7", 3, "MIT 6.036 Week 7: tối ưu huấn luyện để tăng độ chính xác", 2.5,
    "Đọc lại tuần 7 của 6.036 theo hướng thực dụng: chọn bộ tối ưu và learning rate có hệ thống, dùng dropout, weight decay, early stopping khi dữ liệu ít, và so sánh bằng nhiều hạt giống thay vì một lần chạy may rủi.",
    ["Momentum lấy trung bình trượt của gradient",
     "Adam chia bước theo độ lớn gradient gần đây",
     "Learning rate là siêu tham số cần thử đầu tiên",
     "Dropout, weight decay, early stopping giảm overfitting",
     "So sánh trên nhiều hạt giống, báo cáo trung bình và độ lệch"],
    src("6.036 Week 7: Making NN's Work", "MIT Open Learning Library, 6.036 Introduction to Machine Learning", OLL,
        "Xem lại các video về batch gradient descent, momentum, Adam, dropout và batch normalization trong mục Making NN's Work. Đã học lần đầu ở bài K5-B15; lần này ghi ra quy trình thử siêu tham số của bạn.",
        "Trang được mở và kiểm ở bài K5-B15 ngày 31/12/2026: xem được không cần đăng nhập; phần Exercises, Homework cần tài khoản miễn phí.",
        youtube_id="S4l7XuMVxwA"),
    [fr("MIT 6.390 notes, Chapter 6: Neural Networks", NN, "Mục 6.7 Optimizing neural network parameters và 6.8 Regularization",
        "Công thức của từng kỹ thuật, bản ghi chú mới hơn của cùng khoá."),
     fr("MIT 6.390 notes, Appendix B: Optimizing Neural Networks", "https://introml.mit.edu/notes/neural_network_appendix.html", "Mục B.1 Momentum and adaptive learning rates",
        "Suy ra Adam từng bước để đối chiếu với bài tập 1.")],
    [("6.036 Week 7: Making NN's Work", OLL, "Các câu hỏi xen giữa video; phần Homework cần tài khoản miễn phí")],
    [
    ex("nhan_biet", "tinh_toan",
       "Một tham số w = 1, hàm mất mát L(w) = w². Dùng Adam với learning rate 0,1, β1 = 0,9, β2 = 0,999, ε bỏ qua. (a) Tính tay hai bước đầu của w. (b) Làm lại với L(w) = 100·w². (c) So sánh hai kết quả và giải thích. (d) SGD với cùng learning rate 0,1 cho hai hàm này sẽ ra sao?",
       "Sau hiệu chỉnh độ lệch ở bước 1: m̂ = g và v̂ = g², nên bước đi bằng learning rate nhân dấu của g.",
       "(a) Bước 1: g = 2, m̂ = 2, v̂ = 4, w = 1 − 0,1 = 0,9. Bước 2: g = 1,8; m = 0,9·0,2 + 0,1·1,8 = 0,36, m̂ = 0,36/0,19 = 1,8947; v = 0,999·0,004 + 0,001·3,24 = 0,007236, v̂ = 0,007236/0,001999 = 3,6198; w = 0,9 − 0,1·1,8947/1,9026 = 0,8004. (b) Giống hệt: 0,9 rồi 0,8004. (c) Nhân hàm mất mát với hằng số thì m̂ và căn của v̂ cùng nhân lên, tỉ số không đổi, nên Adam ít nhạy với tỉ lệ của gradient. (d) L = w²: w = 1 − 0,1·2 = 0,8, hội tụ. L = 100w²: w = 1 − 0,1·200 = −19, phân kỳ.",
       "(a) đúng hai bước (4 điểm). (b), (c) 3 điểm. (d) 3 điểm.",
       r'''
import math


def adam(he_so, buoc=2, w=1.0, lr=0.1, b1=0.9, b2=0.999):
    m = v = 0.0
    ra = []
    for t in range(1, buoc + 1):
        g = 2 * he_so * w
        m, v = b1 * m + (1 - b1) * g, b2 * v + (1 - b2) * g * g
        w -= lr * (m / (1 - b1 ** t)) / math.sqrt(v / (1 - b2 ** t))
        ra.append(w)
    return ra


if __name__ == "__main__":
    a, b = adam(1), adam(100)
    print("Adam, L = w²:    ", [round(x, 4) for x in a])
    print("Adam, L = 100w²: ", [round(x, 4) for x in b])
    print("SGD một bước:    ", 1 - 0.1 * 2, "và", 1 - 0.1 * 200)
    assert [round(x, 4) for x in a] == [0.9, 0.8004]
    assert all(math.isclose(x, y, rel_tol=1e-9) for x, y in zip(a, b))
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm thử learning rate cho SGD, SGD có momentum và Adam trên bộ chữ số viết tay có sẵn trong scikit-learn, cùng một mạng nhỏ, cùng số epoch. Mỗi cấu hình chạy 3 hạt giống, báo cáo trung bình độ chính xác validation. In bảng 3 bộ tối ưu × 4 learning rate, rút ra: learning rate sai làm hỏng cả bộ tối ưu tốt, và mỗi bộ tối ưu có vùng learning rate riêng.",
       "Dùng torch.manual_seed cho từng hạt giống. Không nhìn tập test khi chọn.",
       "Bước 1: tách train và validation cố định. Bước 2: hàm huấn luyện trả về độ chính xác. Bước 3: lưới 3 × 4 × 3 lần chạy. Bước 4: in bảng, chọn ô tốt nhất của mỗi hàng. Kết quả: SGD thường cần learning rate lớn hơn Adam khoảng một đến hai bậc; Adam ở learning rate quá lớn kém hẳn.",
       "Lưới thử có hệ thống (4 điểm). Trung bình nhiều hạt giống (3 điểm). Kết luận khớp số liệu (3 điểm).",
       r'''
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True)
Xtr, Xva, ytr, yva = train_test_split(X / 16, y, test_size=0.4, random_state=0, stratify=y)
Xtr, Xva = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xva))
ytr, yva = torch.tensor(ytr), torch.tensor(yva)
TOI_UU = {"SGD": lambda p, lr: torch.optim.SGD(p, lr=lr),
          "SGD + momentum": lambda p, lr: torch.optim.SGD(p, lr=lr, momentum=0.9),
          "Adam": lambda p, lr: torch.optim.Adam(p, lr=lr)}


def huan_luyen(ten, lr, seed, epoch=8, lo=32):
    torch.manual_seed(seed)
    mang = torch.nn.Sequential(torch.nn.Linear(64, 64), torch.nn.ReLU(), torch.nn.Linear(64, 10))
    opt = TOI_UU[ten](mang.parameters(), lr)
    for _ in range(epoch):
        for i in torch.randperm(len(Xtr)).split(lo):
            opt.zero_grad()
            torch.nn.functional.cross_entropy(mang(Xtr[i]), ytr[i]).backward()
            opt.step()
    with torch.no_grad():
        return (mang(Xva).argmax(1) == yva).float().mean().item()


if __name__ == "__main__":
    LR = [0.001, 0.01, 0.1, 1.0]
    bang = {ten: [sum(huan_luyen(ten, lr, s) for s in range(3)) / 3 for lr in LR] for ten in TOI_UU}
    print("| bộ tối ưu | " + " | ".join(f"lr={lr}" for lr in LR) + " |\n|" + "---|" * 5)
    for ten, hang in bang.items():
        print(f"| {ten} | " + " | ".join(f"{a:.3f}" for a in hang) + " |")
    tot = {ten: LR[max(range(4), key=lambda i: hang[i])] for ten, hang in bang.items()}
    print("learning rate tốt nhất:", tot)
    assert tot["Adam"] < tot["SGD"] and min(bang["Adam"]) < 0.5 and max(map(max, bang.values())) > 0.95
    print("OK")
'''),
    ex("mo_rong", "code",
       "Dữ liệu ít: chỉ 200 ảnh chữ số để huấn luyện. So bốn cấu hình của cùng một mạng rộng: không điều chuẩn; weight decay; dropout; tăng cường dữ liệu bằng dịch ảnh một điểm ảnh. Mỗi cấu hình 5 hạt giống. Trước khi chạy, ghi dự đoán của bạn. Báo cáo trung bình và độ lệch chuẩn, rồi nói cấu hình nào khác mốc so sánh thật, cấu hình nào chưa đủ bằng chứng, và dự đoán của bạn sai ở đâu.",
       "Dịch ảnh: thêm viền 0 rồi cắt lại khung 8 × 8 lệch một ô. So hiệu trung bình với độ lệch chuẩn. Tự hỏi: ảnh trong bộ này đã được căn giữa chưa?",
       "Bước 1: cố định 200 mẫu huấn luyện, phần còn lại để đánh giá. Bước 2: thêm từng kỹ thuật, giữ nguyên mọi thứ khác. Bước 3: 5 hạt giống. Bước 4: đọc kết quả. Weight decay và dropout chênh ít hơn độ nhiễu: chưa đủ bằng chứng. Tăng cường bằng dịch ảnh lại làm kém đi rõ rệt (khoảng 2,5 điểm phần trăm): chữ số ở đây đã căn giữa trong khung 8 × 8, dịch một ô tạo ra ảnh không có trong tập test và làm mất nét ở mép. Bài học: tăng cường dữ liệu chỉ giúp khi mô phỏng đúng biến thiên của dữ liệu thật, và phải đo.",
       "Bốn cấu hình chỉ khác một yếu tố (4 điểm). Trung bình và độ lệch chuẩn (3 điểm). Kết luận không nói quá (3 điểm).",
       r'''
import statistics as st
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X / 16, y, train_size=200, random_state=0, stratify=y)
Xtr, Xte = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xte))
ytr, yte = torch.tensor(ytr), torch.tensor(yte)


def dich(x):
    """Dịch cả lô ảnh tối đa một điểm ảnh theo mỗi chiều, phần trống điền 0."""
    dy, dx = (int(v) for v in torch.randint(-1, 2, (2,)))
    anh = torch.nn.functional.pad(x.view(-1, 1, 8, 8), (1, 1, 1, 1))
    return anh[:, :, 1 + dy:9 + dy, 1 + dx:9 + dx].reshape(-1, 64)


def chay(seed, wd=0.0, p=0.0, tang_cuong=False, buoc=400):
    torch.manual_seed(seed)
    mang = torch.nn.Sequential(torch.nn.Linear(64, 256), torch.nn.ReLU(), torch.nn.Dropout(p), torch.nn.Linear(256, 10))
    opt = torch.optim.AdamW(mang.parameters(), lr=0.003, weight_decay=wd)
    for _ in range(buoc):
        i = torch.randint(0, len(Xtr), (32,))
        opt.zero_grad()
        torch.nn.functional.cross_entropy(mang(dich(Xtr[i]) if tang_cuong else Xtr[i]), ytr[i]).backward()
        opt.step()
    mang.eval()
    with torch.no_grad():
        return (mang(Xte).argmax(1) == yte).float().mean().item()


if __name__ == "__main__":
    CH = {"không điều chuẩn": {}, "weight decay 0,1": {"wd": 0.1}, "dropout 0,5": {"p": 0.5}, "tăng cường dữ liệu": {"tang_cuong": True}}
    kq = {ten: [chay(s, **c) for s in range(5)] for ten, c in CH.items()}
    goc = st.mean(kq["không điều chuẩn"])
    for ten, a in kq.items():
        chenh, lech = st.mean(a) - goc, max(st.stdev(a), st.stdev(kq["không điều chuẩn"]))
        ket = "mốc so sánh" if ten == "không điều chuẩn" else ("khác biệt rõ" if abs(chenh) > 2 * lech else "chưa đủ bằng chứng")
        print(f"{ten:20s} {st.mean(a):.4f} ± {st.stdev(a):.4f}  chênh {chenh:+.4f}  {ket}")
    assert st.mean(kq["tăng cường dữ liệu"]) < goc - 0.01      # dịch ảnh hại ở bộ dữ liệu đã căn giữa
    assert abs(st.mean(kq["dropout 0,5"]) - goc) < 0.01
    print("OK")
'''),
    ],
    ["Vì sao nhân hàm mất mát với 100 không đổi bước đi của Adam?",
     "Bạn thử siêu tham số nào trước?",
     "Khi nào mức tăng 0,3% là chưa đủ bằng chứng?"]),

lesson("R7", 4, "MIT 6.5940 Lecture 3: Pruning, cắt tỉa mạng", 3,
    "Làm mô hình nhỏ đi bằng cách bỏ bớt trọng số: phân biệt cắt tỉa rời rạc và cắt tỉa theo cấu trúc, tính được số tham số và số phép nhân còn lại, tinh chỉnh lại sau khi cắt, và biết vì sao nhiều số 0 chưa chắc đã chạy nhanh hơn.",
    ["Cắt tỉa theo độ lớn: bỏ trọng số gần 0",
     "Cắt rời rạc giữ độ chính xác tốt nhưng cần phần cứng hỗ trợ",
     "Cắt theo cấu trúc bỏ hẳn nơ-ron, chạy nhanh ngay",
     "Tinh chỉnh lại sau khi cắt để lấy lại độ chính xác",
     "MAC đếm phép nhân cộng, không phải thời gian thật"],
    src("6.5940 Lecture 3: Pruning and Sparsity (Part I)", PHAN, HAN,
        "Video và slide Lecture 3; xem thêm Lecture 4 (Part II) phần chọn tỉ lệ cắt cho từng lớp và fine-tuning. Lab 1 trên trang là bài thực hành cắt tỉa.",
        HAN_NOTE, youtube_id="EjsB0WgIfUM"),
    [fr("PyTorch: Pruning Tutorial", "https://docs.pytorch.org/tutorials/intermediate/pruning_tutorial.html", "Toàn bộ trang",
        "Công cụ torch.nn.utils.prune: mặt nạ, cắt toàn cục, cắt theo cấu trúc."),
     fr("MIT 6.S191 Lecture 6: New Frontiers", "https://introtodeeplearning.com/2026/index.html", "Phần giới hạn của học sâu hiện nay",
        "Bối cảnh: vì sao mô hình ngày càng lớn và nhu cầu thu nhỏ (đã học ở K6-B12).")],
    [("6.5940 Lab 1: Pruning", HAN, "Link Colab ở cột Logistics, hàng Lecture 4 (cần tài khoản Google để chạy)")],
    [
    ex("nhan_biet", "tinh_toan",
       "Lớp tích chập có 64 kênh vào, 128 kênh ra, bộ lọc 3 × 3, không bias, đầu ra 28 × 28. (a) Tính số tham số và số MAC. (b) Cắt rời rạc 75% trọng số: còn bao nhiêu tham số khác 0? Trên GPU thông thường có nhanh hơn 4 lần không? (c) Cắt theo cấu trúc bỏ một nửa kênh ra của lớp này; lớp kế tiếp (128 vào, 256 ra, 3 × 3, đầu ra 14 × 14) giảm bao nhiêu MAC?",
       "Tham số = kênh vào × kênh ra × 3 × 3. MAC = tham số × số vị trí đầu ra.",
       "(a) Tham số: 64 · 128 · 9 = 73.728. MAC: 73.728 · 784 = 57.802.752. (b) Còn 18.432. Không: phép nhân ma trận đặc vẫn nhân cả số 0; cần định dạng thưa và phần cứng hoặc thư viện hỗ trợ. (c) Lớp kế tiếp ban đầu: 128 · 256 · 9 · 196 = 57.802.752 MAC; còn 64 kênh vào nên giảm một nửa, còn 28.901.376. Bỏ kênh lợi hai lần, ở lớp này và lớp sau.",
       "(a) 3 điểm. (b) 3 điểm. (c) 4 điểm.",
       r'''
def conv(vao, ra, k, cao, rong):
    tham_so = vao * ra * k * k
    return tham_so, tham_so * cao * rong


if __name__ == "__main__":
    p1, mac1 = conv(64, 128, 3, 28, 28)
    print("lớp 1:", p1, "tham số,", mac1, "MAC; cắt rời rạc 75% còn", p1 // 4)
    _, truoc = conv(128, 256, 3, 14, 14)
    _, sau = conv(64, 256, 3, 14, 14)
    print("lớp 2 trước và sau khi lớp 1 bỏ nửa kênh:", truoc, sau)
    assert (p1, mac1, p1 // 4) == (73728, 57802752, 18432) and (truoc, sau) == (57802752, 28901376)
    print("OK")
'''),
    ex("van_dung", "code",
       "Cắt tỉa theo độ lớn trên mạng phân loại chữ số: huấn luyện mạng gốc, rồi với các tỉ lệ 50%, 80%, 90%, 95%, đặt về 0 những trọng số nhỏ nhất tính trên toàn mạng. Đo độ chính xác ngay sau khi cắt và sau khi tinh chỉnh thêm vài epoch với mặt nạ giữ nguyên. In bảng và chỉ ra tỉ lệ cắt lớn nhất mà độ chính xác sau tinh chỉnh giảm không quá 1 điểm phần trăm.",
       "Mặt nạ: |w| > ngưỡng, ngưỡng là phân vị của mọi trọng số. Sau mỗi bước cập nhật nhân lại với mặt nạ.",
       "Bước 1: huấn luyện mạng gốc. Bước 2: tính ngưỡng toàn cục, tạo mặt nạ cho ma trận trọng số (không cắt bias). Bước 3: đo ngay. Bước 4: tinh chỉnh, áp mặt nạ sau mỗi bước. Bước 5: lập bảng. Cắt mạnh làm độ chính xác rơi hẳn, tinh chỉnh lấy lại phần lớn.",
       "Mặt nạ giữ đúng sau tinh chỉnh (4 điểm). Bảng trước và sau tinh chỉnh (3 điểm). Chọn tỉ lệ theo ngưỡng nêu trước (3 điểm).",
       r'''
import copy
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X / 16, y, test_size=0.3, random_state=0, stratify=y)
Xtr, Xte = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xte))
ytr, yte = torch.tensor(ytr), torch.tensor(yte)


def huan_luyen(mang, epoch, lr, mat_na=None):
    opt = torch.optim.Adam(mang.parameters(), lr=lr)
    for _ in range(epoch):
        for i in torch.randperm(len(Xtr)).split(32):
            opt.zero_grad()
            torch.nn.functional.cross_entropy(mang(Xtr[i]), ytr[i]).backward()
            opt.step()
            if mat_na:
                ap(mang, mat_na)


@torch.no_grad()
def ap(mang, mat_na):
    for ten, p in mang.named_parameters():
        if ten in mat_na:
            p.mul_(mat_na[ten])


@torch.no_grad()
def do(mang):
    return (mang(Xte).argmax(1) == yte).float().mean().item()


def tao_mat_na(mang, ti_le):
    trong_so = {t: p for t, p in mang.named_parameters() if p.dim() == 2}
    nguong = torch.quantile(torch.cat([p.detach().abs().flatten() for p in trong_so.values()]), ti_le)
    return {t: (p.detach().abs() > nguong).float() for t, p in trong_so.items()}


if __name__ == "__main__":
    torch.manual_seed(0)
    goc = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 64), torch.nn.ReLU(), torch.nn.Linear(64, 10))
    huan_luyen(goc, 25, 0.002)
    a0 = do(goc)
    print(f"mạng gốc: {a0:.3f}\n| cắt | ngay sau cắt | sau tinh chỉnh | trọng số khác 0 |\n|---|---|---|---|")
    kq = {}
    for ti_le in (0.5, 0.8, 0.9, 0.95):
        mang = copy.deepcopy(goc); mat_na = tao_mat_na(mang, ti_le)
        ap(mang, mat_na); ngay = do(mang)
        huan_luyen(mang, 10, 0.001, mat_na)
        khac0 = sum(int((p != 0).sum()) for t, p in mang.named_parameters() if t in mat_na)
        kq[ti_le] = (ngay, do(mang))
        print(f"| {ti_le:.0%} | {ngay:.3f} | {kq[ti_le][1]:.3f} | {khac0} |")
    dat = [t for t, (_, sau) in kq.items() if sau >= a0 - 0.01]
    print(f"cắt được tới {max(dat):.0%} mà giảm không quá 1 điểm phần trăm")
    assert max(dat) >= 0.8 and kq[0.95][1] > kq[0.95][0] + 0.05
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cắt theo cấu trúc: bỏ hẳn nơ-ron ít quan trọng ở lớp ẩn rồi dựng mạng nhỏ thật sự (ma trận nhỏ hơn, không phải ma trận có nhiều số 0). Giữ 25% nơ-ron có chuẩn trọng số ra lớn nhất, chép trọng số sang mạng mới, tinh chỉnh. So số tham số, MAC, độ chính xác, và thời gian suy luận với bản cắt rời rạc cùng tỉ lệ. Kết luận bản nào nhanh hơn thật và vì sao.",
       "Lớp 1 giữ các hàng được chọn, lớp 2 giữ các cột tương ứng.",
       "Bước 1: huấn luyện mạng 64-512-10. Bước 2: điểm của nơ-ron j là chuẩn hàng j của W1 nhân chuẩn cột j của W2. Bước 3: dựng mạng 64-128-10 từ các chỉ số giữ lại, tinh chỉnh. Bước 4: bản rời rạc chỉ nhân mặt nạ nên kích thước ma trận không đổi. Bước 5: đo thời gian bằng trung vị; bản cấu trúc có MAC bằng một phần tư nên nhanh hơn, bản rời rạc gần như không đổi. Bản rời rạc ở đây chưa tinh chỉnh nên chỉ dùng để so thời gian, không so độ chính xác. Số đo tuỳ máy nên phần kiểm tự động dựa trên kích thước và độ chính xác.",
       "Dựng mạng nhỏ đúng chỉ số (4 điểm). Bảng bốn số đo (4 điểm). Kết luận về thời gian có giải thích (2 điểm).",
       r'''
import copy
import statistics as st
import time
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(1)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X / 16, y, test_size=0.3, random_state=0, stratify=y)
Xtr, Xte = (torch.tensor(a, dtype=torch.float32) for a in (Xtr, Xte))
ytr, yte = torch.tensor(ytr), torch.tensor(yte)


def huan_luyen(mang, epoch, lr=0.002):
    opt = torch.optim.Adam(mang.parameters(), lr=lr)
    for _ in range(epoch):
        for i in torch.randperm(len(Xtr)).split(32):
            opt.zero_grad(); torch.nn.functional.cross_entropy(mang(Xtr[i]), ytr[i]).backward(); opt.step()


@torch.no_grad()
def do(mang):
    lo = Xte.repeat(8, 1)
    t = []
    for _ in range(60):
        t0 = time.perf_counter(); mang(lo); t.append((time.perf_counter() - t0) * 1000)
    mac = sum(l.weight.numel() for l in mang if hasattr(l, "weight"))
    return (mang(Xte).argmax(1) == yte).float().mean().item(), mac, st.median(t[10:])


if __name__ == "__main__":
    torch.manual_seed(0)
    goc = torch.nn.Sequential(torch.nn.Linear(64, 512), torch.nn.ReLU(), torch.nn.Linear(512, 10))
    huan_luyen(goc, 15)
    W1, W2 = goc[0].weight.data, goc[2].weight.data

    diem = W1.norm(dim=1) * W2.norm(dim=0)
    giu = diem.topk(128).indices
    nho = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 10))
    nho[0].weight.data, nho[0].bias.data = W1[giu].clone(), goc[0].bias.data[giu].clone()
    nho[2].weight.data, nho[2].bias.data = W2[:, giu].clone(), goc[2].bias.data.clone()
    truoc_tinh_chinh = do(nho)[0]
    huan_luyen(nho, 8, 0.001)

    roi_rac = copy.deepcopy(goc)
    for lop in (roi_rac[0], roi_rac[2]):
        w = lop.weight.data
        w[w.abs() < torch.quantile(w.abs().flatten(), 0.75)] = 0

    print("| bản | độ chính xác | MAC mỗi mẫu | ms mỗi lô |\n|---|---|---|---|")
    kq = {}
    for ten, m in (("gốc", goc), ("cắt rời rạc 75%", roi_rac), ("cắt cấu trúc 75%", nho)):
        kq[ten] = do(m); print(f"| {ten} | {kq[ten][0]:.3f} | {kq[ten][1]} | {kq[ten][2]:.2f} |")
    print(f"bản cấu trúc trước tinh chỉnh: {truoc_tinh_chinh:.3f}")
    assert kq["cắt cấu trúc 75%"][1] * 4 == kq["gốc"][1] == kq["cắt rời rạc 75%"][1]
    assert kq["cắt cấu trúc 75%"][0] > kq["gốc"][0] - 0.02
    print("OK")
'''),
    ],
    ["Vì sao ma trận 75% số 0 chưa chắc chạy nhanh hơn?",
     "Cắt theo cấu trúc lợi thêm ở lớp nào?",
     "Sau khi cắt cần làm gì để lấy lại độ chính xác?"]),

lesson("R7", 5, "MIT 6.5940 Lecture 5: Quantization, lượng tử hoá", 3,
    "Đổi trọng số từ số thực 32 bit sang số nguyên 8 bit: tính được scale và zero-point, biết khi nào lượng tử theo kênh cần thiết, và lượng tử hoá một mô hình thật bằng ONNX Runtime rồi đo lại kích thước, độ chính xác, độ trễ.",
    ["Lượng tử tuyến tính: r ≈ S × (q − Z)",
     "int8 giảm bốn lần kích thước so với float32",
     "Per-channel giữ chính xác khi các kênh lệch nhau nhiều",
     "Dynamic hợp transformer và RNN, static hợp CNN",
     "Luôn đo lại độ chính xác sau khi lượng tử hoá"],
    src("6.5940 Lecture 5: Quantization (Part I)", PHAN, HAN,
        "Video và slide Lecture 5, phần K-means-based quantization xem lướt, phần Linear quantization học kỹ; xem thêm Lecture 6 (Part II) phần per-channel và post-training quantization. Lab 2 là bài thực hành.",
        HAN_NOTE + " Tên video kiểm bằng YouTube oEmbed.", youtube_id="ymAzUz3qlIA"),
    [fr("ONNX Runtime: Quantize ONNX models", ORT, "Phần dynamic và static quantization, khuyến nghị chọn phương pháp",
        "Công cụ dùng ở bài tập 3 và cho sản phẩm."),
     fr("6.5940 Lecture 6: Quantization (Part II)", "https://youtu.be/wrcgWm_nUeE", "Phần quantization granularity và post-training quantization",
        "Giải thích per-channel, đúng hiện tượng bạn tái hiện ở bài tập 2.")],
    [("6.5940 Lab 2: Quantization", HAN, "Link Colab ở cột Logistics, hàng Lecture 7 (cần tài khoản Google để chạy)")],
    [
    ex("nhan_biet", "tinh_toan",
       "Trọng số nằm trong khoảng [−1,0; 3,0]. Lượng tử tuyến tính không đối xứng sang int8, q từ −128 đến 127. (a) Tính scale S và zero-point Z (làm tròn). (b) Lượng tử hoá r = 0; 1,0; 2,5 rồi giải lượng tử, tính sai số. (c) r = 3,4 thì sao? (d) Mô hình 7 tỉ tham số chiếm bao nhiêu GB ở float16, int8, int4? Bản nào vừa RTX 5070 12 GB khi cần chừa khoảng 2 GB cho KV cache và phần khác?",
       "S = (r_max − r_min)/(q_max − q_min); Z = round(q_min − r_min/S).",
       "(a) S = 4/255 = 0,015686; Z = round(−128 + 63,75) = −64. (b) r = 0: q = −64, giải ra 0, sai số 0. r = 1,0: q = round(63,75) − 64 = 0, giải ra 1,00392, sai số 0,0039. r = 2,5: 2,5/S = 159,375, q = 159 − 64 = 95, giải ra 2,49412, sai số −0,0059. Mọi sai số không quá S/2 = 0,0078. (c) Ngoài khoảng nên bị cắt ở 127, giải ra (127 + 64)·S = 2,996: sai số lớn 0,404. (d) 14 GB, 7 GB, 3,5 GB (tính 1 GB = 10⁹ byte, chỉ trọng số). int8 và int4 vừa; float16 không vừa.",
       "(a) 3 điểm. (b) 3 điểm. (c) 1 điểm. (d) 3 điểm.",
       r'''
def tham_so(r_min, r_max, q_min=-128, q_max=127):
    S = (r_max - r_min) / (q_max - q_min)
    return S, round(q_min - r_min / S)


def luong_tu(r, S, Z):
    return max(-128, min(127, round(r / S) + Z))


if __name__ == "__main__":
    S, Z = tham_so(-1.0, 3.0)
    print(f"S = {S:.6f}, Z = {Z}")
    for r in (0.0, 1.0, 2.5, 3.4):
        q = luong_tu(r, S, Z); r2 = S * (q - Z)
        print(f"r = {r}: q = {q}, giải ra {r2:.5f}, sai số {r2 - r:+.4f}")
        assert r > 3 or abs(r2 - r) <= S / 2 + 1e-9
    assert Z == -64 and [luong_tu(r, S, Z) for r in (0, 1.0, 2.5, 3.4)] == [-64, 0, 95, 127]
    gb = {b: 7e9 * b / 8 / 1e9 for b in (16, 8, 4)}
    print("7 tỉ tham số, GB theo số bit:", gb)
    assert gb == {16: 14.0, 8: 7.0, 4: 3.5}
    print("OK")
'''),
    ex("van_dung", "code",
       "Cài lượng tử hoá int8 đối xứng cho trọng số của một mạng nhỏ bằng NumPy, hai kiểu: một scale cho cả ma trận (per-tensor) và một scale cho từng hàng (per-channel). Để thấy khác biệt, nhân 50 lần trọng số vào của vài nơ-ron ẩn và chia 50 ở trọng số ra tương ứng: mạng vẫn cho cùng kết quả nhưng các hàng lệch tỉ lệ. So độ chính xác của float32, per-tensor và per-channel ở 8 bit và 4 bit.",
       "ReLU(c·x) = c·ReLU(x) với c > 0 nên phép nhân và chia bù nhau.",
       "Bước 1: huấn luyện mạng bằng MLPClassifier, lấy trọng số. Bước 2: đổi tỉ lệ vài nơ-ron, kiểm kết quả không đổi. Bước 3: hàm lượng tử rồi giải lượng tử với scale = max|w|/(2^(b−1) − 1). Bước 4: lập bảng. Với per-tensor, các hàng bị nhân 50 quyết định scale nên hàng nhỏ bị làm tròn thô. Ở 8 bit mức giảm còn nhỏ (khoảng 1 điểm phần trăm), ở 4 bit bản per-tensor rơi về mức đoán bừa trong khi per-channel vẫn dùng được.",
       "Phép đổi tỉ lệ giữ nguyên kết quả (3 điểm). Hai kiểu lượng tử đúng công thức (4 điểm). Bảng và giải thích (3 điểm).",
       r'''
import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore")


def luong_tu(W, bit, theo_hang):
    """Lượng tử đối xứng rồi giải lượng tử; mỗi hàng của W là trọng số vào của một nơ-ron."""
    dinh = np.abs(W).max(axis=1, keepdims=True) if theo_hang else np.abs(W).max()
    S = dinh / (2 ** (bit - 1) - 1)
    return np.round(W / S) * S


def suy_luan(X, W1, b1, W2, b2):
    return np.maximum(X @ W1.T + b1, 0) @ W2.T + b2


if __name__ == "__main__":
    X, y = load_digits(return_X_y=True)
    Xtr, Xte, ytr, yte = train_test_split(X / 16, y, test_size=0.4, random_state=0, stratify=y)
    m = MLPClassifier((64,), max_iter=80, random_state=0).fit(Xtr, ytr)
    W1, W2, (b1, b2) = m.coefs_[0].T.copy(), m.coefs_[1].T.copy(), [b.copy() for b in m.intercepts_]
    goc = suy_luan(Xte, W1, b1, W2, b2)

    W1[:4] *= 50; b1[:4] *= 50; W2[:, :4] /= 50          # cùng hàm số, hàng lệch tỉ lệ
    assert np.allclose(goc, suy_luan(Xte, W1, b1, W2, b2))

    acc = lambda z: (z.argmax(1) == yte).mean()
    print(f"float32: {acc(goc):.3f}")
    kq = {}
    for bit in (8, 4):
        for ten, theo_hang in (("per-tensor", False), ("per-channel", True)):
            z = suy_luan(Xte, luong_tu(W1, bit, theo_hang), b1, luong_tu(W2, bit, theo_hang), b2)
            kq[bit, ten] = acc(z); print(f"{bit} bit, {ten}: {kq[bit, ten]:.3f}")
    assert kq[8, "per-channel"] > acc(goc) - 0.01 and kq[8, "per-channel"] >= kq[8, "per-tensor"]
    assert kq[4, "per-channel"] > kq[4, "per-tensor"] + 0.3
    print("OK")
'''),
    ex("mo_rong", "code",
       "Lượng tử hoá một mô hình PyTorch thật: huấn luyện, xuất ra ONNX, chạy quantize_dynamic của ONNX Runtime, rồi so ba thứ giữa bản float32 và int8: kích thước tệp, độ chính xác, độ trễ p50 và p95 với lô một mẫu. Kiểm trước rằng bản ONNX float32 cho cùng kết quả với PyTorch. Viết một câu kết luận có nên dùng bản int8 cho bài này không.",
       "pip install onnx onnxruntime onnxscript. Khi xuất, khai báo chiều lô là động.",
       "Bước 1: huấn luyện mạng rộng để thấy khác biệt kích thước. Bước 2: torch.onnx.export và so đầu ra với PyTorch. Bước 3: quantize_dynamic. Bước 4: đo độ trễ từng mẫu, bỏ phần làm nóng. Bước 5: kết luận theo số đo trên máy của bạn: tệp nhỏ đi gần bốn lần; tốc độ có thể tăng hoặc giảm tuỳ CPU và kích thước ma trận, nên phải đo chứ không đoán.",
       "Kiểm tương đương trước khi lượng tử (3 điểm). Ba số đo đúng cách (4 điểm). Kết luận dựa trên số đo (3 điểm).",
       r'''
import logging
import os
import time
import warnings
import numpy as np
import onnxruntime as ort
import torch
from onnxruntime.quantization import QuantType, quantize_dynamic
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

warnings.filterwarnings("ignore"); logging.disable(logging.WARNING)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split((X / 16).astype("float32"), y, test_size=0.3, random_state=0, stratify=y)


def do(tep):
    opt = ort.SessionOptions(); opt.intra_op_num_threads = 1
    phien = ort.InferenceSession(tep, opt, providers=["CPUExecutionProvider"])
    ten = phien.get_inputs()[0].name
    acc = (phien.run(None, {ten: Xte})[0].argmax(1) == yte).mean()
    t = []
    for i in range(600):
        x = Xte[i % len(Xte)][None]
        t0 = time.perf_counter(); phien.run(None, {ten: x}); t.append((time.perf_counter() - t0) * 1e6)
    return phien.run(None, {ten: Xte})[0], acc, os.path.getsize(tep) / 1024, *np.percentile(t[100:], [50, 95])


if __name__ == "__main__":
    torch.manual_seed(0)
    mang = torch.nn.Sequential(torch.nn.Linear(64, 1024), torch.nn.ReLU(), torch.nn.Linear(1024, 1024), torch.nn.ReLU(), torch.nn.Linear(1024, 10))
    opt = torch.optim.Adam(mang.parameters(), 1e-3)
    for _ in range(8):
        for i in torch.randperm(len(Xtr)).split(64):
            opt.zero_grad(); torch.nn.functional.cross_entropy(mang(torch.tensor(Xtr[i])), torch.tensor(ytr[i])).backward(); opt.step()
    mang.eval()
    torch.onnx.export(mang, (torch.tensor(Xte[:2]),), "f32.onnx", input_names=["x"], output_names=["y"],
                      dynamic_axes={"x": {0: "n"}, "y": {0: "n"}}, dynamo=False)
    quantize_dynamic("f32.onnx", "int8.onnx", weight_type=QuantType.QInt8)

    f, q = do("f32.onnx"), do("int8.onnx")
    with torch.no_grad():
        assert np.allclose(f[0], mang(torch.tensor(Xte)).numpy(), atol=1e-4)
    print("bản ONNX float32 khớp PyTorch")
    print("| bản | độ chính xác | KB | p50 µs | p95 µs |\n|---|---|---|---|---|")
    for ten, k in (("float32", f), ("int8", q)):
        print(f"| {ten} | {k[1]:.3f} | {k[2]:.0f} | {k[3]:.0f} | {k[4]:.0f} |")
    assert q[2] < f[2] / 3.5 and q[1] > f[1] - 0.02
    print("OK")
'''),
    ],
    ["Scale và zero-point được tính từ đâu?",
     "Khi nào per-tensor làm hỏng độ chính xác?",
     "Vì sao phải đo độ trễ thay vì tin rằng int8 luôn nhanh hơn?"]),

lesson("R7", 6, "MIT 6.5940 Lecture 9 và 13: Knowledge Distillation, triển khai LLM", 3,
    "Dạy mô hình nhỏ bằng mô hình lớn, và hiểu ba yếu tố quyết định tốc độ của LLM khi phục vụ: KV cache, gộp lô và bộ nhớ; tính được bộ nhớ cache cho cấu hình của mình trước khi thuê hoặc mượn máy.",
    ["Nhãn mềm của thầy chứa quan hệ giữa các lớp",
     "Nhiệt độ T cao làm phân phối mềm hơn",
     "KV cache tránh tính lại key và value của token cũ",
     "Bộ nhớ cache tăng tuyến tính theo độ dài ngữ cảnh",
     "Gộp lô tăng thông lượng nhưng có thể tăng độ trễ"],
    src("6.5940 Lecture 9: Knowledge Distillation", PHAN, HAN,
        "Video và slide Lecture 9; rồi Lecture 13 (LLM Deployment Techniques), video và slide ở cùng trang, chú ý phần lượng tử hoá và phục vụ LLM.",
        HAN_NOTE + " Tên hai video kiểm bằng YouTube oEmbed.", youtube_id="Ubj3QXv4rjw"),
    [fr("PyTorch: Knowledge Distillation Tutorial", "https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html", "Phần dùng nhãn mềm với nhiệt độ",
        "Mã mẫu chính thức để đối chiếu với bài tập 2."),
     fr("Hugging Face Transformers: How caching works", "https://huggingface.co/docs/transformers/en/cache_explanation", "Toàn bộ trang",
        "Cách KV cache được cài trong thư viện bạn dùng ở K7.")],
    [("6.5940 Lab 4: LLM compression", HAN, "Link Colab ở cột Logistics, hàng Lecture 13 (cần tài khoản Google và GPU)")],
    [
    ex("nhan_biet", "tinh_toan",
       "(a) Thầy cho logit [4, 2, 0] cho ba lớp mèo, chó, xe. Tính softmax với T = 1 và T = 4. Con số nào cho trò biết 'chó giống mèo hơn xe'? (b) Mô hình 32 lớp, mỗi lớp 32 đầu attention, mỗi đầu 128 chiều, float16. Tính bộ nhớ KV cache cho một chuỗi 4096 token. (c) Phục vụ 8 người cùng lúc với cấu hình đó cần bao nhiêu? (d) Nêu một cách giảm.",
       "KV cache = 2 × số lớp × số đầu × chiều mỗi đầu × số token × số byte.",
       "(a) T = 1: [0,867; 0,117; 0,016]. T = 4: [0,506; 0,307; 0,186]. Tỉ lệ chó so với xe cho biết quan hệ giữa các lớp; T cao làm phần nhỏ đủ lớn để trò học. (b) 2 · 32 · 32 · 128 · 4096 · 2 byte = 2.147.483.648 byte = 2 GiB. (c) 16 GiB, chưa kể trọng số. (d) Dùng ít đầu key-value hơn (grouped-query attention), rút ngắn ngữ cảnh, lượng tử hoá cache.",
       "(a) hai phân phối và ý nghĩa (4 điểm). (b) 3 điểm. (c) 1 điểm. (d) 2 điểm.",
       r'''
import numpy as np


def softmax(z, T=1.0):
    e = np.exp(np.array(z) / T - max(z) / T)
    return e / e.sum()


def kv_cache(lop, dau, chieu, token, byte=2, lo=1):
    return 2 * lop * dau * chieu * token * byte * lo


if __name__ == "__main__":
    p1, p4 = softmax([4, 2, 0]), softmax([4, 2, 0], 4)
    print("T = 1:", p1.round(3), " T = 4:", p4.round(3))
    assert p1.round(3).tolist() == [0.867, 0.117, 0.016] and p4.round(3).tolist() == [0.506, 0.307, 0.186]
    mot = kv_cache(32, 32, 128, 4096)
    print("KV cache một chuỗi:", mot / 2**30, "GiB; tám chuỗi:", kv_cache(32, 32, 128, 4096, lo=8) / 2**30, "GiB")
    assert mot == 2147483648
    print("OK")
'''),
    ex("van_dung", "code",
       "Chưng cất kiến thức khi nhãn khan hiếm: chỉ 80 ảnh chữ số có nhãn, còn khoảng 1300 ảnh không nhãn. Thầy là mô hình đã học trên nhiều dữ liệu có nhãn (đóng vai mô hình lớn có sẵn). Trò là mạng rất nhỏ. So trò học từ 80 nhãn thật với trò học từ nhãn mềm của thầy trên ảnh không nhãn, 5 hạt giống. Báo cáo số tham số của thầy và trò.",
       "Mất mát chưng cất: KL giữa softmax(logit trò/T) và softmax(logit thầy/T), nhân T².",
       "Bước 1: chia dữ liệu: phần cho thầy, 80 mẫu có nhãn cho trò, phần không nhãn, phần test. Bước 2: huấn luyện thầy. Bước 3: trò A học cross-entropy trên 80 mẫu. Bước 4: trò B học KL với T = 3 trên ảnh không nhãn. Bước 5: so trung bình. Trò B tốt hơn vì thầy gán nhãn cho nhiều dữ liệu hơn; hãy kiểm điều khoản của mô hình thầy khi thầy là API thương mại.",
       "Chia dữ liệu không rò rỉ sang test (3 điểm). Mất mát đúng công thức (4 điểm). Nhiều hạt giống và kết luận (3 điểm).",
       r'''
import statistics as st
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits

torch.set_num_threads(2)
torch.manual_seed(0)
X, y = load_digits(return_X_y=True)
X, y = torch.tensor(X / 16, dtype=torch.float32), torch.tensor(y)
tron = torch.randperm(len(X))
test, thay_hoc, it_nhan, khong_nhan = tron[:400], tron[400:1100], tron[1100:1180], tron[1180:]
khong_nhan = torch.cat([thay_hoc, khong_nhan])       # trò chỉ dùng ảnh ở đây, không dùng nhãn


def mang(an):
    return torch.nn.Sequential(torch.nn.Linear(64, an), torch.nn.ReLU(), torch.nn.Linear(an, 10))


def hoc(m, chi_so, mat_mat, buoc=1200, lr=0.005):
    opt = torch.optim.Adam(m.parameters(), lr)
    for _ in range(buoc):
        i = chi_so[torch.randint(0, len(chi_so), (32,))]
        opt.zero_grad(); mat_mat(m(X[i]), i).backward(); opt.step()
    return m


@torch.no_grad()
def acc(m):
    return (m(X[test]).argmax(1) == y[test]).float().mean().item()


if __name__ == "__main__":
    nhan_that = lambda z, i: F.cross_entropy(z, y[i])
    thay = hoc(mang(256), thay_hoc, nhan_that)
    with torch.no_grad():
        logit_thay = thay(X)
    T = 3.0
    chung_cat = lambda z, i: F.kl_div(F.log_softmax(z / T, 1), F.softmax(logit_thay[i] / T, 1), reduction="batchmean") * T * T

    a, b = [], []
    for s in range(5):
        torch.manual_seed(s); a.append(acc(hoc(mang(16), it_nhan, nhan_that)))
        torch.manual_seed(s); b.append(acc(hoc(mang(16), khong_nhan, chung_cat)))
    dem = lambda m: sum(p.numel() for p in m.parameters())
    print(f"thầy: {dem(thay)} tham số, {acc(thay):.3f}")
    print(f"trò học 80 nhãn thật:   {dem(mang(16))} tham số, {st.mean(a):.3f} ± {st.stdev(a):.3f}")
    print(f"trò học nhãn mềm của thầy: {dem(mang(16))} tham số, {st.mean(b):.3f} ± {st.stdev(b):.3f}")
    assert st.mean(b) > st.mean(a) + 0.03 and dem(thay) > 10 * dem(mang(16))
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài attention một đầu có mặt nạ nhân quả bằng NumPy và sinh 64 token theo hai cách: tính lại toàn bộ chuỗi ở mỗi bước, và dùng KV cache chỉ tính token mới. Kiểm hai cách cho kết quả giống nhau từng số. Đếm số lần nhân ma trận chiếu cho token và số cặp query-key được tính ở mỗi cách, đối chiếu với công thức. Giải thích vì sao vẫn chậm dần khi ngữ cảnh dài dù có cache.",
       "Không cache: bước t chiếu t token và tính t² cặp. Có cache: chiếu 1 token và tính t cặp.",
       "Bước 1: ma trận Wq, Wk, Wv, Wo ngẫu nhiên; token kế tiếp là hàm xác định của đầu ra cuối. Bước 2: bản không cache. Bước 3: bản có cache, nối thêm k và v. Bước 4: so kết quả. Bước 5: đếm. Tổng số token phải chiếu: n(n+1)/2 so với n; tổng số cặp: n(n+1)(2n+1)/6 so với n(n+1)/2. Có cache thì mỗi bước vẫn nhìn lại t token cũ nên chi phí mỗi bước tăng tuyến tính.",
       "Hai cách cho kết quả trùng khớp (4 điểm). Đếm khớp công thức (4 điểm). Giải thích (2 điểm).",
       r'''
import numpy as np

D = 32
rng = np.random.default_rng(0)
Wq, Wk, Wv, Wo = (rng.normal(0, 1 / np.sqrt(D), (D, D)) for _ in range(4))


def softmax(a):
    e = np.exp(a - a.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def khong_cache(x0, n):
    day, dem = [x0], {"token chiếu": 0, "cặp query-key": 0}
    for _ in range(n):
        X = np.stack(day); t = len(X)
        Q, K, V = X @ Wq, X @ Wk, X @ Wv
        diem = Q @ K.T / np.sqrt(D) + np.triu(np.full((t, t), -np.inf), 1)   # mặt nạ nhân quả
        day.append(np.tanh((softmax(diem) @ V)[-1] @ Wo))
        dem["token chiếu"] += t; dem["cặp query-key"] += t * t
    return np.stack(day), dem


def co_cache(x0, n):
    day, K, V = [x0], np.empty((0, D)), np.empty((0, D))
    dem = {"token chiếu": 0, "cặp query-key": 0}
    for _ in range(n):
        x = day[-1]
        K, V = np.vstack([K, x @ Wk]), np.vstack([V, x @ Wv])
        a = softmax((x @ Wq) @ K.T / np.sqrt(D))
        day.append(np.tanh(a @ V @ Wo))
        dem["token chiếu"] += 1; dem["cặp query-key"] += len(K)
    return np.stack(day), dem


if __name__ == "__main__":
    n, x0 = 64, rng.normal(size=D)
    (a, da), (b, db) = khong_cache(x0, n), co_cache(x0, n)
    print("không cache:", da); print("có cache:   ", db)
    assert np.allclose(a, b)
    assert da == {"token chiếu": n * (n + 1) // 2, "cặp query-key": n * (n + 1) * (2 * n + 1) // 6}
    assert db == {"token chiếu": n, "cặp query-key": n * (n + 1) // 2}
    print("hai cách cho cùng kết quả; số đếm khớp công thức")
    print("OK")
'''),
    ],
    ["Nhãn mềm cho trò biết thêm điều gì so với nhãn cứng?",
     "KV cache tiết kiệm phép tính nào và tốn gì?",
     "Tính bộ nhớ cache cho mô hình bạn định dùng?"]),

lesson("R7", 7, "Sản phẩm R7: báo cáo đo độ chính xác và tốc độ suy luận", 4,
    "Lập báo cáo trước và sau tối ưu cho một mô hình của bạn (từ K5 hoặc K6): cách đo lặp lại được, ít nhất hai kỹ thuật tối ưu, bảng đánh đổi và một quyết định có căn cứ theo cách chấm của cuộc thi.",
    ["Cố định máy, dữ liệu, kích thước lô trước khi đo",
     "Bỏ phần làm nóng, báo cáo p50 và p95",
     "Đổi một yếu tố mỗi lần, giữ mốc so sánh",
     "Kiểm chênh lệch độ chính xác bằng bootstrap ghép cặp",
     "Chọn theo ràng buộc đề ra trước khi xem kết quả"],
    src("6.5940 Lecture 1 đến 13: chọn kỹ thuật cho báo cáo", PHAN, HAN,
        "Dùng lịch học làm danh sách kỹ thuật: pruning (Lecture 3, 4), quantization (Lecture 5, 6), distillation (Lecture 9), LLM deployment (Lecture 13). Xem lại slide của hai kỹ thuật bạn chọn.",
        HAN_NOTE),
    [fr("ONNX Runtime: Quantize ONNX models", ORT, "Phần chọn dynamic hay static và phần gỡ lỗi độ chính xác",
        "Cách nhanh nhất để có bản tối ưu thứ nhất trên CPU."),
     fr("MIT Missing Semester: Debugging and Profiling", "https://missing.csail.mit.edu/2026/debugging-profiling/", "Phần Profiling",
        "Đo đúng chỗ chậm trước khi tối ưu (đã học ở K2-B04).")],
    [("6.5940 Lab 2: Quantization", HAN, "Dùng lab làm khung cho phần lượng tử hoá của báo cáo")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết đề cương báo cáo một trang: (1) mô hình, dữ liệu test và số đo chính; (2) máy đo: CPU, GPU, RAM, phiên bản thư viện, số luồng; (3) ràng buộc định trước, ví dụ p95 dưới 50 ms và độ chính xác giảm không quá 1 điểm phần trăm; (4) hai kỹ thuật sẽ thử và vì sao hợp với mô hình này; (5) điều gì sẽ khiến bạn kết luận là không nên tối ưu.",
       "Ràng buộc phải viết trước khi đo, nếu không bạn sẽ chọn ngưỡng cho vừa kết quả.",
       "Mẫu: phân loại ảnh rác, độ chính xác macro trên 600 ảnh test tách theo địa điểm chụp; RTX 5070, PyTorch ghi rõ phiên bản, 1 luồng CPU khi đo CPU; p95 dưới 50 ms ở lô 1; thử float16 và chưng cất sang mạng nhỏ hơn; không tối ưu nếu suy luận chỉ chiếm 5% thời gian phản hồi của app.",
       "Đủ năm mục (5 điểm). Ràng buộc có số (3 điểm). Điều kiện dừng hợp lý (2 điểm)."),
    ex("van_dung", "code",
       "Viết bộ đo dùng lại được: hàm do(du_doan, X, y, lo) trả về độ chính xác, p50, p95 mỗi lô, thông lượng; hàm bang() in Markdown. Áp cho một mạng gốc và bản lượng tử int8 của trọng số, ở lô 1 và lô 64. Thêm kiểm định bootstrap ghép cặp cho chênh lệch độ chính xác: khoảng tin cậy 95% chứa 0 thì ghi 'chưa thấy khác biệt'.",
       "Ghép cặp: lấy mẫu lại chỉ số mẫu test, tính hiệu đúng/sai của hai bản trên cùng chỉ số.",
       "Bước 1: hàm đo bỏ các lần làm nóng. Bước 2: hai bản mô hình có cùng giao diện du_doan(X). Bước 3: đo bốn tổ hợp. Bước 4: bootstrap 2000 lần. Bước 5: in bảng và kết luận. Bản int8 ở đây chỉ mô phỏng sai số làm tròn nên không nhanh hơn; muốn đo tốc độ int8 thật thì dùng bản ONNX Runtime ở bài 5.",
       "Bộ đo tách khỏi mô hình (3 điểm). p50, p95, thông lượng đúng (3 điểm). Bootstrap ghép cặp và kết luận (4 điểm).",
       r'''
import time
import warnings
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore")


def do(du_doan, X, y, lo, vong=3, lam_nong=5):
    cac_lo = [X[i:i + lo] for i in range(0, len(X) - lo + 1, lo)]
    for x in cac_lo[:lam_nong]:
        du_doan(x)
    t = []
    for x in cac_lo * vong:
        t0 = time.perf_counter(); du_doan(x); t.append(time.perf_counter() - t0)
    p50, p95 = np.percentile(t, [50, 95]) * 1e6
    return {"lô": lo, "độ chính xác": (du_doan(X) == y).mean(), "p50 µs": p50, "p95 µs": p95, "mẫu/giây": lo * len(t) / sum(t)}


def bang(hang):
    cot = list(hang[0])
    dong = ["| " + " | ".join(cot) + " |", "|" + "---|" * len(cot)]
    for h in hang:
        dong.append("| " + " | ".join(f"{v:.3f}" if c == "độ chính xác" else (f"{v:.0f}" if isinstance(v, float) else str(v)) for c, v in h.items()) + " |")
    return "\n".join(dong)


def bootstrap(dung_a, dung_b, lan=2000, seed=0):
    rng = np.random.default_rng(seed)
    hieu = dung_b.astype(float) - dung_a.astype(float)
    mau = hieu[rng.integers(0, len(hieu), (lan, len(hieu)))].mean(1)
    return np.percentile(mau, [2.5, 97.5])


def tao_du_doan(W1, b1, W2, b2):
    return lambda X: (np.maximum(X @ W1 + b1, 0) @ W2 + b2).argmax(1)


if __name__ == "__main__":
    X, y = load_digits(return_X_y=True)
    Xtr, Xte, ytr, yte = train_test_split((X / 16).astype("float32"), y, test_size=0.4, random_state=0, stratify=y)
    m = MLPClassifier((128,), max_iter=60, random_state=0).fit(Xtr, ytr)
    (W1, W2), (b1, b2) = m.coefs_, m.intercepts_
    int8 = lambda W: np.round(W / (np.abs(W).max(0) / 127)) * (np.abs(W).max(0) / 127)
    ban = {"gốc": tao_du_doan(W1, b1, W2, b2), "int8 mô phỏng": tao_du_doan(int8(W1), b1, int8(W2), b2)}

    hang = [{"bản": ten, **do(f, Xte, yte, lo)} for ten, f in ban.items() for lo in (1, 64)]
    print(bang(hang))
    thap, cao = bootstrap(ban["gốc"](Xte) == yte, ban["int8 mô phỏng"](Xte) == yte)
    print(f"chênh lệch độ chính xác, khoảng tin cậy 95%: [{thap:+.4f}, {cao:+.4f}]:", "chưa thấy khác biệt" if thap <= 0 <= cao else "có khác biệt")
    assert hang[1]["mẫu/giây"] > hang[0]["mẫu/giây"] and thap > -0.01 and all(h["p95 µs"] >= h["p50 µs"] for h in hang)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết bước ra quyết định: nhận danh sách phương án (tên, độ chính xác, p95, bộ nhớ) và ràng buộc; loại phương án vi phạm, tìm tập Pareto (không có phương án nào khác tốt hơn hoặc bằng ở mọi mặt và tốt hơn ở ít nhất một mặt), rồi xếp hạng theo công thức điểm của cuộc thi. Thử với hai công thức: chỉ tính độ chính xác; và độ chính xác trừ phạt theo thời gian. Chỉ ra quyết định đổi khi cách chấm đổi.",
       "Phương án bị trội không bao giờ là lựa chọn tốt nhất với công thức điểm đơn điệu.",
       "Bước 1: hàm troi(a, b). Bước 2: lọc ràng buộc rồi lọc Pareto. Bước 3: hai công thức điểm. Bước 4: in lựa chọn. Số liệu trong bài là ví dụ minh hoạ, thay bằng bảng đo của bạn. Đọc kỹ thể lệ để biết công thức chấm trước khi chọn kỹ thuật.",
       "Pareto đúng, có ca bị trội (4 điểm). Ràng buộc áp trước (3 điểm). Hai công thức cho hai quyết định và giải thích (3 điểm).",
       r'''
from typing import NamedTuple


class PhuongAn(NamedTuple):
    ten: str
    acc: float      # độ chính xác, càng cao càng tốt
    p95: float      # ms, càng thấp càng tốt
    mb: float       # bộ nhớ, càng thấp càng tốt


def troi(a, b):
    """a trội b: không kém ở mặt nào và hơn ở ít nhất một mặt."""
    va, vb = (a.acc, -a.p95, -a.mb), (b.acc, -b.p95, -b.mb)
    return all(x >= y for x, y in zip(va, vb)) and va != vb


def pareto(ds):
    return [p for p in ds if not any(troi(q, p) for q in ds)]


def chon(ds, dat, diem):
    ung_vien = pareto([p for p in ds if dat(p)])
    return max(ung_vien, key=diem) if ung_vien else None


# Số liệu minh hoạ, không phải kết quả đo
DS = [PhuongAn("gốc float32", 0.920, 80, 400), PhuongAn("float16", 0.919, 45, 200),
      PhuongAn("int8", 0.912, 30, 100), PhuongAn("cắt tỉa hỏng", 0.880, 35, 150),
      PhuongAn("trò chưng cất", 0.900, 12, 40), PhuongAn("trò int8", 0.860, 7, 12)]

if __name__ == "__main__":
    dat = lambda p: p.p95 <= 50 and p.acc >= 0.89
    print("Pareto của mọi phương án:", [p.ten for p in pareto(DS)])
    print("qua ràng buộc p95 ≤ 50 ms, độ chính xác ≥ 0,89:", [p.ten for p in DS if dat(p)])
    a = chon(DS, dat, lambda p: p.acc)
    b = chon(DS, dat, lambda p: p.acc - 0.001 * p.p95)
    print("chỉ chấm độ chính xác:", a.ten); print("trừ 0,001 điểm mỗi ms:", b.ten)
    assert "cắt tỉa hỏng" not in [p.ten for p in pareto(DS)]
    assert (a.ten, b.ten) == ("float16", "trò chưng cất")
    assert chon(DS, lambda p: p.p95 < 1, lambda p: p.acc) is None
    print("OK")
'''),
    ],
    ["Bạn đã viết ràng buộc trước khi đo chưa?",
     "Chênh lệch độ chính xác có vượt khoảng tin cậy không?",
     "Nếu thể lệ đổi cách chấm, lựa chọn của bạn đổi thế nào?"]),
]
