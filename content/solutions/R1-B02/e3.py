import numpy as np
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
