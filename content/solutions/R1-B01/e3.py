def chon_do_phan_giai(q):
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
