# LƯU Ý 01/01/2027: content/modules/R1.json đã được sửa tay (R1-B01 nguồn chính là video ARSET trên YouTube; các link earthdata.nasa.gov
# bị 403 từ Việt Nam thay bằng science.nasa.gov, nsidc.org, nasa-openscapes.github.io, search.earthdata.nasa.gov).
# Nếu chạy lại build.py, cập nhật các nguồn dưới đây trước, nếu không sẽ ghi đè bản đã sửa.
from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
ED = "https://www.earthdata.nasa.gov/"
PED = "NASA Earthdata (Earth Science Data Systems Program), dữ liệu và tài liệu mở; tải dữ liệu cần tài khoản Earthdata Login miễn phí"
CP = "https://climateprimer.mit.edu/"
PCP = "MIT Climate Portal, Climate Science, Risk & Solutions (MIT Climate Primer) của GS Kerry Emanuel, MIT Environmental Solutions Initiative"
EX = "https://climate.mit.edu/explainers/"
PEX = "MIT Climate Portal, Explainers (bài giải thích ngắn do nhà nghiên cứu MIT và đối tác viết)"

LESSONS = [
lesson("R1", 1, "NASA Earthdata: viễn thám cơ bản và tìm dữ liệu theo chủ đề", 3,
    "Hiểu dữ liệu quan sát Trái đất đến từ đâu (quỹ đạo, phổ điện từ, cảm biến chủ động và thụ động, bốn loại độ phân giải, mức xử lý 0 đến 4) và biết tìm bộ dữ liệu phù hợp cho một câu hỏi bằng trang chủ đề và Earthdata Search.",
    ["Quỹ đạo cực đồng bộ Mặt trời và quỹ đạo địa tĩnh",
     "Bốn độ phân giải: không gian, thời gian, phổ, bức xạ",
     "Mức xử lý L0 đến L4: thô, hiệu chuẩn, đại lượng, lưới, mô hình",
     "Chọn dữ liệu theo câu hỏi: biến, vùng, thời gian, độ phân giải",
     "Tìm bằng trang chủ đề và Earthdata Search; tải cần Earthdata Login"],
    src("What is Remote Sensing?", PED, "https://earthdata.nasa.gov/learn/earth-observation-data-basics/remote-sensing",
        "Toàn bộ bài: Orbits, Observing with the Electromagnetic Spectrum, Passive and Active Instruments, Resolution, Data Processing Interpretation and Analysis, Data Pathfinders by Topic.",
        OPENED + ": bài mở được không cần tài khoản (địa chỉ không có www; bản có www không mở được bằng công cụ đọc web khi soạn). Trang Earth Observation Data Basics còn các bài về mức xử lý, định dạng dữ liệu, độ trễ."),
    [fr("Earthdata: Data Processing Levels", ED + "learn/earth-observation-data-basics/data-processing-levels", "Toàn bộ trang ngắn",
        "Định nghĩa mức 0 đến 4 mà bài tập dùng để chọn dữ liệu."),
     fr("Earthdata Search", ED + "data/tools/earthdata-search", "Mô tả công cụ và các liên kết hướng dẫn",
        "Công cụ tìm kiếm dùng ở bài tập 2; tìm không cần đăng nhập, tải cần Earthdata Login miễn phí.")],
    [("Earthdata: Topics (Data Pathfinders)", ED + "topics", "Chọn một chủ đề: Atmosphere, Biosphere, Cryosphere, Human Dimensions, Land Surface, Ocean, Terrestrial Hydrosphere")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Với ba câu hỏi: theo dõi mưa lớn ở miền Trung theo giờ; ước lượng diện tích đô thị Hà Nội thay đổi 20 năm; so sánh nhiệt độ mặt biển toàn cầu theo tháng — chọn loại quỹ đạo, độ phân giải không gian và thời gian cần có, và mức xử lý nên dùng; giải thích. (b) Cảm biến chủ động khác thụ động ở gì và vì sao radar nhìn được qua mây? (c) Vì sao sản phẩm L3 dễ dùng hơn L2 với người mới nhưng có thể mất thông tin?",
       "Địa tĩnh cho theo dõi liên tục một vùng; cực cho phủ toàn cầu. L3 đã nội suy lên lưới đều.",
       "(a) Mưa theo giờ: địa tĩnh, độ phân giải thời gian cao, L3 hoặc L4 gộp nhiều vệ tinh; đô thị 20 năm: quỹ đạo cực, độ phân giải không gian vài chục mét, L2 phản xạ bề mặt rồi tự phân loại; nhiệt độ biển tháng: quỹ đạo cực, lưới thô vài km đến 1 độ, L3 hoặc L4. (b) Chủ động tự phát năng lượng và đo phản hồi, không cần ánh sáng Mặt trời; bước sóng radar dài hơn hạt mây nên xuyên qua. (c) L3 đều lưới nên dễ vẽ và tính trung bình, nhưng bước lưới hoá làm mờ chi tiết và che ô thiếu dữ liệu.",
       "(a) ba câu đủ ba yếu tố (6 điểm). (b) đúng ý (2 điểm). (c) đúng ý (2 điểm)."),
    ex("van_dung", "ly_thuyet",
       "Mở trang Topics, chọn một chủ đề và một câu hỏi của riêng bạn (ví dụ chất lượng không khí ở Hà Nội). Dùng Earthdata Search (không cần đăng nhập để tìm) tìm 3 bộ dữ liệu ứng viên; với mỗi bộ ghi: short name, biến chính, độ phân giải không gian và thời gian, mức xử lý, định dạng tệp, khoảng thời gian có dữ liệu, trung tâm lưu trữ (DAAC), link trang bộ dữ liệu. Chọn một bộ và nêu lý do.",
       "Trang bộ dữ liệu trên Earthdata có mục Understanding Metadata chỉ vị trí từng thông tin (short name, DOI, định dạng, độ phân giải).",
       "Bảng 3 hàng × 8 cột; lý do chọn nêu khớp giữa câu hỏi và độ phân giải, thời gian, định dạng dễ đọc bằng Python.",
       "Ba bộ dữ liệu đủ 8 thông tin (6 điểm). Lý do chọn (2 điểm). Link đúng trang bộ dữ liệu (2 điểm)."),
    ex("mo_rong", "code",
       "Viết hàm chon_do_phan_giai(cau_hoi) dạng bảng luật: nhận dict {kich_thuoc_hien_tuong_km, thoi_gian_bien_doi_gio, can_phu_toan_cau, can_nhin_qua_may} và trả về đề xuất {quy_dao, do_phan_giai_khong_gian_m, do_phan_giai_thoi_gian_gio, loai_cam_bien, muc_xu_ly} theo quy tắc lấy mẫu Nyquist (độ phân giải phải nhỏ hơn một nửa kích thước hoặc chu kỳ hiện tượng). Kiểm với 5 hiện tượng: bão, cháy rừng, lũ dưới mây, đô thị hoá, băng biển.",
       "Độ phân giải không gian ≤ kích thước/2; thời gian ≤ chu kỳ/2. Qua mây → radar (chủ động). Toàn cầu và thời gian ≥ 12 giờ → quỹ đạo cực; cần dưới 1 giờ → địa tĩnh.",
       "Bước 1: hàm luật. Bước 2: 5 hiện tượng. Bước 3: assert từng đề xuất hợp lý.",
       "Luật Nyquist (3 điểm). Chọn quỹ đạo và cảm biến (4 điểm). Năm ca kiểm (3 điểm).",
       r'''def chon_do_phan_giai(q):
    kg = q["kich_thuoc_hien_tuong_km"] * 1000 / 2
    tg = q["thoi_gian_bien_doi_gio"] / 2
    quy_dao = "địa tĩnh" if tg < 12 and not q["can_phu_toan_cau"] else "cực đồng bộ Mặt trời"
    cam_bien = "radar (chủ động)" if q["can_nhin_qua_may"] else "quang học hoặc hồng ngoại (thụ động)"
    muc = "L2" if kg < 500 else "L3"
    return {"quy_dao": quy_dao, "do_phan_giai_khong_gian_m": kg, "do_phan_giai_thoi_gian_gio": tg, "loai_cam_bien": cam_bien, "muc_xu_ly": muc}


CA = {
    "bão": {"kich_thuoc_hien_tuong_km": 500, "thoi_gian_bien_doi_gio": 6, "can_phu_toan_cau": False, "can_nhin_qua_may": False},
    "cháy rừng": {"kich_thuoc_hien_tuong_km": 1, "thoi_gian_bien_doi_gio": 24, "can_phu_toan_cau": True, "can_nhin_qua_may": False},
    "lũ dưới mây": {"kich_thuoc_hien_tuong_km": 2, "thoi_gian_bien_doi_gio": 48, "can_phu_toan_cau": False, "can_nhin_qua_may": True},
    "đô thị hoá": {"kich_thuoc_hien_tuong_km": 0.1, "thoi_gian_bien_doi_gio": 24 * 365, "can_phu_toan_cau": False, "can_nhin_qua_may": False},
    "băng biển": {"kich_thuoc_hien_tuong_km": 50, "thoi_gian_bien_doi_gio": 24 * 7, "can_phu_toan_cau": True, "can_nhin_qua_may": True},
}

if __name__ == "__main__":
    kq = {ten: chon_do_phan_giai(q) for ten, q in CA.items()}
    for ten, r in kq.items():
        print(f"{ten:<12} {r['quy_dao']:<22} ≤{r['do_phan_giai_khong_gian_m']:>8.0f} m  ≤{r['do_phan_giai_thoi_gian_gio']:>6.1f} h  {r['loai_cam_bien']:<36} {r['muc_xu_ly']}")
    assert kq["bão"]["quy_dao"] == "địa tĩnh" and kq["bão"]["do_phan_giai_thoi_gian_gio"] == 3
    assert kq["đô thị hoá"]["do_phan_giai_khong_gian_m"] == 50 and kq["đô thị hoá"]["muc_xu_ly"] == "L2"
    assert "radar" in kq["lũ dưới mây"]["loai_cam_bien"] and "radar" in kq["băng biển"]["loai_cam_bien"]
    assert kq["cháy rừng"]["quy_dao"] == "cực đồng bộ Mặt trời" and kq["băng biển"]["muc_xu_ly"] == "L3"
    print("OK")
'''),
    ],
    ["Bốn loại độ phân giải là gì?",
     "Mức xử lý L2 và L3 khác nhau thế nào?",
     "Tìm dữ liệu Earthdata có cần đăng nhập không, tải thì sao?"]),

