import cProfile
import io
import pstats
import random
import time
from collections import Counter


def tim_trung_cham(ds):
    kq = []
    for i, x in enumerate(ds):
        if x in kq:
            continue
        for y in ds[i + 1:]:
            if x == y:
                kq.append(x)
                break
    return sorted(kq)


def tim_trung_nhanh(ds):
    return sorted(x for x, n in Counter(ds).items() if n >= 2)


def do(ham, ds):
    t = time.perf_counter(); kq = ham(ds); return kq, time.perf_counter() - t


if __name__ == "__main__":
    for ca in ([], [1, 1, 1], [1, 2, 3], [3, 1, 3, 2, 1, 5]):
        assert tim_trung_cham(ca) == tim_trung_nhanh(ca), ca
    random.seed(7)
    lon = [random.randint(1, 3000) for _ in range(20000)]
    kq1, t1 = do(tim_trung_cham, lon)
    kq2, t2 = do(tim_trung_nhanh, lon)
    assert kq1 == kq2 and len(kq1) > 0
    assert t1 / max(t2, 1e-9) >= 10, (t1, t2)
    # cProfile: cột cumtime cho biết hàm nào chiếm thời gian; ở bản chậm phần lớn nằm trong tim_trung_cham.
    pr = cProfile.Profile(); pr.enable(); tim_trung_nhanh(lon); pr.disable()
    bo_dem = io.StringIO(); pstats.Stats(pr, stream=bo_dem).sort_stats("cumulative").print_stats(3)
    assert "tim_trung_nhanh" in bo_dem.getvalue()
    print(f"chậm {t1:.3f}s, nhanh {t2:.4f}s, gấp {t1 / max(t2, 1e-9):.0f} lần")
    print("OK")
