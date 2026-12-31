import datetime as dt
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