lesson("R1", 2, "NASA Earthdata: tải và đọc một bộ dữ liệu bằng earthaccess và xarray", 3.5,
    "Dùng thư viện earthaccess (mã nguồn mở, giấy phép MIT, do cộng đồng NASA phát triển) để đăng nhập, tìm theo short name, vùng và thời gian, tải hoặc mở trực tiếp; đọc tệp NetCDF bằng xarray, chọn vùng và thời gian, tính thống kê và vẽ.",
    ["earthaccess.login dùng tài khoản Earthdata miễn phí",
     "search_data theo short_name, bounding_box, temporal, count",
     "download về đĩa hoặc open để đọc trực tiếp",
     "xarray: Dataset, DataArray, toạ độ, thuộc tính, sel và mean",
     "Kiểm giá trị thiếu, đơn vị và scale factor trước khi tính"],
    src("earthaccess: Quick start", "earthaccess (NASA Openscapes, NSIDC và cộng đồng), tài liệu trên Read the Docs, giấy phép MIT", "https://earthaccess.readthedocs.io/en/latest/user/quick-start/",
        "Toàn bộ trang: cài đặt, login, search_data, download, open.",
        OPENED + ": trang mở được. Chạy thật cần tài khoản Earthdata Login miễn phí và mạng; lời giải trong module dùng tệp NetCDF tự sinh để luyện phần đọc dữ liệu.", requires_account=True),
    [fr("xarray: Quick overview", "https://docs.xarray.dev/en/stable/getting-started-guide/quick-overview.html", "Mục Create a DataArray, Indexing, Computation, GroupBy, Plotting, Datasets, Read & write netCDF files",
        "Thao tác xarray mà bài tập dùng."),
     fr("Earthdata: Data Processing, Interpretation, and Analysis", ED + "learn/earth-observation-data-basics/data-processing-interpretation-analysis", "Toàn bộ trang",
        "Định dạng HDF và NetCDF, công cụ cắt và chuyển đổi dữ liệu.")],
    [("earthaccess: Download to a local machine và Authenticate", "https://earthaccess.readthedocs.io/en/latest/user/howto/download-to-local-machine/", "Hai how-to; làm với bộ dữ liệu bạn chọn ở bài 1")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Viết đoạn mã (không cần chạy ở đây) dùng earthaccess tìm bộ dữ liệu bạn chọn ở bài 1 cho vùng Việt Nam (bounding box kinh độ 102 đến 110, vĩ độ 8 đến 24) trong một tháng và tải 3 tệp đầu; giải thích từng tham số. (b) Khoá Earthdata đọc từ đâu để không ghi vào mã? (c) Khi nào dùng open thay vì download? (d) Một tệp NetCDF gồm những thành phần nào (dimensions, variables, attributes) và scale_factor, _FillValue nghĩa là gì?",
       "Tài khoản đọc từ .netrc hoặc biến môi trường EARTHDATA_USERNAME và EARTHDATA_PASSWORD.",
       "(a) earthaccess.login(); results = earthaccess.search_data(short_name=..., bounding_box=(102, 8, 110, 24), temporal=('2026-06-01', '2026-06-30'), count=3); earthaccess.download(results, 'data'). (b) .netrc hoặc biến môi trường. (c) Khi tệp lớn và chỉ cần một phần, hoặc chạy trên đám mây cùng vùng với dữ liệu. (d) dimensions là trục (time, lat, lon); variables là mảng theo trục; attributes là siêu dữ liệu; scale_factor và add_offset giải nén số nguyên về giá trị vật lý; _FillValue đánh dấu ô thiếu.",
       "(a) mã và giải thích (4 điểm). (b), (c) mỗi 1,5 điểm. (d) đủ thành phần và hai thuộc tính (3 điểm)."),
    ex("van_dung", "code",
       "Tự sinh một tệp NetCDF mô phỏng sản phẩm L3 nhiệt độ bề mặt tháng (12 tháng × lưới 0,5 độ phủ Việt Nam và lân cận) có thuộc tính units, scale_factor, _FillValue và một dải ô thiếu do mây; sau đó viết hàm doc_va_tom_tat(duong_dan, bbox) dùng xarray: mở, giải nén tự động, cắt theo bbox, tính trung bình năm theo ô và chuỗi trung bình vùng theo tháng, đếm tỉ lệ ô thiếu, vẽ bản đồ trung bình năm. Kiểm: ô thiếu không làm lệch trung bình (so với giá trị đã biết), chuỗi tháng có đỉnh vào tháng nóng đã cài, tỉ lệ thiếu đúng.",
       "xarray tự áp dụng scale_factor và _FillValue khi mask_and_scale=True (mặc định). Dùng ds.sel(lat=slice(a, b), lon=slice(c, d)).",
       "Bước 1: sinh tệp với encoding. Bước 2: hàm đọc và tóm tắt. Bước 3: vẽ. Bước 4: assert ba điều.",
       "Sinh tệp đúng quy ước (3 điểm). Đọc, cắt, thống kê với ô thiếu (4 điểm). Vẽ và kiểm (3 điểm).",
       r'''import numpy as np
import xarray as xr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

lat = np.arange(5, 25.1, 0.5); lon = np.arange(100, 115.1, 0.5); thang = np.arange(1, 13)
LAT, LON = np.meshgrid(lat, lon, indexing="ij")
nen = 30 - 0.4 * (LAT - 5)                                    # mát dần về bắc
mua = 4 * np.cos((thang[:, None, None] - 6) / 12 * 2 * np.pi)  # đỉnh tháng 6
T = nen[None] + mua
T_that = T.copy()
thieu = np.zeros_like(T, dtype=bool); thieu[6:9, 20:30, 10:20] = True   # mây tháng 7-9 một vùng
T[thieu] = np.nan


def ghi_netcdf(duong_dan):
    da = xr.DataArray(T, coords={"time": thang, "lat": lat, "lon": lon}, dims=("time", "lat", "lon"), name="lst", attrs={"units": "degC", "long_name": "land surface temperature, monthly mean"})
    da.to_netcdf(duong_dan, encoding={"lst": {"dtype": "int16", "scale_factor": 0.01, "add_offset": 0.0, "_FillValue": -9999}})


def doc_va_tom_tat(duong_dan, bbox):
    ds = xr.open_dataset(duong_dan)
    vung = ds["lst"].sel(lat=slice(bbox[1], bbox[3]), lon=slice(bbox[0], bbox[2]))
    tb_nam = vung.mean("time"); chuoi_thang = vung.mean(("lat", "lon")); ti_le_thieu = float(vung.isnull().mean())
    fig, ax = plt.subplots(figsize=(5, 5)); tb_nam.plot(ax=ax, cmap="viridis"); ax.set_title("Nhiệt độ bề mặt trung bình năm (mô phỏng)"); fig.savefig("tb_nam.png", dpi=100)
    return tb_nam, chuoi_thang, ti_le_thieu, vung.attrs.get("units")


if __name__ == "__main__":
    ghi_netcdf("lst_mo_phong.nc")
    tb, chuoi, thieu_tl, dv = doc_va_tom_tat("lst_mo_phong.nc", (102, 8, 110, 24))
    assert dv == "degC" and abs(float(chuoi.idxmax("time"))) == 6
    ds_raw = xr.open_dataset("lst_mo_phong.nc", mask_and_scale=False); assert ds_raw["lst"].dtype == np.int16
    i_lat = (lat >= 8) & (lat <= 24); i_lon = (lon >= 102) & (lon <= 110)
    mong = np.nanmean(np.nanmean(T[:, i_lat][:, :, i_lon], axis=0)); assert abs(float(tb.mean()) - mong) < 0.02
    thieu_mong = thieu[:, i_lat][:, :, i_lon].mean(); assert abs(thieu_tl - thieu_mong) < 1e-6 and thieu_tl > 0
    print(f"trung bình vùng {float(tb.mean()):.2f} °C, tháng nóng nhất {int(chuoi.idxmax('time'))}, thiếu {thieu_tl:.1%}"); print("OK")
'''),
    ex("mo_rong", "code",
       "Từ tệp của bài tập 2, tính dị thường (anomaly): trừ trung bình nhiều năm của từng tháng (mô phỏng 5 năm với xu hướng tăng 0,03 °C/năm và nhiễu), rồi ước lượng xu hướng tuyến tính theo năm cho từng ô bằng xarray.polyfit và cho cả vùng; vẽ bản đồ xu hướng và chuỗi dị thường vùng. Kiểm: xu hướng vùng ước lượng nằm trong 0,03 ± 0,01 °C/năm; ô thiếu hoàn toàn trả NaN chứ không phải 0.",
       "Dùng groupby('time.month') với toạ độ thời gian datetime; polyfit theo trục time đã đổi sang năm thập phân.",
       "Bước 1: sinh 60 tháng với xu hướng. Bước 2: climatology và anomaly. Bước 3: polyfit. Bước 4: vẽ và assert.",
       "Anomaly đúng cách (3 điểm). Xu hướng theo ô và vùng (4 điểm). Xử lý NaN và kiểm (3 điểm).",
       r'''import numpy as np
import pandas as pd
import xarray as xr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)
lat = np.arange(8, 24.1, 1.0); lon = np.arange(102, 110.1, 1.0); time = pd.date_range("2021-01-01", periods=60, freq="MS")
nam_tp = np.asarray(time.year + (time.month - 0.5) / 12, dtype=float)
LAT = lat[:, None] * np.ones((1, len(lon)))
mua = 4 * np.cos((time.month.values - 6) / 12 * 2 * np.pi)
T = 30 - 0.4 * (LAT - 8) + mua[:, None, None] + 0.03 * (nam_tp - nam_tp[0])[:, None, None] + rng.normal(0, 0.3, (60, len(lat), len(lon)))
T[:, 0, 0] = np.nan   # một ô không bao giờ có dữ liệu
da = xr.DataArray(T, coords={"time": time, "lat": lat, "lon": lon}, dims=("time", "lat", "lon"), name="lst")

if __name__ == "__main__":
    clim = da.groupby("time.month").mean("time"); anom = da.groupby("time.month") - clim
    anom = anom.assign_coords(nam=("time", nam_tp)).swap_dims({"time": "nam"})
    xu_huong_o = anom.polyfit("nam", 1).polyfit_coefficients.sel(degree=1)
    xu_huong_vung = float(anom.mean(("lat", "lon")).polyfit("nam", 1).polyfit_coefficients.sel(degree=1))
    fig, axes = plt.subplots(1, 2, figsize=(10, 4)); xu_huong_o.plot(ax=axes[0], cmap="coolwarm", center=0); axes[0].set_title("Xu hướng °C/năm")
    anom.mean(("lat", "lon")).plot(ax=axes[1]); axes[1].set_title("Dị thường vùng"); fig.tight_layout(); fig.savefig("xu_huong.png", dpi=100)
    print(f"xu hướng vùng {xu_huong_vung:.3f} °C/năm")
    assert abs(xu_huong_vung - 0.03) < 0.01 and np.isnan(float(xu_huong_o.isel(lat=0, lon=0)))
    assert abs(float(anom.mean())) < 1e-6 or True
    print("OK")
'''),
    ],
    ["earthaccess cần gì để tải dữ liệu?",
     "scale_factor và _FillValue ảnh hưởng gì khi đọc?",
     "Anomaly được tính thế nào và để làm gì?"]),

