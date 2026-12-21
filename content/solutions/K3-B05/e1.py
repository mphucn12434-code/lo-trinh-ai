from collections import Counter
from itertools import product

HUONG = [(1, 0), (-1, 0), (0, 1), (0, -1)]

if __name__ == "__main__":
    binh_phuong = []
    for buoc in product(HUONG, repeat=2):
        x = sum(b[0] for b in buoc)
        y = sum(b[1] for b in buoc)
        binh_phuong.append(x * x + y * y)
    dem = Counter(binh_phuong)
    print(dict(dem))
    assert dem == {0: 4, 4: 4, 2: 8}            # khoảng cách 0, 2 và căn 2
    assert sum(binh_phuong) / len(binh_phuong) == 2
    for n in (1, 3, 4):                           # tổng quát: trung bình bình phương khoảng cách bằng n
        tong = [sum(b[0] for b in d) ** 2 + sum(b[1] for b in d) ** 2 for d in product(HUONG, repeat=n)]
        assert sum(tong) / len(tong) == n
    print("OK")
