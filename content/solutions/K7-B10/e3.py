import ast
import signal
import time

AN_TOAN = {"len", "sum", "round", "str", "int", "final_answer"}


def kiem_ma(ma, cho_phep):
    cay = ast.parse(ma)
    for nut in ast.walk(cay):
        if isinstance(nut, (ast.Import, ast.ImportFrom)) or (isinstance(nut, ast.Attribute) and nut.attr.startswith("_")):
            raise ValueError("mã bị cấm")
        if isinstance(nut, ast.Call) and isinstance(nut.func, ast.Name) and nut.func.id not in cho_phep | AN_TOAN:
            raise ValueError(f"hàm không được phép: {nut.func.id}")


def chay_co_timeout(ma, cong_cu, giay=1):
    kiem_ma(ma, set(cong_cu)); kq = {}
    ns = {"__builtins__": {"len": len, "sum": sum, "round": round, "str": str, "int": int}, **cong_cu, "final_answer": lambda x: kq.setdefault("ket_qua", x)}

    def het_gio(signum, frame):
        raise TimeoutError("quá thời gian")
    cu = signal.signal(signal.SIGALRM, het_gio); signal.alarm(giay)
    try:
        exec(compile(ma, "<agent>", "exec"), ns)
    finally:
        signal.alarm(0); signal.signal(signal.SIGALRM, cu)
    return kq.get("ket_qua")


def chay_agent(llm, cong_cu, max_buoc=4):
    vet = []
    for b in range(1, max_buoc + 1):
        ma = llm(vet); t = time.perf_counter()
        try:
            kq = chay_co_timeout(ma, cong_cu); vet.append({"buoc": b, "ma": ma, "ket_qua": kq, "thoi_gian": time.perf_counter() - t})
            if kq is not None:
                return kq, vet
        except Exception as e:
            vet.append({"buoc": b, "ma": ma, "loi": f"{type(e).__name__}: {e}", "thoi_gian": time.perf_counter() - t})
    return None, vet


def llm_gia(vet):
    if not vet:
        return 'final_answer(khoang_cach_phong(301))'            # sai kiểu: công cụ cần chuỗi
    return 'final_answer(khoang_cach_phong("H1-301"))'


if __name__ == "__main__":
    cong_cu = {"khoang_cach_phong": lambda phong: {"H1-301": 250}[phong.upper()]}
    kq, vet = chay_agent(llm_gia, cong_cu)
    assert kq == 250 and len(vet) == 2 and "loi" in vet[0] and vet[1]["ket_qua"] == 250, vet
    t = time.perf_counter(); kq2, vet2 = chay_agent(lambda v: "while True:\n    pass", cong_cu, max_buoc=1)
    assert kq2 is None and "TimeoutError" in vet2[0]["loi"] and time.perf_counter() - t < 3
    print([{k: v for k, v in b.items() if k != "ma"} for b in vet]); print("OK")