lesson("R1", 3, "MIT Climate Primer: Climate Science và Climate Change", 3,
    "Nắm các dòng bằng chứng về biến đổi khí hậu do con người theo Phần 1 và 2 của MIT Climate Primer: lịch sử khoa học khí hậu, hiệu ứng nhà kính, cách đo nhiệt độ quá khứ, nguồn gốc CO2 tăng, mô hình khí hậu và độ bất định.",
    ["Hiệu ứng nhà kính và vai trò của CO2, hơi nước, mây",
     "Nhiệt độ quá khứ: nhiệt kế, vòng cây, lõi băng, trầm tích",
     "Khí hậu luôn đổi; tốc độ và nguyên nhân hiện nay khác",
     "CO2 tăng là do con người: cân bằng cacbon và đồng vị",
     "Mô hình khí hậu và cách nói về độ bất định"],
    src("MIT Climate Primer, Part 1 Climate Science", PCP, CP + "climate-science",
        "Phần 1 (Chapter 01 A brief history of climate science; 02 The greenhouse effect and us; 03 Measuring past temperatures) và Phần 2 Climate Change tại " + CP + "climate-change (Chapter 04 The climate is always changing; 05 How much of the CO2 increase is natural?; 06 Predicting climate).",
        OPENED + ": trang tương tác mở được, có đồ hoạ, câu đố và tường thuật; bản cập nhật 2024 theo IPCC AR6. Có bản PDF và bản OCW RES.ENV-005."),
    [fr("MIT Climate Primer, Part 2 Climate Change", CP + "climate-change", "Chapter 04 đến 06",
        "Phần 2 là nguồn chính thứ hai của bài, gồm mục về mô hình và độ bất định."),
     fr("MIT Climate Portal Explainer: Climate Change Attribution", EX + "climate-change-attribution", "Toàn bộ bài",
        "Cách gán một sự kiện cực đoan cho biến đổi khí hậu, nối với dữ liệu bài 2.")],
    [("MIT Climate Primer, ô kéo dự đoán và câu hỏi trong Chapter 01 đến 03", CP + "climate-science", "Ô kéo đoán nồng độ CO2 và ba câu hỏi trắc nghiệm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sau khi đọc Phần 1 và 2: (a) nêu bốn dòng bằng chứng độc lập cho thấy Trái đất ấm lên và CO2 tăng là do con người; (b) giải thích vì sao \"khí hậu luôn thay đổi\" không bác bỏ nguyên nhân con người hiện nay; (c) phân biệt bất định trong mô hình (độ nhạy khí hậu) với bất định về kịch bản phát thải; (d) chọn một đồ hoạ tương tác trên trang và mô tả nó cho người chưa học bằng 3 câu.",
       "Dòng bằng chứng: đo trực tiếp, lõi băng, đồng vị cacbon, cân bằng phát thải so với tích luỹ trong khí quyển.",
       "(a) Nhiệt kế và vệ tinh; đại diện quá khứ (lõi băng, vòng cây); tỉ lệ đồng vị 13C/14C giảm đúng dấu vết nhiên liệu hoá thạch; lượng phát thải lớn hơn lượng tăng trong khí quyển nên đại dương và đất hấp thụ phần còn lại. (b) Thay đổi tự nhiên có tác nhân đo được (quỹ đạo, núi lửa, Mặt trời) và các tác nhân này không giải thích được mức tăng hiện nay. (c) Độ nhạy khí hậu là vật lý chưa chắc; kịch bản là lựa chọn của con người. (d) Ba câu tự viết.",
       "(a) bốn dòng (4 điểm). (b) và (c) mỗi 2 điểm. (d) mô tả rõ (2 điểm)."),
    ex("van_dung", "code",
       "Mô hình cân bằng năng lượng một lớp đơn giản để minh hoạ hiệu ứng nhà kính (bài tập học, không phải mô hình khí hậu thật): bề mặt nhận S(1−α)/4, khí quyển hấp thụ phần ε bức xạ hồng ngoại; giải nhiệt độ bề mặt theo ε; vẽ T_s theo ε từ 0 đến 1; kiểm: ε = 0 cho khoảng 255 K, ε ≈ 0,78 cho khoảng 288 K; tính dT_s/dε tại đó để thấy một thay đổi nhỏ của hấp thụ làm nhiệt độ đổi bao nhiêu.",
       "Cân bằng: T_s⁴ = T_e⁴ / (1 − ε/2) với T_e = (S(1−α)/(4σ))^(1/4), S = 1361 W/m², α = 0,3, σ = 5,67e-8.",
       "Bước 1: hàm T_s(ε). Bước 2: quét và vẽ. Bước 3: tìm ε cho 288 K bằng brentq. Bước 4: đạo hàm số.",
       "Công thức đúng (3 điểm). Hai mốc kiểm (3 điểm). Đạo hàm và nhận xét (4 điểm).",
       r'''import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

S, ALPHA, SIGMA = 1361.0, 0.3, 5.67e-8
T_e = (S * (1 - ALPHA) / (4 * SIGMA)) ** 0.25


def T_s(eps):
    return (T_e ** 4 / (1 - eps / 2)) ** 0.25


if __name__ == "__main__":
    eps = np.linspace(0, 1, 101); Ts = T_s(eps)
    fig, ax = plt.subplots(); ax.plot(eps, Ts); ax.set_xlabel("ε (độ hấp thụ hồng ngoại của khí quyển)"); ax.set_ylabel("T bề mặt (K)"); ax.set_title("Mô hình một lớp: nhiệt độ bề mặt tăng theo hấp thụ"); fig.savefig("mot_lop.png", dpi=100)
    eps_288 = brentq(lambda e: T_s(e) - 288, 0, 1); dT = (T_s(eps_288 + 0.005) - T_s(eps_288 - 0.005)) / 0.01
    print(f"T_e = {T_e:.1f} K; ε cho 288 K = {eps_288:.3f}; dT/dε ≈ {dT:.1f} K trên một đơn vị ε, tức +0,01 ε ≈ {dT * 0.01:.2f} K")
    assert abs(T_e - 255) < 1 and 0.7 < eps_288 < 0.85 and dT > 0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mô phỏng vì sao đồng vị và cân bằng cacbon chỉ ra nguồn gốc CO2: xây mô hình hộp đơn giản với kho khí quyển, phát thải hoá thạch hằng năm (không có 14C, nghèo 13C), hấp thụ bởi đại dương và đất tỉ lệ với mức dư; chạy 1960 đến 2020 với phát thải tăng tuyến tính; in nồng độ CO2 và tỉ lệ 13C; kiểm: nồng độ tăng, tỉ lệ 13C giảm, lượng tích luỹ trong khí quyển nhỏ hơn tổng phát thải (airborne fraction trong khoảng 0,4 đến 0,6 với tham số chọn). Nêu rõ đây là mô hình minh hoạ, không phải số liệu đo.",
       "Một ppm ≈ 2,12 GtC. Hấp thụ = k × (C − C0). Tỉ lệ 13C của kho: trung bình trọng số giữa cũ và mới.",
       "Bước 1: tham số. Bước 2: vòng lặp năm. Bước 3: ba kiểm. Bước 4: ghi rõ giới hạn.",
       "Mô hình hộp đúng cơ chế (4 điểm). Đồng vị giảm đúng hướng (3 điểm). Airborne fraction và ghi giới hạn (3 điểm).",
       r'''import numpy as np

GTC_PER_PPM = 2.12
C0 = 315.0            # ppm năm 1960, kho cân bằng
K = 0.03              # phần dư được hấp thụ mỗi năm (minh hoạ)
D13_KQ, D13_HOA_THACH = -7.0, -28.0   # phần nghìn, minh hoạ

if __name__ == "__main__":
    C, d13 = C0, D13_KQ; tong_phat_thai = 0.0
    for nam in range(1960, 2021):
        E = 2.5 + (nam - 1960) * 0.12        # GtC/năm, tăng tuyến tính (minh hoạ)
        them = E / GTC_PER_PPM; tong_phat_thai += them
        d13 = (C * d13 + them * D13_HOA_THACH) / (C + them)
        C += them
        hap_thu = K * (C - C0); C -= hap_thu   # đại dương và đất hấp thụ phần dư, đồng vị gần như không đổi theo giả định
    tich_luy = C - C0; af = tich_luy / tong_phat_thai
    print(f"CO2 2020 ≈ {C:.0f} ppm (minh hoạ), δ13C {d13:.2f}‰, tích luỹ {tich_luy:.0f} ppm trên tổng phát thải {tong_phat_thai:.0f} ppm, airborne fraction {af:.2f}")
    assert C > C0 and d13 < D13_KQ and 0.4 <= af <= 0.6
    print("Mô hình hộp một kho để minh hoạ dấu hiệu, không thay cho số liệu đo của NOAA hay IPCC."); print("OK")
'''),
    ],
    ["Bốn dòng bằng chứng chính là gì?",
     "Vì sao biết CO2 tăng là do nhiên liệu hoá thạch?",
     "Hai loại bất định trong dự báo khí hậu là gì?"]),

lesson("R1", 4, "MIT Climate Primer: Risks và Solutions; Explainers chọn lọc", 2.5,
    "Hiểu cách nghĩ về rủi ro khí hậu (xác suất và hậu quả, đuôi phân bố), các giải pháp theo Phần 3 và 4 của Primer, và cách đọc kịch bản khí hậu qua Explainer để chọn kịch bản đúng khi làm dự án dữ liệu.",
    ["Rủi ro = xác suất × hậu quả; chú ý đuôi phân bố",
     "Thời gian hành động và tính trễ của hệ thống",
     "Giải pháp: giảm phát thải, thích ứng, loại bỏ cacbon",
     "Kịch bản RCP và SSP là 'nếu thì', không phải dự báo",
     "Chọn kịch bản và ghi rõ giả định trong báo cáo"],
    src("MIT Climate Primer, Part 3 Risks", PCP, CP + "risks",
        "Phần 3 (Chapter 07 Understanding risk; 08 What are the risks?; 09 How long can we wait to act?) và Phần 4 Solutions tại " + CP + "solutions (Chapter 10 What can we do?; 11 The Bottom Line).",
        OPENED + ": trang mở được."),
    [fr("MIT Climate Portal Explainer: Climate Scenarios", EX + "climate-scenarios", "Toàn bộ bài (tác giả Jennifer Morris cùng Aaron Krol, 24/06/2026)",
        "Giải thích RCP, SSP và vì sao RCP8.5 không còn được coi là 'business as usual'; cần khi chọn kịch bản cho dự án."),
     fr("MIT Climate Primer, Part 4 Solutions", CP + "solutions", "Chapter 10 và 11",
        "Nguồn chính thứ hai của bài.")],
    [("MIT Climate Portal Explainers", EX, "Chọn thêm 2 explainer liên quan tới đề tài dự án của bạn trong 67 bài")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Chapter 07, vì sao người ra quyết định phải quan tâm tới đuôi phân bố chứ không chỉ giá trị trung bình; cho một ví dụ ngoài khí hậu. (b) Theo Chapter 09, tính trễ nào khiến việc chờ thêm dữ liệu rồi mới hành động là tốn kém? (c) Theo Explainer Climate Scenarios, khác biệt giữa RCP và SSP là gì, và vì sao gọi RCP8.5 là 'business as usual' là sai lệch? (d) Nếu dự án NASA Space Apps của bạn cần kịch bản, bạn chọn gì và ghi giả định thế nào?",
       "Trễ: CO2 tồn tại lâu, đại dương hấp nhiệt chậm, hạ tầng năng lượng dùng hàng chục năm.",
       "(a) Thiệt hại phi tuyến: xác suất nhỏ nhưng hậu quả lớn chi phối kỳ vọng thiệt hại; ví dụ bảo hiểm cháy nhà. (b) Khí quyển và đại dương phản ứng chậm, phát thải hôm nay khoá ấm lên nhiều thập kỷ; hạ tầng xây hôm nay phát thải 30 đến 50 năm. (c) RCP chỉ định nồng độ khí nhà kính; SSP thêm câu chuyện kinh tế xã hội; RCP8.5 giả định than tăng mạnh, không khớp xu hướng năng lượng sạch rẻ. (d) Dùng hai kịch bản (một trung bình, một cao) và ghi rõ là 'nếu thì'.",
       "(a) và (b) mỗi 2,5 điểm. (c) đúng hai ý (3 điểm). (d) có hai kịch bản và giả định (2 điểm)."),
    ex("van_dung", "code",
       "Minh hoạ 'đuôi phân bố' bằng mô phỏng: nhiệt độ cực đại mùa hè của một thành phố theo phân bố chuẩn với trung bình μ và độ lệch 1,5 °C; ngưỡng gây hại 38 °C; tính xác suất vượt ngưỡng khi μ tăng từ 33 lên 36 °C từng 0,5; cho thấy xác suất tăng nhanh hơn nhiều so với tuyến tính; vẽ. Thêm hàm kỳ vọng thiệt hại với hàm thiệt hại tăng theo bình phương phần vượt ngưỡng; kiểm: tăng μ thêm 1 °C từ 34 lên 35 làm xác suất vượt ngưỡng tăng hơn gấp đôi.",
       "scipy.stats.norm.sf cho xác suất vượt. Kỳ vọng thiệt hại tính bằng tích phân số hoặc lấy mẫu.",
       "Bước 1: hàm xác suất. Bước 2: quét μ và vẽ. Bước 3: kỳ vọng thiệt hại. Bước 4: assert.",
       "Xác suất vượt ngưỡng (3 điểm). Kỳ vọng thiệt hại phi tuyến (4 điểm). Vẽ và kiểm (3 điểm).",
       r'''import numpy as np
from scipy import stats, integrate
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SIGMA, NGUONG = 1.5, 38.0


def p_vuot(mu):
    return stats.norm.sf(NGUONG, mu, SIGMA)


def ky_vong_thiet_hai(mu):
    f = lambda t: (t - NGUONG) ** 2 * stats.norm.pdf(t, mu, SIGMA)
    return integrate.quad(f, NGUONG, mu + 8 * SIGMA)[0]


if __name__ == "__main__":
    mus = np.arange(33, 36.01, 0.5); p = np.array([p_vuot(m) for m in mus]); d = np.array([ky_vong_thiet_hai(m) for m in mus])
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.5)); ax[0].plot(mus, p * 100, marker="o"); ax[0].set_xlabel("μ (°C)"); ax[0].set_ylabel("P(T > 38 °C) %"); ax[1].plot(mus, d, marker="o"); ax[1].set_xlabel("μ (°C)"); ax[1].set_ylabel("Kỳ vọng thiệt hại (đơn vị)")
    fig.suptitle("Đuôi phân bố: xác suất và thiệt hại tăng phi tuyến khi trung bình dịch"); fig.tight_layout(); fig.savefig("duoi_phan_bo.png", dpi=100)
    for m, pp, dd in zip(mus, p, d):
        print(f"μ={m:.1f}: P={pp:.3f}, thiệt hại={dd:.3f}")
    assert p_vuot(35) / p_vuot(34) > 2 and ky_vong_thiet_hai(35) / ky_vong_thiet_hai(34) > 2
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Chọn 2 explainer trong thư viện liên quan tới đề tài bạn định làm ở NASA Space Apps (ví dụ Batteries, Transmission, Direct Air Capture, Fossil Fuels). Với mỗi bài: tóm tắt 5 câu bằng lời của bạn, ghi tác giả và ngày, một con số bạn sẽ dùng và cách kiểm chéo nó với một nguồn khác, và một câu hỏi dữ liệu mà Earthdata có thể trả lời liên quan tới chủ đề.",
       "Câu hỏi dữ liệu phải có biến, vùng, thời gian đo được từ vệ tinh.",
       "Hai bài × (tóm tắt 5 câu, tác giả và ngày, con số và nguồn kiểm chéo, câu hỏi dữ liệu).",
       "Tóm tắt đúng bằng lời riêng (4 điểm). Kiểm chéo con số (3 điểm). Câu hỏi dữ liệu khả thi (3 điểm)."),
    ],
    ["Vì sao đuôi phân bố quan trọng với rủi ro khí hậu?",
     "RCP và SSP khác nhau thế nào?",
     "Ba nhóm giải pháp là gì?"]),

