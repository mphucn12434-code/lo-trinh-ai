import re
import signal
import time

BANG = {"dân số hà nội 2025": "8.6 triệu", "thủ đô việt nam": "Hà Nội", "năm thành lập huce": "1966"}


def chuan_hoa(s):
    s = re.sub(r"\s+", " ", str(s).strip().lower()); s = re.sub(r"[.!?,;:]+$", "", s)
    return re.sub(r"(\d),(\d)", r"\1.\2", s)      # 8,6 -> 8.6


def so_khop(a, b):
    a, b = chuan_hoa(a), chuan_hoa(b)
    try:
        return abs(float(a.replace(",", ".")) - float(b.replace(",", "."))) < 1e-6
    except ValueError:
        return a == b


def agent(cau):
    c = cau.lower()
    if "treo" in c:
        while True:
            pass
    if "lỗi" in c:
        raise RuntimeError("công cụ hỏng")
    if "hai bước" in c:
        return str(int(BANG["năm thành lập huce"]) + 10)
    m = re.fullmatch(r"(\d+)\s*([+*-])\s*(\d+)", c.replace(" ", "")) or re.search(r"(\d+)\s*([+*-])\s*(\d+)", c)
    if m:
        a, op, b = int(m.group(1)), m.group(2), int(m.group(3)); return str(a + b if op == "+" else a - b if op == "-" else a * b)
    for k, v in BANG.items():
        if k in c:
            return v
    return "không biết"


def danh_gia(agent, bo, timeout_s=1):
    vet = []
    for q in bo:
        t = time.perf_counter(); du, loi = None, None
        def het(sig, fr): raise TimeoutError("quá thời gian")
        cu = signal.signal(signal.SIGALRM, het); signal.alarm(timeout_s)
        try:
            du = agent(q["cau"])
        except Exception as e:
            loi = f"{type(e).__name__}: {e}"
        finally:
            signal.alarm(0); signal.signal(signal.SIGALRM, cu)
        vet.append({"id": q["id"], "muc": q["muc"], "dap_an": q["dap_an"], "du_doan": du, "dung": du is not None and so_khop(du, q["dap_an"]), "thoi_gian": time.perf_counter() - t, "loi": loi})
    theo_muc = {m: (sum(v["dung"] for v in vet if v["muc"] == m), sum(1 for v in vet if v["muc"] == m)) for m in sorted({q["muc"] for q in bo})}
    return sum(v["dung"] for v in vet) / len(vet), theo_muc, vet


if __name__ == "__main__":
    bo = [{"id": i, "muc": 1, "cau": f"{a} + {b}", "dap_an": str(a + b)} for i, (a, b) in enumerate([(2, 3), (10, 15), (7, 8), (100, 1), (12, 30)])]
    bo += [{"id": 5, "muc": 1, "cau": "6 * 7", "dap_an": "42"}, {"id": 6, "muc": 2, "cau": "Thủ đô Việt Nam là gì?", "dap_an": "hà nội."}, {"id": 7, "muc": 2, "cau": "Năm thành lập HUCE?", "dap_an": "1966"},
           {"id": 8, "muc": 2, "cau": "Dân số Hà Nội 2025?", "dap_an": "8,6 triệu"}, {"id": 9, "muc": 2, "cau": "Năm thành lập HUCE cộng 10 (hai bước)", "dap_an": "1976"},
           {"id": 10, "muc": 3, "cau": "câu này làm agent lỗi", "dap_an": "x"}, {"id": 11, "muc": 3, "cau": "câu này làm agent treo", "dap_an": "y"},
           {"id": 12, "muc": 3, "cau": "9 - 4", "dap_an": "5"}, {"id": 13, "muc": 1, "cau": "3 * 3", "dap_an": "9.0"}, {"id": 14, "muc": 3, "cau": "không có trong bảng", "dap_an": "z"}]
    diem, theo_muc, vet = danh_gia(agent, bo)
    print("| mức | đúng/tổng |"); [print(f"| {m} | {d}/{n} |") for m, (d, n) in theo_muc.items()]; print(f"tổng {diem:.2f}")
    assert vet[10]["loi"].startswith("RuntimeError") and vet[11]["loi"].startswith("TimeoutError") and vet[11]["thoi_gian"] < 2
    assert all(v["dung"] for v in vet if v["id"] not in (10, 11, 14)) and not vet[14]["dung"] and vet[8]["dung"]
    print("OK")
