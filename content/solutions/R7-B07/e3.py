from typing import NamedTuple


class PhuongAn(NamedTuple):
    ten: str
    acc: float      # độ chính xác, càng cao càng tốt
    p95: float      # ms, càng thấp càng tốt
    mb: float       # bộ nhớ, càng thấp càng tốt


def troi(a, b):
    """a trội b: không kém ở mặt nào và hơn ở ít nhất một mặt."""
    va, vb = (a.acc, -a.p95, -a.mb), (b.acc, -b.p95, -b.mb)
    return all(x >= y for x, y in zip(va, vb)) and va != vb


def pareto(ds):
    return [p for p in ds if not any(troi(q, p) for q in ds)]


def chon(ds, dat, diem):
    ung_vien = pareto([p for p in ds if dat(p)])
    return max(ung_vien, key=diem) if ung_vien else None


# Số liệu minh hoạ, không phải kết quả đo
DS = [PhuongAn("gốc float32", 0.920, 80, 400), PhuongAn("float16", 0.919, 45, 200),
      PhuongAn("int8", 0.912, 30, 100), PhuongAn("cắt tỉa hỏng", 0.880, 35, 150),
      PhuongAn("trò chưng cất", 0.900, 12, 40), PhuongAn("trò int8", 0.860, 7, 12)]

if __name__ == "__main__":
    dat = lambda p: p.p95 <= 50 and p.acc >= 0.89
    print("Pareto của mọi phương án:", [p.ten for p in pareto(DS)])
    print("qua ràng buộc p95 ≤ 50 ms, độ chính xác ≥ 0,89:", [p.ten for p in DS if dat(p)])
    a = chon(DS, dat, lambda p: p.acc)
    b = chon(DS, dat, lambda p: p.acc - 0.001 * p.p95)
    print("chỉ chấm độ chính xác:", a.ten); print("trừ 0,001 điểm mỗi ms:", b.ten)
    assert "cắt tỉa hỏng" not in [p.ten for p in pareto(DS)]
    assert (a.ten, b.ten) == ("float16", "trò chưng cất")
    assert chon(DS, lambda p: p.p95 < 1, lambda p: p.acc) is None
    print("OK")