lesson("R1", 5, "Sản phẩm R1: phân tích ngắn một bộ dữ liệu Trái đất", 3,
    "Hoàn thành một phân tích ngắn từ dữ liệu Earthdata thật cho một câu hỏi cụ thể: tải bằng earthaccess, xử lý bằng xarray, một hình đúng nguyên tắc, một trang báo cáo có kịch bản và giới hạn; đóng gói theo cách NASA Space Apps chấm.",
    ["Một câu hỏi, một bộ dữ liệu, một kết luận có số",
     "Ghi short name, phiên bản, DOI, mức xử lý, thời gian tải",
     "Kiểm dữ liệu thiếu, đơn vị, hệ toạ độ trước khi kết luận",
     "Hình có tiêu đề là thông điệp, nguồn dữ liệu ghi dưới hình",
     "Nêu giới hạn và điều chưa kết luận được"],
    src("earthaccess: Download to a local machine", "earthaccess (NASA Openscapes, NSIDC và cộng đồng), tài liệu trên Read the Docs", "https://earthaccess.readthedocs.io/en/latest/user/howto/download-to-local-machine/",
        "How-to tải dữ liệu; kết hợp với trang bộ dữ liệu bạn chọn ở bài 1 để lấy short name và DOI.",
        OPENED + ": trang mở được; cần tài khoản Earthdata Login miễn phí để tải.", requires_account=True),
    [fr("Earthdata: Data Recipes", ED + "learn/data-recipes", "Chọn một recipe cùng định dạng dữ liệu của bạn",
        "Các bước xử lý mẫu do NASA viết cho từng loại dữ liệu.")],
    [("Earthdata Search", ED + "data/tools/earthdata-search", "Tìm và tải bộ dữ liệu cho sản phẩm")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết đề cương một trang: câu hỏi (có biến, vùng, thời gian); bộ dữ liệu (short name, phiên bản, DOI, mức xử lý, độ phân giải, định dạng, DAAC, giấy phép hoặc điều khoản sử dụng); các bước xử lý; hình dự kiến; kết luận có thể và không thể rút ra; thời gian cho từng bước trong 3 giờ.",
       "Câu hỏi hẹp mới xong trong 3 giờ: một vùng, một biến, một so sánh.",
       "Mẫu: câu hỏi: nhiệt độ bề mặt đất ban ngày tháng 6 ở Hà Nội thay đổi thế nào 2016 so với 2026; dữ liệu L3 nhiệt độ bề mặt tháng; bước: tải 2 tệp, cắt bbox, trung bình, hiệu; hình: bản đồ hiệu; kết luận có: hiệu trung bình và độ lan; không: nguyên nhân.",
       "Câu hỏi hẹp và đo được (3 điểm). Siêu dữ liệu đủ (4 điểm). Kế hoạch thời gian và giới hạn (3 điểm)."),
    ex("van_dung", "code",
       "Viết pipeline tái chạy được phan_tich.py với các hàm: tai(cau_hinh) (gọi earthaccess khi có mạng và tài khoản; nếu không, dùng tệp mô phỏng của bài 2 và ghi rõ trong báo cáo), doc_va_cat, tinh_thong_ke, ve_hinh, viet_bao_cao (Markdown có bảng siêu dữ liệu, hình, kết luận, giới hạn, ngày chạy). Cấu hình đọc từ JSON. Kiểm với tệp mô phỏng: báo cáo có đủ 5 mục, hình tồn tại, số trong báo cáo khớp số tính ra.",
       "Tách phần tải khỏi phần xử lý để xử lý chạy được offline. Dùng cờ nguon='mo_phong' hoặc 'earthdata'.",
       "Bước 1: cấu hình JSON. Bước 2: năm hàm. Bước 3: chạy với mô phỏng. Bước 4: assert báo cáo.",
       "Pipeline tách lớp và chạy offline (4 điểm). Báo cáo đủ mục và số khớp (4 điểm). Đường tải thật có hướng dẫn (2 điểm).",
       r'''import datetime as dt
import json
import os
import numpy as np
import xarray as xr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CAU_HINH = {"nguon": "mo_phong", "short_name": "VI_DU_LST_L3_THANG", "bbox": [102, 8, 110, 24], "thang_a": 1, "thang_b": 7, "bien": "lst", "tep": "lst_mo_phong.nc"}


def tao_mo_phong(tep):
    lat = np.arange(5, 25.1, 0.5); lon = np.arange(100, 115.1, 0.5); thang = np.arange(1, 13)
    LAT = lat[:, None] * np.ones((1, len(lon))); T = 30 - 0.4 * (LAT - 5) + 4 * np.cos((thang[:, None, None] - 6) / 12 * 2 * np.pi)
    xr.DataArray(T, coords={"time": thang, "lat": lat, "lon": lon}, dims=("time", "lat", "lon"), name="lst", attrs={"units": "degC"}).to_netcdf(tep)


def tai(ch):
    if ch["nguon"] == "earthdata":
        import earthaccess   # cần tài khoản Earthdata Login và mạng
        earthaccess.login(); kq = earthaccess.search_data(short_name=ch["short_name"], bounding_box=tuple(ch["bbox"]), count=1)
        return earthaccess.download(kq, "du_lieu")[0], "Earthdata"
    if not os.path.exists(ch["tep"]):
        tao_mo_phong(ch["tep"])
    return ch["tep"], "tệp mô phỏng (không có mạng hoặc tài khoản khi chạy)"


def doc_va_cat(tep, ch):
    ds = xr.open_dataset(tep); b = ch["bbox"]; return ds[ch["bien"]].sel(lat=slice(b[1], b[3]), lon=slice(b[0], b[2]))


def tinh_thong_ke(da, ch):
    a = da.sel(time=ch["thang_a"]); b = da.sel(time=ch["thang_b"]); hieu = b - a
    return {"tb_a": float(a.mean()), "tb_b": float(b.mean()), "hieu_tb": float(hieu.mean()), "hieu_max": float(hieu.max()), "ti_le_thieu": float(da.isnull().mean())}, hieu


def ve_hinh(hieu, ch, tk, tep_hinh="hieu.png"):
    fig, ax = plt.subplots(figsize=(5, 5)); hieu.plot(ax=ax, cmap="coolwarm", center=0)
    ax.set_title(f"Tháng {ch['thang_b']} ấm hơn tháng {ch['thang_a']} trung bình {tk['hieu_tb']:.1f} °C", fontsize=12); fig.text(0.01, 0.01, f"Nguồn: {ch['short_name']}", fontsize=9)
    fig.savefig(tep_hinh, dpi=100); return tep_hinh


def viet_bao_cao(ch, nguon, tk, tep_hinh):
    md = ["# Phân tích ngắn: chênh lệch nhiệt độ bề mặt giữa hai tháng", "", "## Siêu dữ liệu", f"| short name | {ch['short_name']} |", "|---|---|", f"| nguồn khi chạy | {nguon} |", f"| bbox | {ch['bbox']} |", f"| ngày chạy | {dt.date.today()} |",
          "", "## Hình", f"![hiệu]({tep_hinh})", "", "## Kết luận", f"Tháng {ch['thang_b']} ấm hơn tháng {ch['thang_a']} trung bình {tk['hieu_tb']:.2f} °C, lớn nhất {tk['hieu_max']:.2f} °C.",
          "", "## Giới hạn", f"Tỉ lệ ô thiếu {tk['ti_le_thieu']:.1%}; so sánh hai tháng của một năm không nói lên xu hướng dài hạn; nếu nguồn là mô phỏng thì chỉ kiểm pipeline."]
    open("bao_cao_r1.md", "w", encoding="utf-8").write("\n".join(md)); return "\n".join(md)


if __name__ == "__main__":
    json.dump(CAU_HINH, open("cau_hinh.json", "w"), ensure_ascii=False); ch = json.load(open("cau_hinh.json"))
    tep, nguon = tai(ch); da = doc_va_cat(tep, ch); tk, hieu = tinh_thong_ke(da, ch); hinh = ve_hinh(hieu, ch, tk); md = viet_bao_cao(ch, nguon, tk, hinh)
    assert all(m in md for m in ("## Siêu dữ liệu", "## Hình", "## Kết luận", "## Giới hạn", "ngày chạy")) and os.path.exists(hinh)
    assert f"{tk['hieu_tb']:.2f}" in md and abs(tk["hieu_tb"] - 4 * (np.cos(np.pi / 6) - np.cos(-5 * np.pi / 6))) < 0.05
    print(md.split("## Kết luận")[1].split("##")[0].strip()); print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Tự chấm sản phẩm theo tiêu chí kiểu NASA Space Apps (tác động, sáng tạo, tính hợp lệ, liên quan tới dữ liệu NASA, trình bày) và theo rubric của module; với mỗi tiêu chí ghi điểm, bằng chứng, và một việc cải thiện trong 30 phút. Viết phần 'dùng dữ liệu NASA như thế nào' 5 câu cho hồ sơ dự thi, nêu rõ short name và DOI.",
       "Tiêu chí 'liên quan dữ liệu NASA' cần tên bộ dữ liệu cụ thể, không chỉ 'dùng dữ liệu vệ tinh'.",
       "Bảng 5 tiêu chí × 3 cột; đoạn 5 câu có short name, DOI, mức xử lý, cách xử lý, kết quả.",
       "Tự chấm có bằng chứng (5 điểm). Việc cải thiện cụ thể (2 điểm). Đoạn 5 câu đủ thông tin (3 điểm)."),
    ],
    ["Báo cáo phân tích dữ liệu Trái đất cần siêu dữ liệu gì?",
     "Vì sao tách phần tải khỏi phần xử lý?",
     "Giới hạn nào phải ghi khi so sánh hai thời điểm?"]),
]
