import re

KICH_BAN = """## Vấn đề (40 s)
""" + " ".join(["từ"] * 90) + """
## Giải pháp (40 s)
""" + " ".join(["từ"] * 180) + """
## Demo (120 s)
""" + " ".join(["từ"] * 260) + """
## Kết quả (45 s)
""" + " ".join(["từ"] * 50) + """
## Bước tiếp (30 s)
""" + " ".join(["từ"] * 70) + "\n"


def phan_tich(md, gioi_han_s=300, cham=100, nhanh=160):
    phan = re.split(r"^## ", md, flags=re.M)[1:]; ket_qua = []
    for p in phan:
        dau, _, than = p.partition("\n"); m = re.match(r"(.+?) \((\d+) s\)", dau)
        ten, giay = m.group(1), int(m.group(2)); so_tu = len(than.split()); toc_do = so_tu / giay * 60
        canh_bao = "quá nhanh" if toc_do > nhanh else "quá chậm" if toc_do < cham else ""
        ket_qua.append({"phan": ten, "giay": giay, "so_tu": so_tu, "tu_phut": round(toc_do), "canh_bao": canh_bao})
    tong = sum(r["giay"] for r in ket_qua)
    return ket_qua, tong, tong <= gioi_han_s


if __name__ == "__main__":
    kq, tong, dat = phan_tich(KICH_BAN)
    for r in kq:
        print(f"{r['phan']:<10} {r['giay']:>4} s {r['so_tu']:>4} từ {r['tu_phut']:>4} từ/phút {r['canh_bao']}")
    print(f"tổng {tong} s, trong giới hạn: {dat}")
    assert [r["canh_bao"] for r in kq] == ["", "quá nhanh", "", "quá chậm", ""] and tong == 275 and dat
    print("OK")
