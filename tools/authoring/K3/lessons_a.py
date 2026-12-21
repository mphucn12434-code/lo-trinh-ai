from common import lesson, ex, fr, src

OCW = "https://ocw.mit.edu/courses/6-0002-introduction-to-computational-thinking-and-data-science-fall-2016/"
PROVIDER = "MIT OpenCourseWare, 6.0002 Introduction to Computational Thinking and Data Science (Fall 2016)"
FILES = OCW + "pages/lecture-slides-and-files/"
PSETS = OCW + "pages/assignments/"
PSET_NOTE = "Trang Assignments ghi nguồn không cung cấp lời giải cho các problem set. Việc ghép problem set với bài này dựa trên chủ đề ở tên problem set, vì trang Calendar của khoá không mở được ngày 21/12/2026."


def lec(n, slug, title, part, yt, extra=""):
    return src(f"6.0002 Lecture {n}: {title}", PROVIDER, OCW + f"resources/{slug}/",
               part, "Mở ngày 21/12/2026: trang có video bài giảng. Slide (PDF) và file mã của bài nằm ở trang Lecture Slides and Files của khoá. " + extra,
               youtube_id=yt)


LESSONS = [
lesson("K3", 1, "Bài toán tối ưu: knapsack và thuật toán tham lam", 4,
    "Phát biểu được một bài toán tối ưu có ràng buộc và giải gần đúng bằng thuật toán tham lam.",
    ["Nhận ra hàm mục tiêu và ràng buộc trong một bài toán tối ưu",
     "Phát biểu bài toán 0/1 knapsack",
     "Cài thuật toán tham lam với tiêu chí sắp xếp truyền vào dưới dạng hàm",
     "Chỉ ra ví dụ tham lam không cho lời giải tối ưu",
     "Giải vét cạn và nêu vì sao số trường hợp là 2ⁿ"],
    lec(1, "lecture-1-introduction-and-optimization-problems", "Introduction and Optimization Problems",
        "Toàn bộ video Lecture 1; đọc slide Lecture 1 và chạy file mã trong Additional Files for Lecture 1 (ZIP gồm 1 file .txt và 1 file .py).", "C1lhuz6pZC0"),
    [fr("Python Docs: itertools", "https://docs.python.org/3/library/itertools.html",
        "Phần mô tả combinations và product trong bảng Combinatoric iterators",
        "Công cụ sinh mọi tổ hợp, dùng để viết lời giải vét cạn ngắn gọn.")],
    [("Problem Set 1: Space Cows Transportation", PSETS, "Phần dùng thuật toán tham lam. " + PSET_NOTE),
     ("Lecture Slides and Files", FILES, "Dòng SES 1: slide và Additional Files for Lecture 1; chạy lại ví dụ trong file .py")],
    [
    ex("nhan_biet", "tinh_toan",
       "Đội có 24 giờ cho một hackathon và 5 tính năng có thể làm, mỗi tính năng có điểm và số giờ: dang-nhap (30 điểm, 6 giờ), ban-do (60, 10), chatbot (70, 14), bieu-do (40, 5), xuat-pdf (15, 3). Làm bằng tay: (a) tính điểm trên mỗi giờ của từng tính năng; (b) chọn theo tham lam với tiêu chí điểm trên giờ giảm dần, hoà thì lấy theo thứ tự liệt kê; (c) chọn theo tham lam với tiêu chí điểm giảm dần. Ghi tổng điểm và tổng giờ của mỗi cách.",
       "Tham lam: xét lần lượt theo thứ tự đã sắp; món nào còn vừa số giờ còn lại thì lấy, không vừa thì bỏ qua và xét tiếp.",
       "Bước 1: điểm trên giờ lần lượt là 5; 6; 5; 8; 5. Bước 2: theo điểm trên giờ: bieu-do (còn 19 giờ), ban-do (còn 9), dang-nhap (còn 3), chatbot không vừa, xuat-pdf (còn 0). Tổng 145 điểm, 24 giờ. Bước 3: theo điểm: chatbot (còn 10 giờ), ban-do (còn 0), các món sau không vừa. Tổng 130 điểm, 24 giờ. Bước 4: hai tiêu chí cho hai kết quả khác nhau; tham lam không bảo đảm tối ưu, nên phải so với vét cạn. File lời giải vét cạn cả 32 tập con và xác nhận 145 là tối đa cho bộ số này.",
       "Đúng 5 tỉ số (2 điểm). Đúng danh sách và tổng của tiêu chí điểm trên giờ (4 điểm). Đúng danh sách và tổng của tiêu chí điểm (3 điểm). Nêu được tham lam không bảo đảm tối ưu (1 điểm).",
       r'''from itertools import combinations

ITEMS = [("dang-nhap", 30, 6), ("ban-do", 60, 10), ("chatbot", 70, 14), ("bieu-do", 40, 5), ("xuat-pdf", 15, 3)]
CAP = 24


def tham_lam(items, cap, key):
    chon, diem, gio = [], 0, 0
    for ten, d, g in sorted(items, key=key, reverse=True):   # sorted ổn định: hoà thì giữ thứ tự liệt kê
        if gio + g <= cap:
            chon.append(ten); diem += d; gio += g
    return chon, diem, gio


def vet_can(items, cap):
    tot = (0, ())
    for r in range(len(items) + 1):
        for tap in combinations(items, r):
            if sum(x[2] for x in tap) <= cap:
                tot = max(tot, (sum(x[1] for x in tap), tap))
    return tot[0]


if __name__ == "__main__":
    a = tham_lam(ITEMS, CAP, key=lambda x: x[1] / x[2])
    b = tham_lam(ITEMS, CAP, key=lambda x: x[1])
    print("điểm/giờ:", a)
    print("điểm    :", b)
    assert a == (["bieu-do", "ban-do", "dang-nhap", "xuat-pdf"], 145, 24)
    assert b == (["chatbot", "ban-do"], 130, 24)
    assert vet_can(ITEMS, CAP) == 145
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm greedy(items, cap, key) cho bài toán chọn món với sức chứa cap. items là list các tuple (tên, giá trị, khối lượng); key là hàm nhận một tuple và trả về số dùng để xếp hạng (lớn hơn thì xét trước). Hàm trả về (list tên đã chọn, tổng giá trị, tổng khối lượng). Dùng hàm với ba tiêu chí: giá trị lớn nhất, khối lượng nhỏ nhất, tỉ số giá trị trên khối lượng, trên bộ dữ liệu balo đi trại: lều (90, 7), đèn (40, 1), nước (60, 4), sách (10, 2), bếp (70, 5), với cap = 10.",
       "Muốn xét khối lượng nhỏ trước thì cho key trả về số đối của khối lượng. Không sửa list items gốc: dùng sorted.",
       "Bước 1: sắp items bằng sorted(items, key=key, reverse=True). Bước 2: duyệt lần lượt; nếu tổng khối lượng hiện tại cộng khối lượng món đang xét không vượt cap thì thêm món. Bước 3: trả về ba giá trị. Bước 4: theo giá trị: lều (7), bếp không vừa, nước không vừa, đèn (8), sách (10): 140. Bước 5: theo khối lượng nhỏ: đèn (1), sách (3), nước (7), bếp không vừa, lều không vừa: 110. Bước 6: theo tỉ số (đèn 40; nước 15; bếp 14; lều khoảng 12,9; sách 5): đèn (1), nước (5), bếp (10): 170. Ba tiêu chí cho ba kết quả; ở bộ số này tỉ số tốt nhất và file lời giải xác nhận 170 cũng là tối ưu.",
       "Hàm nhận key và không sửa items (3 điểm). Ba kết quả đúng: 140, 110, 170 (5 điểm). Có ca thử với cap = 0 và với list rỗng (2 điểm).",
       r'''from itertools import combinations


def greedy(items, cap, key):
    """items: list (tên, giá trị, khối lượng). Trả về (tên đã chọn, tổng giá trị, tổng khối lượng)."""
    chon, gia_tri, nang = [], 0, 0
    for ten, v, w in sorted(items, key=key, reverse=True):
        if nang + w <= cap:
            chon.append(ten)
            gia_tri += v
            nang += w
    return chon, gia_tri, nang


BALO = [("lều", 90, 7), ("đèn", 40, 1), ("nước", 60, 4), ("sách", 10, 2), ("bếp", 70, 5)]

if __name__ == "__main__":
    theo_gia_tri = greedy(BALO, 10, key=lambda x: x[1])
    theo_nhe = greedy(BALO, 10, key=lambda x: -x[2])
    theo_ti_so = greedy(BALO, 10, key=lambda x: x[1] / x[2])
    print(theo_gia_tri, theo_nhe, theo_ti_so, sep="\n")
    assert theo_gia_tri == (["lều", "đèn", "sách"], 140, 10)
    assert theo_nhe == (["đèn", "sách", "nước"], 110, 7)
    assert theo_ti_so == (["đèn", "nước", "bếp"], 170, 10)
    assert greedy(BALO, 0, key=lambda x: x[1]) == ([], 0, 0)
    assert greedy([], 10, key=lambda x: x[1]) == ([], 0, 0)
    toi_uu = max(sum(x[1] for x in tap) for r in range(6) for tap in combinations(BALO, r) if sum(x[2] for x in tap) <= 10)
    assert toi_uu == 170
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cho sức chứa 10 và ba món A (giá trị 66, khối lượng 6), B (50, 5), C (50, 5). (a) Tham lam theo tỉ số giá trị trên khối lượng chọn gì? (b) Viết hàm vét cạn brute_force(items, cap) thử mọi tập con để tìm lời giải tối ưu. (c) Với n món có bao nhiêu tập con phải thử? Đo số tập con cho n = 5, 10, 20 và ước lượng thời gian cho n = 40 nếu máy thử được 1 triệu tập con mỗi giây.",
       "Mỗi món có hai khả năng: lấy hoặc không. Dùng itertools.combinations với mọi kích thước r từ 0 tới n, hoặc duyệt các số từ 0 tới 2ⁿ − 1 và đọc từng bit.",
       "Bước 1: tỉ số của A là 11, của B và C là 10. Tham lam lấy A (còn 4), B và C không vừa: tổng 66. Bước 2: vét cạn: duyệt mọi tập con, bỏ tập quá sức chứa, giữ tập có giá trị lớn nhất; kết quả là B và C, tổng 100. Tham lam kém tối ưu 34 điểm. Bước 3: mỗi món nhân đôi số tập con, nên có 2ⁿ tập: 32; 1 024; 1 048 576. Bước 4: n = 40 có 2⁴⁰, khoảng 1,1 nghìn tỉ tập con; với 1 triệu tập mỗi giây cần khoảng 1,1 triệu giây, tức hơn 12 ngày. Vét cạn chỉ dùng được cho n nhỏ; đó là lý do cần tham lam (nhanh, không bảo đảm tối ưu) và quy hoạch động ở bài sau.",
       "Chỉ ra tham lam được 66 còn tối ưu là 100 (3 điểm). Hàm vét cạn đúng trên ít nhất hai bộ dữ liệu (4 điểm). Đếm đúng 2ⁿ và ước lượng đúng cỡ thời gian cho n = 40 (3 điểm).",
       r'''from itertools import combinations


def brute_force(items, cap):
    """Thử mọi tập con. Trả về (tổng giá trị lớn nhất, tuple tên đã chọn, số tập con đã thử)."""
    tot, chon, dem = 0, (), 0
    for r in range(len(items) + 1):
        for tap in combinations(items, r):
            dem += 1
            if sum(w for _, _, w in tap) <= cap:
                gia_tri = sum(v for _, v, _ in tap)
                if gia_tri > tot:
                    tot, chon = gia_tri, tuple(t for t, _, _ in tap)
    return tot, chon, dem


def tham_lam_ti_so(items, cap):
    tong, nang = 0, 0
    for _, v, w in sorted(items, key=lambda x: x[1] / x[2], reverse=True):
        if nang + w <= cap:
            tong += v
            nang += w
    return tong


if __name__ == "__main__":
    ba_mon = [("A", 66, 6), ("B", 50, 5), ("C", 50, 5)]
    assert tham_lam_ti_so(ba_mon, 10) == 66
    assert brute_force(ba_mon, 10)[:2] == (100, ("B", "C"))
    for n in (5, 10, 20):
        mon = [(str(i), i + 1, 1) for i in range(n)]
        assert brute_force(mon, 0)[2] == 2 ** n          # cap = 0 để vòng lặp chỉ còn việc đếm
    giay = 2 ** 40 / 1_000_000
    print(f"n = 40: {2 ** 40:,} tập con, khoảng {giay / 86400:.1f} ngày")
    assert 12 < giay / 86400 < 13
    print("OK")
'''),
    ],
    ["Trong bài toán chọn tính năng cho hackathon, đâu là hàm mục tiêu, đâu là ràng buộc?",
     "Vì sao thuật toán tham lam chạy nhanh hơn vét cạn rất nhiều?",
     "Thêm một món vào danh sách thì số tập con phải thử của vét cạn thay đổi thế nào?"]),

lesson("K3", 2, "Quy hoạch động cho bài toán tối ưu", 4,
    "Giải được 0/1 knapsack tối ưu bằng cây quyết định có ghi nhớ và giải thích khi nào quy hoạch động dùng được.",
    ["Vẽ cây quyết định lấy hoặc không lấy cho 0/1 knapsack",
     "Nhận ra bài toán con lặp lại trong một lời giải đệ quy",
     "Thêm ghi nhớ bằng dict hoặc functools.lru_cache",
     "Nêu hai điều kiện: optimal substructure và overlapping subproblems",
     "So sánh số lời gọi của lời giải có và không có ghi nhớ"],
    lec(2, "lecture-2-optimization-problems", "Optimization Problems",
        "Toàn bộ video Lecture 2; đọc slide Lecture 2 và chạy file mã trong Additional Files for Lecture 2 (ZIP gồm 1 file .txt và 1 file .py).", "uK5yvoXnkSk"),
    [fr("Python Docs: functools", "https://docs.python.org/3/library/functools.html",
        "Phần mô tả @cache và @lru_cache",
        "Cách ghi nhớ kết quả của hàm bằng một dòng decorator thay cho dict tự quản lý.")],
    [("Problem Set 1: Space Cows Transportation", PSETS, "Phần so sánh lời giải tham lam với lời giải tối ưu. " + PSET_NOTE),
     ("Lecture Slides and Files", FILES, "Dòng SES 2: slide và Additional Files for Lecture 2")],
    [
    ex("nhan_biet", "code",
       "Hàm fib(n) đệ quy với fib(0) = 0, fib(1) = 1. (a) Đếm số lời gọi hàm khi tính fib(20) không ghi nhớ. (b) Thêm ghi nhớ bằng dict rồi đếm lại. (c) Giải thích vì sao hai con số chênh nhau lớn như vậy.",
       "Dùng một biến đếm toàn cục tăng mỗi lần vào hàm. Với ghi nhớ, mỗi giá trị n chỉ được tính thật một lần.",
       "Bước 1: bản không ghi nhớ: số lời gọi c(n) = 1 + c(n − 1) + c(n − 2) với c(0) = c(1) = 1, cho c(20) = 21 891. Bước 2: bản ghi nhớ: mỗi n từ 2 tới 20 được tính một lần và gây ra hai lời gọi con, cộng lời gọi đầu tiên: 1 + 2 × 19 = 39 lời gọi. Bước 3: cây đệ quy của fib lặp lại cùng một bài toán con rất nhiều lần (fib(18) được tính lại 2 lần, fib(17) 3 lần, fib(16) 5 lần, tiếp tục theo chính dãy Fibonacci). Ghi nhớ biến mỗi bài toán con thành một lần tính, nên số việc giảm từ cấp mũ xuống tuyến tính theo n.",
       "Đếm đúng 21 891 (3 điểm). Đếm đúng 39 (3 điểm). Giải thích bằng bài toán con lặp lại (4 điểm).",
       r'''dem = 0


def fib(n):
    global dem
    dem += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def fib_nho(n, nho):
    global dem
    dem += 1
    if n in nho:
        return nho[n]
    nho[n] = n if n < 2 else fib_nho(n - 1, nho) + fib_nho(n - 2, nho)
    return nho[n]


if __name__ == "__main__":
    dem = 0
    assert fib(20) == 6765
    khong_nho = dem
    dem = 0
    assert fib_nho(20, {}) == 6765
    co_nho = dem
    print("không ghi nhớ:", khong_nho, "| có ghi nhớ:", co_nho)
    assert khong_nho == 21891
    assert co_nho == 39
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm knapsack(items, cap) trả về tổng giá trị lớn nhất cho bài toán 0/1 knapsack, theo cây quyết định: với món thứ i, hoặc bỏ qua, hoặc lấy nếu còn đủ sức chứa. Dùng functools.lru_cache để ghi nhớ theo cặp (chỉ số món, sức chứa còn lại). items là list (giá trị, khối lượng) với khối lượng nguyên dương. Kiểm bằng cách so với vét cạn trên 200 bộ dữ liệu ngẫu nhiên nhỏ.",
       "Hàm con best(i, con_lai) trả về giá trị tốt nhất khi chỉ còn xét các món từ i trở đi. Điểm dừng: i bằng số món. Đặt hàm con bên trong knapsack để cache gắn với từng lần gọi.",
       "Bước 1: trong knapsack, định nghĩa best(i, con_lai) có @lru_cache(maxsize=None). Bước 2: nếu i == len(items) trả 0. Bước 3: phương án bỏ: best(i + 1, con_lai). Bước 4: nếu khối lượng món i không vượt con_lai thì phương án lấy là giá trị món i cộng best(i + 1, con_lai − khối lượng); trả về max của hai phương án. Bước 5: kết quả là best(0, cap). Bước 6: kiểm chứng độc lập: sinh ngẫu nhiên 200 bộ từ 1 tới 10 món, so với vét cạn bằng combinations; mọi bộ phải khớp. Với bộ balo của bài trước (cap 10) kết quả là 170.",
       "Đúng trên bộ balo (2 điểm). Khớp vét cạn trên 200 bộ ngẫu nhiên (5 điểm). Trạng thái ghi nhớ là (chỉ số, sức chứa còn lại), không phải cả danh sách đã chọn (3 điểm).",
       r'''import random
from functools import lru_cache
from itertools import combinations


def knapsack(items, cap):
    """items: list (giá trị, khối lượng). Trả về tổng giá trị lớn nhất với tổng khối lượng không vượt cap."""
    @lru_cache(maxsize=None)
    def best(i, con_lai):
        if i == len(items):
            return 0
        tot = best(i + 1, con_lai)                       # bỏ món i
        v, w = items[i]
        if w <= con_lai:
            tot = max(tot, v + best(i + 1, con_lai - w))  # lấy món i
        return tot
    return best(0, cap)


def vet_can(items, cap):
    return max(sum(v for v, _ in tap) for r in range(len(items) + 1) for tap in combinations(items, r)
               if sum(w for _, w in tap) <= cap)


if __name__ == "__main__":
    assert knapsack([(90, 7), (40, 1), (60, 4), (10, 2), (70, 5)], 10) == 170
    assert knapsack([], 5) == 0
    rng = random.Random(2027)
    for _ in range(200):
        items = [(rng.randint(1, 50), rng.randint(1, 12)) for _ in range(rng.randint(1, 10))]
        cap = rng.randint(0, 30)
        assert knapsack(items, cap) == vet_can(items, cap), (items, cap)
    print("khớp vét cạn trên 200 bộ ngẫu nhiên")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mở rộng lời giải ở bài trước để trả về cả danh sách món được chọn, và đếm số trạng thái (chỉ số, sức chứa còn lại) khác nhau đã tính. Chạy với 30 món có khối lượng từ 1 tới 9 và cap = 60. So số trạng thái với số tập con 2³⁰ của vét cạn, rồi giải thích vì sao quy hoạch động nhanh ở đây nhưng sẽ chậm lại nếu khối lượng là số thực tuỳ ý.",
       "Cho hàm con trả về cặp (giá trị, tuple chỉ số đã chọn). Số trạng thái tối đa là số món nhân với số giá trị khác nhau của sức chứa còn lại.",
       "Bước 1: best(i, con_lai) trả về (giá trị, tuple chỉ số). Khi so hai phương án, so theo phần giá trị. Bước 2: đếm trạng thái bằng best.cache_info().currsize sau khi chạy. Bước 3: với 30 món và cap 60, sức chứa còn lại chỉ nhận giá trị nguyên từ 0 tới 60, nên có nhiều nhất 31 × 61 = 1 891 trạng thái, so với 2³⁰ = 1 073 741 824 tập con. Bước 4: kiểm tra lời giải: tổng khối lượng các món được chọn không vượt cap và tổng giá trị bằng đúng giá trị tối ưu trả về. Bước 5: số trạng thái nhỏ vì nhiều tập con khác nhau dẫn tới cùng một cặp (chỉ số, sức chứa còn lại): đó là overlapping subproblems. Nếu khối lượng là số thực tuỳ ý, hầu như mỗi tập con cho một sức chứa còn lại khác nhau, số trạng thái tiến về 2ⁿ và ghi nhớ không còn tác dụng.",
       "Trả về đúng danh sách món, kiểm được tổng khối lượng và tổng giá trị (4 điểm). Số trạng thái không vượt 1 891 (2 điểm). Giải thích được vai trò của khối lượng nguyên, giới hạn nhỏ (4 điểm).",
       r'''import random
from functools import lru_cache


def knapsack_chi_tiet(items, cap):
    """Trả về (giá trị tối ưu, tuple chỉ số món được chọn, số trạng thái đã tính)."""
    @lru_cache(maxsize=None)
    def best(i, con_lai):
        if i == len(items):
            return 0, ()
        tot = best(i + 1, con_lai)
        v, w = items[i]
        if w <= con_lai:
            gia_tri, chon = best(i + 1, con_lai - w)
            if v + gia_tri > tot[0]:
                tot = (v + gia_tri, (i,) + chon)
        return tot
    gia_tri, chon = best(0, cap)
    return gia_tri, chon, best.cache_info().currsize


if __name__ == "__main__":
    rng = random.Random(7)
    items = [(rng.randint(10, 99), rng.randint(1, 9)) for _ in range(30)]
    gia_tri, chon, trang_thai = knapsack_chi_tiet(items, 60)
    assert sum(items[i][1] for i in chon) <= 60
    assert sum(items[i][0] for i in chon) == gia_tri
    assert trang_thai <= 31 * 61
    print(f"giá trị {gia_tri}, {len(chon)} món, {trang_thai} trạng thái so với {2 ** 30:,} tập con")
    assert knapsack_chi_tiet([(66, 6), (50, 5), (50, 5)], 10)[:2] == (100, (1, 2))
    print("OK")
'''),
    ],
    ["Trong cây quyết định của knapsack, mỗi nút cần nhớ những thông tin gì?",
     "Vì sao ghi nhớ không giúp gì nếu các bài toán con không lặp lại?",
     "Lời giải quy hoạch động cho ra đáp án tối ưu hay gần đúng?"]),

lesson("K3", 3, "Mô hình đồ thị: DFS và BFS", 4,
    "Biểu diễn được một bài toán thành đồ thị và tìm đường đi bằng DFS, BFS.",
    ["Biểu diễn đồ thị có hướng và vô hướng bằng adjacency list",
     "Cài DFS tìm một đường đi và tránh lặp vô hạn",
     "Cài BFS tìm đường đi ít cạnh nhất",
     "Phân biệt đường ít cạnh nhất với đường có tổng trọng số nhỏ nhất",
     "Mô hình hoá một bài toán thực tế thành nút và cạnh"],
    lec(3, "lecture-3-graph-theoretic-models", "Graph-theoretic Models",
        "Toàn bộ video Lecture 3; đọc slide Lecture 3 và chạy Code File for Lecture 3 (PY).", "V_TulH374hw"),
    [fr("Python Docs: collections", "https://docs.python.org/3/library/collections.html",
        "Mục deque objects",
        "Hàng đợi hai đầu có thao tác lấy ra ở đầu nhanh, cấu trúc dữ liệu đúng cho BFS.")],
    [("Problem Set 2: Fastest Way to Get Around MIT", PSETS, "Toàn bộ problem set. " + PSET_NOTE),
     ("Lecture Slides and Files", FILES, "Dòng SES 3: slide và Code File for Lecture 3")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Bản đồ khu học có các lối đi hai chiều: cong–thu-vien, cong–cang-tin, thu-vien–phong-lab, cang-tin–phong-lab, phong-lab–ky-tuc. (a) Viết adjacency list dạng dict của Python. (b) Mỗi nút có bậc bao nhiêu? (c) Tổng bậc của mọi nút bằng bao nhiêu, và liên hệ thế nào với số cạnh? (d) Nếu lối cang-tin–phong-lab thành một chiều từ cang-tin tới phong-lab, dict thay đổi ra sao?",
       "Với đồ thị vô hướng, mỗi cạnh xuất hiện trong danh sách kề của cả hai đầu mút.",
       "Bước 1: dict: cong: [thu-vien, cang-tin]; thu-vien: [cong, phong-lab]; cang-tin: [cong, phong-lab]; phong-lab: [thu-vien, cang-tin, ky-tuc]; ky-tuc: [phong-lab]. Bước 2: bậc lần lượt là 2, 2, 2, 3, 1. Bước 3: tổng bậc là 10, bằng hai lần số cạnh (5 cạnh), vì mỗi cạnh được đếm ở hai đầu. Bước 4: khi cạnh thành một chiều, bỏ cang-tin khỏi danh sách kề của phong-lab và giữ phong-lab trong danh sách kề của cang-tin; đồ thị thành có hướng ở cạnh đó. File lời giải dựng dict từ danh sách cạnh và kiểm ba con số trên.",
       "Dict đúng và đối xứng (4 điểm). Đúng bậc từng nút (2 điểm). Nêu được tổng bậc bằng hai lần số cạnh (2 điểm). Sửa đúng cho cạnh một chiều (2 điểm).",
       r'''CANH = [("cong", "thu-vien"), ("cong", "cang-tin"), ("thu-vien", "phong-lab"),
        ("cang-tin", "phong-lab"), ("phong-lab", "ky-tuc")]


def do_thi_vo_huong(canh):
    ke = {}
    for a, b in canh:
        ke.setdefault(a, []).append(b)
        ke.setdefault(b, []).append(a)
    return ke


if __name__ == "__main__":
    ke = do_thi_vo_huong(CANH)
    bac = {nut: len(ds) for nut, ds in ke.items()}
    print(ke)
    assert bac == {"cong": 2, "thu-vien": 2, "cang-tin": 2, "phong-lab": 3, "ky-tuc": 1}
    assert sum(bac.values()) == 2 * len(CANH) == 10
    assert all(a in ke[b] for a in ke for b in ke[a])        # đối xứng
    ke["phong-lab"].remove("cang-tin")                        # cạnh thành một chiều cang-tin -> phong-lab
    assert "phong-lab" in ke["cang-tin"] and "cang-tin" not in ke["phong-lab"]
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm bfs(ke, dau, cuoi) trả về một đường đi ít cạnh nhất từ dau tới cuoi dưới dạng list các nút, hoặc None nếu không có đường. ke là adjacency list dạng dict. Dùng collections.deque làm hàng đợi. Thử trên bản đồ khu học ở bài trước và trên một đồ thị có nút bị cô lập.",
       "Mỗi phần tử trong hàng đợi là một đường đi (list nút). Lấy đường ở đầu hàng đợi, mở rộng thêm một nút kề chưa thăm rồi đưa vào cuối hàng đợi. Đường đầu tiên chạm cuoi là đường ít cạnh nhất.",
       "Bước 1: nếu dau == cuoi trả [dau]. Bước 2: hàng đợi ban đầu chứa [dau]; tập da_tham chứa dau. Bước 3: lặp khi hàng đợi còn phần tử: popleft một đường, xét từng nút kề của nút cuối đường; nút nào chưa thăm thì đánh dấu, tạo đường mới; nếu nút đó là cuoi thì trả về ngay. Bước 4: hết hàng đợi mà chưa tới thì trả None. Bước 5: từ cong tới ky-tuc có hai đường cùng 3 cạnh (qua thu-vien hoặc qua cang-tin); BFS trả về đường qua thu-vien vì nút đó đứng trước trong danh sách kề. Vì BFS mở rộng theo từng lớp cách dau 1, 2, 3 cạnh, đường đầu tiên tới đích không thể dài hơn đường nào khác.",
       "Trả đúng đường 4 nút từ cong tới ky-tuc (3 điểm). Trả None khi không có đường, và [dau] khi hai đầu trùng nhau (3 điểm). Không lặp vô hạn trên đồ thị có chu trình (2 điểm). Giải thích được vì sao kết quả là ít cạnh nhất (2 điểm).",
       r'''from collections import deque


def bfs(ke, dau, cuoi):
    """Đường đi ít cạnh nhất từ dau tới cuoi, hoặc None."""
    if dau == cuoi:
        return [dau]
    hang_doi = deque([[dau]])
    da_tham = {dau}
    while hang_doi:
        duong = hang_doi.popleft()
        for nut in ke.get(duong[-1], []):
            if nut in da_tham:
                continue
            if nut == cuoi:
                return duong + [nut]
            da_tham.add(nut)
            hang_doi.append(duong + [nut])
    return None


KE = {"cong": ["thu-vien", "cang-tin"], "thu-vien": ["cong", "phong-lab"], "cang-tin": ["cong", "phong-lab"],
      "phong-lab": ["thu-vien", "cang-tin", "ky-tuc"], "ky-tuc": ["phong-lab"], "nha-xe": []}

if __name__ == "__main__":
    duong = bfs(KE, "cong", "ky-tuc")
    print(" -> ".join(duong))
    assert duong == ["cong", "thu-vien", "phong-lab", "ky-tuc"]
    assert bfs(KE, "cong", "nha-xe") is None
    assert bfs(KE, "cong", "cong") == ["cong"]
    assert bfs(KE, "ky-tuc", "cong")[0] == "ky-tuc" and len(bfs(KE, "ky-tuc", "cong")) == 4
    print("OK")
'''),
    ex("mo_rong", "code",
       "Thêm thời gian đi bộ (phút) cho từng lối: cong–thu-vien 2, thu-vien–phong-lab 9, cong–cang-tin 4, cang-tin–san 1, san–phong-lab 2, phong-lab–ky-tuc 3. (a) Viết hàm dfs_ngan_nhat(ke, dau, cuoi) duyệt theo chiều sâu mọi đường không lặp nút và trả về đường có tổng phút nhỏ nhất. (b) So với đường ít cạnh nhất từ cong tới ky-tuc. (c) Giải thích vì sao BFS thường không trả lời được câu hỏi đường nhanh nhất khi cạnh có trọng số.",
       "Trong DFS, truyền theo đường đang đi và tổng phút hiện tại. Cắt nhánh khi tổng phút đã không nhỏ hơn lời giải tốt nhất đang có.",
       "Bước 1: biểu diễn ke dạng dict lồng: ke[a][b] = số phút. Bước 2: hàm đệ quy đi(nut, duong, tong): nếu nut là cuoi thì cập nhật lời giải tốt nhất; ngược lại thử từng nút kề chưa có trong duong, bỏ qua nếu tong cộng trọng số đã không nhỏ hơn lời giải tốt nhất. Bước 3: đường ít cạnh nhất là cong, thu-vien, phong-lab, ky-tuc: 3 cạnh, 2 + 9 + 3 = 14 phút. Bước 4: đường ít phút nhất là cong, cang-tin, san, phong-lab, ky-tuc: 4 cạnh, 4 + 1 + 2 + 3 = 10 phút. Bước 5: BFS coi mọi cạnh dài như nhau nên dừng ở đường ít cạnh; khi cạnh có trọng số khác nhau, đường nhiều cạnh hơn vẫn có thể ngắn hơn. Cần duyệt có so tổng trọng số như DFS ở đây, hoặc thuật toán Dijkstra ở mục đọc thêm của khoá.",
       "DFS trả đúng đường 10 phút (4 điểm). Không lặp vô hạn và có cắt nhánh (2 điểm). Chỉ ra hai đường khác nhau kèm tổng phút (2 điểm). Giải thích đúng giới hạn của BFS (2 điểm).",
       r'''def dfs_ngan_nhat(ke, dau, cuoi):
    """Duyệt theo chiều sâu mọi đường không lặp nút; trả về (tổng trọng số nhỏ nhất, đường)."""
    tot = [float("inf"), None]

    def di(nut, duong, tong):
        if nut == cuoi:
            if tong < tot[0]:
                tot[0], tot[1] = tong, duong
            return
        for ke_tiep, phut in ke[nut].items():
            if ke_tiep not in duong and tong + phut < tot[0]:   # tránh chu trình và cắt nhánh
                di(ke_tiep, duong + [ke_tiep], tong + phut)

    di(dau, [dau], 0)
    return tot[0], tot[1]


def tao_do_thi(canh):
    ke = {}
    for a, b, phut in canh:
        ke.setdefault(a, {})[b] = phut
        ke.setdefault(b, {})[a] = phut
    return ke


CANH = [("cong", "thu-vien", 2), ("thu-vien", "phong-lab", 9), ("cong", "cang-tin", 4),
        ("cang-tin", "san", 1), ("san", "phong-lab", 2), ("phong-lab", "ky-tuc", 3)]

if __name__ == "__main__":
    ke = tao_do_thi(CANH)
    phut, duong = dfs_ngan_nhat(ke, "cong", "ky-tuc")
    print(phut, "phút:", " -> ".join(duong))
    assert (phut, duong) == (10, ["cong", "cang-tin", "san", "phong-lab", "ky-tuc"])
    it_canh = ["cong", "thu-vien", "phong-lab", "ky-tuc"]
    assert sum(ke[a][b] for a, b in zip(it_canh, it_canh[1:])) == 14
    assert dfs_ngan_nhat(ke, "cong", "cong") == (0, ["cong"])
    print("OK")
'''),
    ],
    ["Hai bạn là bạn chung nhóm chat: đó là cạnh có hướng hay vô hướng?",
     "Điều gì xảy ra nếu DFS không ghi nhớ các nút đã đi qua trên đường hiện tại?",
     "Vì sao BFS cần hàng đợi còn DFS dùng được đệ quy?"]),

lesson("K3", 4, "Tư duy ngẫu nhiên: xác suất và mô phỏng", 4,
    "Tính được xác suất của sự kiện đơn giản bằng công thức và kiểm lại bằng mô phỏng với module random.",
    ["Tính xác suất bằng cách đếm kết quả thuận lợi trên tổng số kết quả",
     "Dùng quy tắc nhân cho các sự kiện độc lập",
     "Tính xác suất ít nhất một lần qua phần bù",
     "Viết mô phỏng với random và cố định seed để lặp lại được",
     "So kết quả mô phỏng với giá trị lý thuyết"],
    lec(4, "lecture-4-stochastic-thinking", "Stochastic Thinking",
        "Toàn bộ video Lecture 4; đọc slide Lecture 4 và chạy Code File for Lecture 4 (PY).", "-1BnXEwHUok"),
    [fr("Python Docs: random", "https://docs.python.org/3/library/random.html",
        "Các mục Bookkeeping functions, Functions for integers, Functions for sequences và Notes on Reproducibility",
        "Các hàm seed, randint, choice, sample và điều kiện để một mô phỏng chạy lại ra đúng kết quả cũ.")],
    [("Lecture Slides and Files", FILES, "Dòng SES 4: slide và Code File for Lecture 4; chạy lại các mô phỏng trong file"),
     ("Problem Set 3: Robot Simulation", PSETS, "Đọc đề để chuẩn bị; problem set dùng kiến thức của bài 4 đến bài 6. " + PSET_NOTE)],
    [
    ex("nhan_biet", "tinh_toan",
       "Tung xúc xắc cân đối 6 mặt. Tính: (a) xác suất tổng hai xúc xắc bằng 7; (b) xác suất không ra mặt 6 nào trong 4 lần tung; (c) xác suất ra ít nhất một mặt 6 trong 4 lần tung. Viết kết quả dạng phân số và dạng thập phân 4 chữ số.",
       "Câu a: liệt kê các cặp có tổng 7 trong 36 cặp. Câu c là phần bù của câu b.",
       "Bước 1: có 6 cặp tổng 7 là (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) trên 36 cặp đồng khả năng: 6/36 = 1/6, khoảng 0,1667. Bước 2: một lần không ra 6 có xác suất 5/6; bốn lần độc lập: (5/6)⁴ = 625/1296, khoảng 0,4823. Bước 3: ít nhất một mặt 6 là phần bù: 1 − 625/1296 = 671/1296, khoảng 0,5177. Kiểm tra độc lập: file lời giải liệt kê toàn bộ 36 cặp và 1296 dãy 4 lần tung rồi đếm trực tiếp.",
       "Câu a đúng (3 điểm). Câu b đúng (3 điểm). Câu c đúng và dùng phần bù (3 điểm). Có cả phân số tối giản và số thập phân (1 điểm).",
       r'''from fractions import Fraction
from itertools import product

MAT = range(1, 7)

if __name__ == "__main__":
    cap = list(product(MAT, repeat=2))
    a = Fraction(sum(1 for x, y in cap if x + y == 7), len(cap))
    bon = list(product(MAT, repeat=4))
    b = Fraction(sum(1 for day in bon if 6 not in day), len(bon))
    c = Fraction(sum(1 for day in bon if 6 in day), len(bon))
    print(a, b, c, round(float(a), 4), round(float(b), 4), round(float(c), 4))
    assert a == Fraction(1, 6)
    assert b == Fraction(625, 1296) == Fraction(5, 6) ** 4
    assert c == Fraction(671, 1296) == 1 - b
    assert (round(float(a), 4), round(float(b), 4), round(float(c), 4)) == (0.1667, 0.4823, 0.5177)
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm mo_phong_trung_sinh_nhat(so_nguoi, so_lan, rng) ước lượng xác suất trong một nhóm có ít nhất hai người trùng ngày sinh (365 ngày, đồng khả năng). Chạy cho nhóm 23 người với 20 000 lần thử và seed cố định. So với giá trị chính xác tính bằng công thức phần bù.",
       "Một lần thử: sinh so_nguoi số ngẫu nhiên từ 1 tới 365, có trùng khi số phần tử của set nhỏ hơn so_nguoi. Giá trị chính xác: 1 trừ tích của (365 − k)/365 với k từ 0 tới so_nguoi − 1.",
       "Bước 1: hàm mô phỏng lặp so_lan lần, đếm số lần có trùng, trả về tỉ lệ. Bước 2: giá trị chính xác cho 23 người là 1 − (365/365)(364/365)…(343/365), khoảng 0,5073. Bước 3: với 20 000 lần thử, sai số chuẩn của tỉ lệ là căn của p(1 − p)/n, khoảng 0,0035; kết quả mô phỏng phải nằm trong khoảng 0,5073 ± 0,015 (hơn 4 lần sai số chuẩn). Bước 4: truyền rng = random.Random(seed) vào hàm để mỗi lần chạy cho đúng một kết quả, tiện so sánh và gỡ lỗi.",
       "Mô phỏng đúng định nghĩa trùng (3 điểm). Công thức chính xác ra khoảng 0,5073 (3 điểm). Kết quả mô phỏng nằm trong khoảng cho phép (2 điểm). Dùng seed để lặp lại được (2 điểm).",
       r'''import random


def mo_phong_trung_sinh_nhat(so_nguoi, so_lan, rng):
    trung = 0
    for _ in range(so_lan):
        ngay = [rng.randint(1, 365) for _ in range(so_nguoi)]
        if len(set(ngay)) < so_nguoi:
            trung += 1
    return trung / so_lan


def chinh_xac(so_nguoi):
    khong_trung = 1.0
    for k in range(so_nguoi):
        khong_trung *= (365 - k) / 365
    return 1 - khong_trung


if __name__ == "__main__":
    ly_thuyet = chinh_xac(23)
    mo_phong = mo_phong_trung_sinh_nhat(23, 20_000, random.Random(2027))
    print(f"lý thuyết {ly_thuyet:.4f}, mô phỏng {mo_phong:.4f}")
    assert abs(ly_thuyet - 0.5073) < 0.0001
    assert abs(mo_phong - ly_thuyet) < 0.015
    assert mo_phong_trung_sinh_nhat(23, 500, random.Random(1)) == mo_phong_trung_sinh_nhat(23, 500, random.Random(1))
    assert chinh_xac(1) == 0 and chinh_xac(366) == 1
    print("OK")
'''),
    ex("mo_rong", "code",
       "Đội 5 người. (a) Tính chính xác xác suất có ít nhất hai người sinh cùng tháng, coi 12 tháng đồng khả năng. (b) Mô phỏng với 1 000, 10 000 và 100 000 lần thử; với mỗi cỡ, tính sai số chuẩn lý thuyết của tỉ lệ. (c) Cần khoảng bao nhiêu lần thử để sai số chuẩn xuống dưới 0,001?",
       "Sai số chuẩn của một tỉ lệ ước lượng từ n lần thử độc lập là căn bậc hai của p(1 − p)/n. Muốn giảm sai số 10 lần phải tăng số lần thử 100 lần.",
       "Bước 1: không ai trùng tháng: 12 × 11 × 10 × 9 × 8 / 12⁵ = 95 040 / 248 832, khoảng 0,3819. Có trùng: khoảng 0,6181. Bước 2: sai số chuẩn với p = 0,6181: n = 1 000 cho khoảng 0,0154; n = 10 000 cho khoảng 0,0049; n = 100 000 cho khoảng 0,0015. Bước 3: mô phỏng với seed cố định; mỗi kết quả phải cách giá trị chính xác không quá 4 lần sai số chuẩn tương ứng. Bước 4: giải p(1 − p)/n < 0,001² được n > 0,6181 × 0,3819 / 0,000001, khoảng 236 000 lần thử. Kết luận: độ chính xác của mô phỏng tăng chậm, theo căn của số lần thử.",
       "Giá trị chính xác 0,6181 (3 điểm). Ba sai số chuẩn đúng (3 điểm). Ba kết quả mô phỏng nằm trong khoảng 4 lần sai số chuẩn (2 điểm). Ước lượng đúng cỡ 236 000 lần (2 điểm).",
       r'''import math
import random


def trung_thang(so_nguoi, so_lan, rng):
    trung = sum(1 for _ in range(so_lan) if len({rng.randint(1, 12) for _ in range(so_nguoi)}) < so_nguoi)
    return trung / so_lan


if __name__ == "__main__":
    p = 1 - (12 * 11 * 10 * 9 * 8) / 12 ** 5
    assert abs(p - 0.6181) < 0.0001
    rng = random.Random(42)
    for n, se_mong_doi in ((1_000, 0.0154), (10_000, 0.0049), (100_000, 0.0015)):
        se = math.sqrt(p * (1 - p) / n)
        uoc_luong = trung_thang(5, n, rng)
        print(f"n = {n:>7}: ước lượng {uoc_luong:.4f}, sai số chuẩn {se:.4f}")
        assert abs(se - se_mong_doi) < 0.0001
        assert abs(uoc_luong - p) < 4 * se
    n_can = p * (1 - p) / 0.001 ** 2
    print(f"cần khoảng {n_can:,.0f} lần thử")
    assert 235_000 < n_can < 237_000
    print("OK")
'''),
    ],
    ["Hai sự kiện độc lập nghĩa là gì? Cho một ví dụ hai sự kiện không độc lập.",
     "Vì sao tính xác suất ít nhất một lần thường dễ hơn khi đi qua phần bù?",
     "Chạy lại mô phỏng không đặt seed cho kết quả khác: đó có phải lỗi không?"]),

