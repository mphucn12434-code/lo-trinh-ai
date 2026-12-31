import ast

AN_TOAN = {"len", "sum", "round", "min", "max", "sorted", "str", "int", "float", "range", "final_answer"}


def kiem_ma(ma, ten_cho_phep):
    try:
        cay = ast.parse(ma)
    except SyntaxError as e:
        return False, f"lỗi cú pháp: {e.msg}"
    cho_phep = set(ten_cho_phep) | AN_TOAN
    for nut in ast.walk(cay):
        if isinstance(nut, (ast.Import, ast.ImportFrom)):
            return False, "cấm import"
        if isinstance(nut, ast.Attribute) and nut.attr.startswith("_"):
            return False, f"cấm thuộc tính {nut.attr}"
        if isinstance(nut, ast.Call):
            if isinstance(nut.func, ast.Name) and nut.func.id not in cho_phep:
                return False, f"hàm không được phép: {nut.func.id}"
            if isinstance(nut.func, ast.Attribute) and nut.func.attr in ("eval", "exec", "system", "open"):
                return False, f"cấm gọi {nut.func.attr}"
    return True, "ok"


def chay_ma(ma, cong_cu):
    ok, ly_do = kiem_ma(ma, cong_cu)
    if not ok:
        return {"loi": ly_do}
    kq = {}
    ns = {"__builtins__": {k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k) for k in AN_TOAN - {"final_answer"}}, **cong_cu, "final_answer": lambda x: kq.setdefault("ket_qua", x)}
    exec(compile(ma, "<agent>", "exec"), ns)
    return kq


if __name__ == "__main__":
    cong_cu = {"tra_thoi_khoa_bieu": lambda ma_lop, ngay: [{"mon": "Giải tích 1", "gio": "07:00"}, {"mon": "Vật lý 1", "gio": "09:00"}],
               "khoang_cach_phong": lambda phong: 250}
    tot = 'mon = tra_thoi_khoa_bieu("71CSQT", "2027-01-05")\nsang = [m["mon"] for m in mon if m["gio"] < "08:00"]\nfinal_answer(", ".join(sang) + f" cách cổng {khoang_cach_phong(\'H1-301\')} m")'
    assert chay_ma(tot, cong_cu) == {"ket_qua": "Giải tích 1 cách cổng 250 m"}
    assert chay_ma("import os\nfinal_answer(os.listdir('.'))", cong_cu)["loi"] == "cấm import"
    assert "không được phép" in chay_ma("final_answer(open('x').read())", cong_cu)["loi"]
    assert "cấm thuộc tính" in chay_ma("final_answer(().__class__)", cong_cu)["loi"]
    print("OK")
