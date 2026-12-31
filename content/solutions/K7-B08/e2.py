import inspect
import json

KIEU = {int: "integer", float: "number", str: "string", bool: "boolean"}


def mo_ta_cong_cu(ham):
    sig = inspect.signature(ham); props, required = {}, []
    for ten, p in sig.parameters.items():
        props[ten] = {"type": KIEU[p.annotation]}
        if p.default is inspect.Parameter.empty:
            required.append(ten)
        else:
            props[ten]["default"] = p.default
    return {"name": ham.__name__, "description": (ham.__doc__ or "").strip(), "parameters": {"type": "object", "properties": props, "required": required}}


def may_tinh(bieu_thuc: str) -> float:
    """Tính giá trị một biểu thức số học gồm + - * / và ngoặc."""
    return float(eval(bieu_thuc, {"__builtins__": {}}, {}))


def tra_thoi_khoa_bieu(ma_lop: str, ngay: str, chi_tiet: bool = False) -> list:
    """Trả về các môn học của một lớp trong một ngày dạng yyyy-mm-dd."""
    return [{"mon": "Giải tích 1", "gio": "07:00", "phong": "H1-301"}] if ma_lop == "71CSQT" else []


def doi_don_vi(gia_tri: float, tu: str, sang: str, lam_tron: int = 2) -> float:
    """Đổi độ dài giữa m, km, cm."""
    he_so = {"m": 1.0, "km": 1000.0, "cm": 0.01}; return round(gia_tri * he_so[tu] / he_so[sang], lam_tron)


if __name__ == "__main__":
    s = [mo_ta_cong_cu(f) for f in (may_tinh, tra_thoi_khoa_bieu, doi_don_vi)]
    assert s[0]["parameters"]["properties"]["bieu_thuc"]["type"] == "string" and s[0]["parameters"]["required"] == ["bieu_thuc"]
    assert s[1]["parameters"]["properties"]["chi_tiet"] == {"type": "boolean", "default": False} and s[1]["parameters"]["required"] == ["ma_lop", "ngay"]
    assert s[2]["parameters"]["properties"]["gia_tri"]["type"] == "number" and s[2]["parameters"]["properties"]["lam_tron"]["type"] == "integer"
    assert s[1]["description"].startswith("Trả về các môn học")
    print(json.dumps(s[2], ensure_ascii=False)); print("OK")