lesson("K3", 5, "Random walk: dựng mô phỏng và vẽ kết quả", 4,
    "Dựng được một mô phỏng nhiều bước, tổng hợp kết quả qua nhiều lần chạy và trình bày bằng đồ thị.",
    ["Tách mô phỏng thành vị trí, môi trường và tác nhân",
     "Chạy nhiều lần thử rồi tổng hợp bằng trung bình",
     "Kiểm tra mô phỏng bằng trường hợp đã biết đáp án",
     "Vẽ đồ thị có tiêu đề, nhãn trục và chú giải bằng matplotlib",
     "Nhận ra quan hệ khoảng cách tỉ lệ căn số bước"],
    lec(5, "lecture-5-random-walks", "Random Walks",
        "Toàn bộ video Lecture 5; đọc slide Lecture 5 và chạy Code File for Lecture 5 (PY).", "6wUD_gp5WeE"),
    [fr("Matplotlib Docs: Quick start guide", "https://matplotlib.org/stable/users/explain/quick_start.html",
        "Các mục A simple example, Parts of a Figure và Labelling plots",
        "Cách dựng Figure và Axes, đặt nhãn trục, tiêu đề, chú giải theo giao diện hướng đối tượng của matplotlib.")],
    [("Problem Set 3: Robot Simulation", PSETS, "Toàn bộ problem set: mô phỏng nhiều bước có tác nhân di chuyển. " + PSET_NOTE),
     ("Lecture Slides and Files", FILES, "Dòng SES 5: slide và Code File for Lecture 5")],
    [
    ex("nhan_biet", "code",
       "Một người đi bộ ngẫu nhiên trên lưới: mỗi bước đi 1 đơn vị theo một trong bốn hướng đông, tây, nam, bắc với xác suất bằng nhau. (a) Sau 1 bước, khoảng cách tới gốc luôn là bao nhiêu? (b) Sau 2 bước, khoảng cách có thể nhận những giá trị nào, với xác suất bao nhiêu? (c) Tính trung bình của bình phương khoảng cách sau 2 bước. Kiểm bằng cách liệt kê toàn bộ 16 đường đi.",
       "Liệt kê 4 × 4 cặp bước. Quay lại gốc khi bước thứ hai ngược bước thứ nhất.",
       "Bước 1: sau 1 bước khoảng cách luôn là 1. Bước 2: sau 2 bước có 16 trường hợp: 4 trường hợp quay lại gốc (khoảng cách 0), 4 trường hợp đi thẳng (khoảng cách 2), 8 trường hợp rẽ vuông góc (khoảng cách căn 2). Xác suất lần lượt 1/4, 1/4, 1/2. Bước 3: trung bình bình phương khoảng cách = (4 × 0 + 4 × 4 + 8 × 2)/16 = 2. Kết quả này đúng tổng quát: trung bình bình phương khoảng cách sau n bước bằng n, nên khoảng cách điển hình cỡ căn n.",
       "Câu a đúng (1 điểm). Ba giá trị và ba xác suất ở câu b đúng (5 điểm). Trung bình bình phương bằng 2 (3 điểm). Có liệt kê hoặc lập luận đủ 16 trường hợp (1 điểm).",
       r'''from collections import Counter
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
'''),
    ex("van_dung", "code",
       "Viết hàm di_bo(so_buoc, rng, p_dong=0.25) mô phỏng một lần đi bộ trên lưới và trả về toạ độ cuối (x, y). Ba hướng tây, nam, bắc chia đều phần xác suất còn lại. Viết hàm trung_binh(so_buoc, so_lan, rng, p_dong) trả về (x trung bình, khoảng cách trung bình tới gốc). Chạy 2 000 lần với 100 bước cho hai trường hợp: không thiên lệch (p_dong = 0,25) và thiên về đông (p_dong = 0,40). Kiểm x trung bình với giá trị lý thuyết.",
       "Mỗi bước, x tăng 1 với xác suất p_dong và giảm 1 với xác suất của hướng tây. Kỳ vọng của x sau n bước là n nhân hiệu hai xác suất đó.",
       "Bước 1: dùng rng.choices với trọng số [p_dong, q, q, q], q = (1 − p_dong)/3, để chọn hướng. Bước 2: cộng dồn toạ độ qua so_buoc bước. Bước 3: không thiên lệch: kỳ vọng x là 0; khoảng cách trung bình vào khoảng 0,886 × căn 100, tức gần 9. Bước 4: p_dong = 0,40 thì xác suất đi tây là 0,20; kỳ vọng x = 100 × (0,40 − 0,20) = 20. Bước 5: kiểm bằng mô phỏng 2 000 lần: x trung bình trong hai trường hợp phải gần 0 và gần 20 (lệch không quá 1), khoảng cách trung bình không thiên lệch nằm trong khoảng 8 tới 10.",
       "Hàm một lần đi bộ đúng xác suất (3 điểm). x trung bình khớp lý thuyết ở cả hai trường hợp (4 điểm). Khoảng cách trung bình không thiên lệch hợp lý (2 điểm). Nhận rng làm tham số (1 điểm).",
       r'''import math
import random

HUONG = [(1, 0), (-1, 0), (0, 1), (0, -1)]      # đông, tây, bắc, nam


def di_bo(so_buoc, rng, p_dong=0.25):
    q = (1 - p_dong) / 3
    x = y = 0
    for dx, dy in rng.choices(HUONG, weights=[p_dong, q, q, q], k=so_buoc):
        x += dx
        y += dy
    return x, y


def trung_binh(so_buoc, so_lan, rng, p_dong=0.25):
    cuoi = [di_bo(so_buoc, rng, p_dong) for _ in range(so_lan)]
    x_tb = sum(x for x, _ in cuoi) / so_lan
    kc_tb = sum(math.hypot(x, y) for x, y in cuoi) / so_lan
    return x_tb, kc_tb


if __name__ == "__main__":
    rng = random.Random(5)
    x0, kc0 = trung_binh(100, 2000, rng)
    x1, kc1 = trung_binh(100, 2000, rng, p_dong=0.40)
    print(f"không lệch: x tb {x0:.2f}, khoảng cách tb {kc0:.2f}")
    print(f"lệch đông : x tb {x1:.2f}, khoảng cách tb {kc1:.2f}")
    assert abs(x0) < 1
    assert 8 < kc0 < 10
    assert abs(x1 - 20) < 1
    assert kc1 > kc0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Kiểm chứng bằng mô phỏng rằng khoảng cách của random walk không thiên lệch tăng theo căn số bước. Với số bước 10, 30, 100, 300, 1000, chạy 400 lần mỗi mức và tính căn của trung bình bình phương khoảng cách (RMS). (a) Vẽ RMS theo số bước, kèm đường căn n để so, có tiêu đề, nhãn hai trục, chú giải; lưu thành file PNG. (b) Khớp đường thẳng cho log(RMS) theo log(số bước) bằng numpy.polyfit và đọc hệ số góc.",
       "Nếu RMS tỉ lệ với n mũ a thì trên thang log-log các điểm nằm trên đường thẳng có hệ số góc a. Dùng fig, ax = plt.subplots() và fig.savefig.",
       "Bước 1: với mỗi n, mô phỏng 400 lần, lấy căn của trung bình (x² + y²). Bước 2: lý thuyết cho RMS = căn n: khoảng 3,2; 5,5; 10; 17,3; 31,6. Kết quả mô phỏng lệch vài phần trăm. Bước 3: polyfit(log n, log RMS, 1) trả về hệ số góc gần 0,5 (trong khoảng 0,45 tới 0,55) và hệ số chặn gần 0. Bước 4: vẽ hai đường trên cùng một Axes: điểm mô phỏng và đường căn n; đặt set_xlabel, set_ylabel, set_title, legend; lưu file. Bước 5: mở file PNG kiểm tra bằng mắt: hai đường gần trùng nhau. Bài học: một đồ thị đúng nhãn và một con số tóm tắt (hệ số góc) thuyết phục hơn bảng số thô.",
       "RMS mô phỏng lệch căn n không quá 10% ở mọi mức (3 điểm). Hệ số góc log-log trong khoảng 0,45 tới 0,55 (3 điểm). Đồ thị có tiêu đề, hai nhãn trục, chú giải và được lưu ra file (4 điểm).",
       r'''import math
import random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HUONG = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def rms(so_buoc, so_lan, rng):
    tong = 0
    for _ in range(so_lan):
        x = y = 0
        for dx, dy in rng.choices(HUONG, k=so_buoc):
            x += dx
            y += dy
        tong += x * x + y * y
    return math.sqrt(tong / so_lan)


if __name__ == "__main__":
    rng = random.Random(11)
    buoc = [10, 30, 100, 300, 1000]
    gia_tri = [rms(n, 400, rng) for n in buoc]
    for n, r in zip(buoc, gia_tri):
        print(f"n = {n:>4}: RMS {r:6.2f}, căn n {math.sqrt(n):6.2f}")
        assert abs(r - math.sqrt(n)) / math.sqrt(n) < 0.10
    he_so_goc, he_so_chan = np.polyfit(np.log(buoc), np.log(gia_tri), 1)
    print(f"hệ số góc log-log: {he_so_goc:.3f}")
    assert 0.45 < he_so_goc < 0.55

    fig, ax = plt.subplots()
    ax.plot(buoc, gia_tri, "o-", label="Mô phỏng (400 lần mỗi mức)")
    ax.plot(buoc, [math.sqrt(n) for n in buoc], "--", label="Căn của số bước")
    ax.set_xlabel("Số bước")
    ax.set_ylabel("RMS khoảng cách tới gốc")
    ax.set_title("Random walk: khoảng cách tăng theo căn số bước")
    ax.legend()
    fig.savefig("random-walk.png", dpi=120)
    assert ax.get_xlabel() and ax.get_ylabel() and ax.get_title() and ax.get_legend() is not None
    print("OK")
'''),
    ],
    ["Vì sao phải chạy mô phỏng nhiều lần rồi lấy trung bình thay vì tin vào một lần chạy?",
     "Một random walk không thiên lệch có kỳ vọng vị trí bằng 0. Điều đó có nghĩa người đi bộ thường ở gần gốc không?",
     "Đồ thị thiếu nhãn trục gây khó gì cho người đọc?"]),
]
