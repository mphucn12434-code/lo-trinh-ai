import time

QUYEN = {"khoa-rong": {"doi": "Rồng", "cong_cu": {"truy_hoi": {}, "dat_lich": {"toi_da_ngay": 2}}, "vai": "doi"},
         "khoa-admin": {"doi": "BTC", "cong_cu": {"truy_hoi": {}, "dat_lich": {"toi_da_ngay": 99}, "xem_log": {}}, "vai": "quan_tri"}}
CONG_CU_GHI = {"dat_lich"}
LOG = []


def ghi(khoa, cc, cho_phep, ly_do):
    LOG.append({"t": time.time(), "khoa": khoa, "cong_cu": cc, "cho_phep": cho_phep, "ly_do": ly_do}); return cho_phep, ly_do


def thuc_thi(khoa, cc, args, xac_nhan=False):
    q = QUYEN.get(khoa)
    if not q:
        return ghi(khoa, cc, False, "khoá không hợp lệ")
    if cc not in q["cong_cu"]:
        return ghi(khoa, cc, False, "công cụ ngoài danh sách")
    if cc == "dat_lich":
        if args.get("doi") != q["doi"] and q["vai"] != "quan_tri":
            return ghi(khoa, cc, False, "ngoài phạm vi đội")
        da_dat = sum(1 for l in LOG if l["khoa"] == khoa and l["cong_cu"] == cc and l["cho_phep"] and l.get("ngay") == args["ngay"])
        if da_dat >= q["cong_cu"][cc]["toi_da_ngay"]:
            return ghi(khoa, cc, False, "vượt hạn mức ngày")
    if cc in CONG_CU_GHI and not xac_nhan:
        return ghi(khoa, cc, False, "thiếu xác nhận")
    ok = ghi(khoa, cc, True, "cho phép"); LOG[-1]["ngay"] = args.get("ngay"); return ok


if __name__ == "__main__":
    assert thuc_thi("khoa-la", "truy_hoi", {})[1] == "khoá không hợp lệ"
    assert thuc_thi("khoa-rong", "xem_log", {})[1] == "công cụ ngoài danh sách"
    assert thuc_thi("khoa-rong", "dat_lich", {"doi": "Hổ", "ngay": "2027-07-02"}, True)[1] == "ngoài phạm vi đội"
    assert thuc_thi("khoa-rong", "dat_lich", {"doi": "Rồng", "ngay": "2027-07-02"})[1] == "thiếu xác nhận"
    assert thuc_thi("khoa-rong", "dat_lich", {"doi": "Rồng", "ngay": "2027-07-02"}, True)[0]
    assert thuc_thi("khoa-rong", "dat_lich", {"doi": "Rồng", "ngay": "2027-07-02"}, True)[0]
    assert thuc_thi("khoa-rong", "dat_lich", {"doi": "Rồng", "ngay": "2027-07-02"}, True)[1] == "vượt hạn mức ngày"
    assert thuc_thi("khoa-rong", "truy_hoi", {})[0] and thuc_thi("khoa-admin", "xem_log", {})[0]
    print(f"{len(LOG)} quyết định, từ chối {sum(not l['cho_phep'] for l in LOG)}"); print("OK")
