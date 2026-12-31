import numpy as np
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
