from kit import lesson, ex, fr, PYT, TP, OCW6, OCW

NOTE_NO_FE = "Mở ngày 21/12/2026: trang có video, lecture notes và lecture code; trang ghi rõ bài này không có Finger Exercise. Mục Readings là sách giáo trình trả phí, không dùng trong bài này."

LESSONS = [
lesson(22, "lecture-22-big-oh-and-theta", "Big Oh and Theta",
    "Big O và Big Theta", 4,
    "Phát biểu được bậc tăng trưởng của một đoạn mã bằng ký hiệu O và Θ.",
    ["Phát biểu định nghĩa O và Θ bằng hằng số c và ngưỡng n0",
     "Bỏ hằng số nhân và số hạng bậc thấp khi viết bậc tăng",
     "Sắp xếp các lớp 1, log n, n, n log n, n², 2ⁿ",
     "Xác định bậc tăng của vòng lặp nối tiếp và lồng nhau",
     "Nhận ra vòng lặp chia đôi cho bậc log n"],
    "Lecture 22: video, lecture notes và lecture code",
    [fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 10: Program efficiency, part 1 (slides)",
        "Định nghĩa bậc tăng trưởng và quy tắc cộng, nhân cho vòng lặp."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 11: Program efficiency, part 2 (slides)",
        "Ví dụ cho từng lớp độ phức tạp, từ hằng số đến luỹ thừa.")],
    [("Finger Exercise Lecture 22", "Trang liệt kê file lời giải Finger Exercise của Lecture 22")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sắp xếp sáu hàm theo bậc tăng trưởng từ chậm đến nhanh: 1000n, n log n, 2ⁿ, n², log n, 1. Giải thích vì sao 1000n đứng trước n log n dù với n = 10 000 thì 1000n lớn hơn.",
       "Bậc tăng trưởng xét khi n rất lớn. Hãy xét tỉ số của hai hàm khi n tăng: tỉ số tăng mãi thì hàm ở tử tăng nhanh hơn.",
       "Bước 1: thứ tự là 1, log n, 1000n, n log n, n², 2ⁿ. Bước 2: tỉ số (n log n) / (1000n) = log n / 1000 tăng mãi theo n, nên n log n tăng nhanh hơn dù phải tới n > 2¹⁰⁰⁰ nó mới vượt 1000n. Bước 3: đoạn mã kiểm tra tính tỉ số của từng cặp liền kề tại n = 16, 64, 256 và thấy tỉ số luôn tăng.",
       "Thứ tự đúng cả sáu hàm (5 điểm). Giải thích bằng tỉ số hoặc giới hạn (3 điểm). Nêu được rằng hằng số 1000 không đổi bậc tăng (2 điểm).",
       r'''import math

ORDER = [
    ("1", lambda n: 1),
    ("log n", lambda n: math.log2(n)),
    ("1000n", lambda n: 1000 * n),
    ("n log n", lambda n: n * math.log2(n)),
    ("n^2", lambda n: n * n),
    ("2^n", lambda n: 2 ** n),
]

if __name__ == "__main__":
    for i in range(len(ORDER) - 1):
        slow_name, slow = ORDER[i]
        fast_name, fast = ORDER[i + 1]
        ratios = [fast(n) / slow(n) for n in (16, 64, 256)]
        assert ratios[0] < ratios[1] < ratios[2], (slow_name, fast_name)
    print("OK")
'''),
    ex("van_dung", "tinh_toan",
       "Xác định bậc Θ theo n của bốn đoạn mã: (a) i = n, lặp i = i // 2 khi i > 1; (b) vòng i từ 0 đến n - 1, bên trong vòng j từ i đến n - 1; (c) một vòng n lần rồi tiếp một vòng 2n lần; (d) vòng i chạy n lần, bên trong j bắt đầu từ 1 và nhân đôi khi j < n. Với mỗi đoạn, tính số bước tại một giá trị n cụ thể để kiểm tra.",
       "Vòng lặp nối tiếp thì cộng, lồng nhau thì nhân. Biến chia đôi hoặc nhân đôi cho khoảng log₂ n bước.",
       "Bước 1: (a) i giảm một nửa mỗi bước nên Θ(log n); n = 1024 cho 10 bước. Bước 2: (b) số bước là n + (n - 1) + ... + 1 = n(n + 1)/2 nên Θ(n²); n = 100 cho 5050. Bước 3: (c) n + 2n = 3n nên Θ(n); n = 100 cho 300. Bước 4: (d) mỗi lượt ngoài tốn khoảng log₂ n bước nên Θ(n log n); n = 64 cho 64 · 6 = 384.",
       "Mỗi đoạn đúng bậc Θ: 2 điểm, tối đa 8. Có số bước cụ thể khớp với mã đếm (2 điểm).",
       r'''def count_a(n):
    steps = 0
    i = n
    while i > 1:
        i = i // 2
        steps += 1
    return steps


def count_b(n):
    steps = 0
    for i in range(n):
        for j in range(i, n):
            steps += 1
    return steps


def count_c(n):
    steps = 0
    for i in range(n):
        steps += 1
    for i in range(2 * n):
        steps += 1
    return steps


def count_d(n):
    steps = 0
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
            steps += 1
    return steps


if __name__ == "__main__":
    assert count_a(1024) == 10
    assert count_b(100) == 5050
    assert count_c(100) == 300
    assert count_d(64) == 384
    assert count_a(2 ** 20) == 20                 # n gấp 1024 lần, số bước chỉ gấp đôi
    assert count_b(200) / count_b(100) > 3.9      # n gấp đôi, số bước gấp gần 4
    print("OK")
'''),
    ex("mo_rong", "tinh_toan",
       "Chứng minh f(n) = 3n² + 10n + 5 thuộc O(n²) bằng cách chỉ ra một hằng số c và một ngưỡng n0 sao cho f(n) ≤ c·n² với mọi n ≥ n0. Dùng c = 4 và tìm n0 nhỏ nhất. Viết mã kiểm tra bất đẳng thức.",
       "Bất đẳng thức 3n² + 10n + 5 ≤ 4n² tương đương n² - 10n - 5 ≥ 0. Giải bất phương trình bậc hai này.",
       "Bước 1: cần n² - 10n - 5 ≥ 0. Bước 2: nghiệm dương của n² - 10n - 5 = 0 là n = 5 + √30 ≈ 10.48. Bước 3: với n nguyên, bất đẳng thức đúng từ n = 11 trở đi, nên chọn c = 4, n0 = 11. Bước 4: kiểm tra: n = 10 cho f = 405 > 400 (chưa đúng); n = 11 cho f = 478 ≤ 484 (đúng). Mã kiểm tra xác nhận bất đẳng thức đúng với mọi n từ 11 đến 10 000.",
       "Biến đổi về bất phương trình bậc hai (3 điểm). Tìm đúng n0 = 11 (3 điểm). Kiểm tra được n = 10 chưa thoả (2 điểm). Kết luận đúng theo định nghĩa O (2 điểm).",
       r'''def f(n):
    return 3 * n * n + 10 * n + 5


if __name__ == "__main__":
    c = 4
    n0 = 11
    assert f(10) > c * 10 * 10          # 405 > 400: n = 10 chưa thoả
    assert f(11) <= c * 11 * 11         # 478 <= 484
    for n in range(n0, 10001):
        assert f(n) <= c * n * n
    print("OK")
'''),
    ],
    ["O(n²) và Θ(n²) khác nhau ở điểm nào?",
     "Vì sao 5n + 100 và n cùng bậc tăng trưởng?",
     "Vòng lặp nào cho bậc log n?"]),

lesson(23, "lecture-23-complexity-classes-examples", "Complexity Classes Examples",
    "Ví dụ các lớp độ phức tạp và tìm kiếm", 4,
    "Phân tích được độ phức tạp của các thao tác trên string, list và cài đặt được tìm kiếm tuyến tính, tìm kiếm nhị phân.",
    ["Phân tích độ phức tạp của vòng lặp trên string và list",
     "Cài đặt linear search và nêu độ phức tạp O(n)",
     "Cài đặt bisection search trên list đã sắp xếp",
     "Giải thích vì sao bisection search là O(log n)",
     "Cân nhắc chi phí sắp xếp trước khi tìm kiếm nhiều lần"],
    "Lecture 23: video, lecture notes và lecture code",
    [fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 11: Program efficiency, part 2 (slides)",
        "Phân tích từng bước của bisection search và các ví dụ O(n), O(n²)."),
     fr("Think Python, 3rd edition", TP + "chap07.html", "7.5. The in operator, 7.6. Search",
        "Mẫu linear search viết bằng vòng lặp, làm mốc so sánh với bisection search.")],
    [("Finger Exercise Lecture 23", "Finger Exercise của Lecture 23 (ba câu), có file lời giải của nguồn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Một list đã sắp xếp có 1 000 000 phần tử. Trong trường hợp xấu nhất, linear search và bisection search lần lượt phải xét bao nhiêu phần tử? Tính tay rồi viết vòng lặp chia đôi để kiểm tra con số của bisection search.",
       "Mỗi bước bisection giảm số phần tử còn phải xét xuống một nửa. Đếm số lần chia đôi cho đến khi không còn phần tử nào.",
       "Bước 1: linear search xấu nhất xét cả 1 000 000 phần tử. Bước 2: bisection search: 2¹⁹ = 524 288 ≤ 1 000 000 < 2²⁰, nên cần nhiều nhất 20 lần xét. Bước 3: vòng lặp n = n // 2 chạy đến khi n = 0 đếm được đúng 20.",
       "Hai con số 1 000 000 và 20 (6 điểm). Lập luận bằng luỹ thừa của 2 (2 điểm). Mã đếm cho cùng kết quả (2 điểm).",
       r'''n = 1_000_000
steps = 0
while n > 0:
    n = n // 2
    steps += 1
print(steps)
''',
       expected="20"),
    ex("van_dung", "code",
       "Viết hàm first_ge(sorted_items, x) dùng bisection search trả về chỉ số của phần tử đầu tiên lớn hơn hoặc bằng x trong list đã sắp xếp tăng dần; nếu không có phần tử nào như vậy thì trả về len(sorted_items). Không dùng module bisect.",
       "Giữ hai biến low, high với ý nghĩa: đáp án nằm trong [low, high]. Nếu phần tử giữa nhỏ hơn x thì đáp án ở bên phải nó.",
       "Bước 1: low = 0, high = len(sorted_items). Bước 2: lặp khi low < high: mid = (low + high) // 2. Bước 3: nếu sorted_items[mid] < x thì low = mid + 1, ngược lại high = mid. Bước 4: return low. Kiểm tra với [2, 4, 4, 7, 9]: x = 4 cho 1; x = 5 cho 3; x = 10 cho 5; x = 1 cho 0. Lời giải được đối chiếu với cách dò tuần tự trên dữ liệu ngẫu nhiên.",
       "Đúng với phần tử có trong list, không có, trùng lặp, nhỏ hơn tất cả, lớn hơn tất cả (6 điểm). Đúng với list rỗng (1 điểm). Vòng lặp chắc chắn dừng, không rơi vào lặp vô hạn (3 điểm).",
       r'''import random


def first_ge(sorted_items, x):
    """Chỉ số phần tử đầu tiên >= x trong list tăng dần; len(list) nếu không có."""
    low = 0
    high = len(sorted_items)
    while low < high:
        mid = (low + high) // 2
        if sorted_items[mid] < x:
            low = mid + 1
        else:
            high = mid
    return low


def first_ge_linear(sorted_items, x):
    """Cách dò tuần tự, dùng để đối chiếu."""
    for i in range(len(sorted_items)):
        if sorted_items[i] >= x:
            return i
    return len(sorted_items)


if __name__ == "__main__":
    data = [2, 4, 4, 7, 9]
    assert first_ge(data, 4) == 1
    assert first_ge(data, 5) == 3
    assert first_ge(data, 10) == 5
    assert first_ge(data, 1) == 0
    assert first_ge([], 3) == 0
    random.seed(23)
    for trial in range(300):
        items = sorted(random.randint(0, 50) for k in range(random.randint(0, 30)))
        x = random.randint(-5, 55)
        assert first_ge(items, x) == first_ge_linear(items, x)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cần kiểm tra mọi phần tử của list a có nằm trong list b không. Viết hai phiên bản, mỗi phiên bản trả về tuple (kết quả, số bước): is_subset_slow dò tuần tự b cho từng phần tử của a; is_subset_fast sắp xếp b một lần rồi dùng bisection search cho từng phần tử. So sánh số bước khi a và b cùng có 500 phần tử, và nêu bậc độ phức tạp của mỗi cách.",
       "Viết riêng hàm contains_sorted(sorted_items, x) trả về (tìm thấy không, số bước) để is_subset_fast gọi lại. Chi phí sắp xếp là O(m log m) và chỉ trả một lần.",
       "Bước 1: is_subset_slow: với mỗi x trong a, duyệt b và đếm từng phép so sánh; không thấy thì trả False ngay. Bước 2: contains_sorted là bisection search có đếm bước. Bước 3: is_subset_fast gọi sorted(b) một lần rồi cộng số bước của từng lần tìm. Bước 4: với a là 0 đến 499 và b là dãy đó viết ngược, cách chậm cần 500 · 501 / 2 = 125 250 phép so sánh, cách nhanh cần chưa tới 5000 bước tìm. Độ phức tạp: O(n·m) so với O((n + m) log m).",
       "Hai phiên bản cho kết quả giống nhau trên các ca thử (4 điểm). Số bước của cách chậm là 125 250 (2 điểm). Nêu đúng hai bậc độ phức tạp, có tính chi phí sắp xếp (4 điểm).",
       r'''def is_subset_slow(a, b):
    """Trả về (mọi phần tử của a có trong b không, số phép so sánh)."""
    steps = 0
    for x in a:
        found = False
        for y in b:
            steps += 1
            if x == y:
                found = True
                break
        if not found:
            return (False, steps)
    return (True, steps)


def contains_sorted(sorted_items, x):
    """Bisection search. Trả về (có x không, số bước)."""
    low = 0
    high = len(sorted_items)
    steps = 0
    while low < high:
        steps += 1
        mid = (low + high) // 2
        if sorted_items[mid] < x:
            low = mid + 1
        else:
            high = mid
    found = low < len(sorted_items) and sorted_items[low] == x
    return (found, steps)


def is_subset_fast(a, b):
    """Như is_subset_slow nhưng sắp xếp b trước; số bước chỉ đếm phần tìm kiếm."""
    sorted_b = sorted(b)
    steps = 0
    for x in a:
        found, used = contains_sorted(sorted_b, x)
        steps += used
        if not found:
            return (False, steps)
    return (True, steps)


if __name__ == "__main__":
    a = list(range(500))
    b = list(range(499, -1, -1))
    slow_result, slow_steps = is_subset_slow(a, b)
    fast_result, fast_steps = is_subset_fast(a, b)
    assert slow_result is True and fast_result is True
    assert slow_steps == 125250
    assert fast_steps < 5000
    assert is_subset_slow([1, 99], [1, 2, 3])[0] is False
    assert is_subset_fast([1, 99], [1, 2, 3])[0] is False
    assert is_subset_fast([], [1, 2])[0] is True
    print("OK")
'''),
    ],
    ["Bisection search đòi hỏi điều kiện gì ở dữ liệu?",
     "Khi nào sắp xếp trước rồi tìm kiếm là có lợi?",
     "Vì sao low = mid + 1 chứ không phải low = mid?"]),

lesson(24, "lecture-24-sorting-algorithms", "Sorting Algorithms",
    "Các thuật toán sắp xếp", 4,
    "Cài đặt và so sánh được các thuật toán sắp xếp cơ bản, giải thích được vì sao merge sort đạt O(n log n).",
    ["Chạy tay bubble sort và selection sort trên list nhỏ",
     "Nêu độ phức tạp O(n²) của bubble sort và selection sort",
     "Cài đặt merge sort bằng chia đôi và trộn",
     "Giải thích vì sao merge sort là O(n log n)",
     "Nêu thế nào là sắp xếp ổn định (stable)"],
    "Lecture 24: video, lecture notes và lecture code",
    [fr("Sorting Techniques (Python HOWTO)", "https://docs.python.org/3/howto/sorting.html", "Sorting Basics, Key Functions, Sort Stability and Complex Sorts",
        "Cách dùng sorted và key trong thực tế, và tính ổn định của sắp xếp trong Python."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 12: Searching and sorting (slides)",
        "Hình minh hoạ từng lượt của bubble sort, selection sort và merge sort.")],
    [],
    [
    ex("nhan_biet", "tinh_toan",
       "Chạy tay selection sort trên list [5, 2, 9, 1]: ở lượt thứ i, tìm phần tử nhỏ nhất trong đoạn từ vị trí i đến cuối rồi đổi chỗ nó với phần tử ở vị trí i. Ghi lại list sau mỗi lượt, rồi viết mã in ra để đối chiếu.",
       "List bốn phần tử cần ba lượt. Có lượt không làm thay đổi list.",
       "Bước 1: lượt 1: nhỏ nhất là 1 ở vị trí 3, đổi với vị trí 0, được [1, 2, 9, 5]. Bước 2: lượt 2: nhỏ nhất của đoạn [2, 9, 5] là 2, đã đúng chỗ, list giữ nguyên. Bước 3: lượt 3: nhỏ nhất của đoạn [9, 5] là 5, đổi chỗ, được [1, 2, 5, 9].",
       "Ba trạng thái đúng (2 điểm mỗi lượt). Mã cài đặt đúng thuật toán (2 điểm). Nêu được số phép so sánh là 3 + 2 + 1 = 6 (2 điểm).",
       r'''items = [5, 2, 9, 1]
for i in range(len(items) - 1):
    smallest = i
    for j in range(i + 1, len(items)):
        if items[j] < items[smallest]:
            smallest = j
    items[i], items[smallest] = items[smallest], items[i]
    print(items)
''',
       expected="[1, 2, 9, 5]\n[1, 2, 9, 5]\n[1, 2, 5, 9]"),
    ex("van_dung", "code",
       "Cài đặt insertion sort: lần lượt lấy từng phần tử và chèn nó vào đúng vị trí trong phần đã sắp xếp ở bên trái, bằng cách dịch các phần tử lớn hơn sang phải. Hàm sắp xếp tại chỗ và trả về số lần dịch chuyển. Cho biết số lần dịch chuyển khi đầu vào đã sắp xếp sẵn và khi sắp xếp ngược.",
       "Giữ giá trị đang xét trong biến current. Dịch items[j] sang items[j + 1] khi items[j] > current, rồi đặt current vào chỗ trống.",
       "Bước 1: với i từ 1 đến hết: current = items[i], j = i - 1. Bước 2: khi j >= 0 và items[j] > current: items[j + 1] = items[j], giảm j, tăng shifts. Bước 3: items[j + 1] = current. Bước 4: return shifts. Đầu vào đã sắp xếp: 0 lần dịch (trường hợp tốt nhất, O(n)). Sắp xếp ngược với n phần tử: n(n - 1)/2 lần, ví dụ n = 6 là 15 (trường hợp xấu nhất, O(n²)).",
       "Sắp xếp đúng, đối chiếu với sorted() (4 điểm). Số lần dịch là 0 và 15 ở hai trường hợp (3 điểm). Nêu đúng trường hợp tốt nhất và xấu nhất (3 điểm).",
       r'''import random


def insertion_sort(items):
    """Sắp xếp items tăng dần tại chỗ. Trả về số lần dịch chuyển phần tử."""
    shifts = 0
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
            shifts += 1
        items[j + 1] = current
    return shifts


if __name__ == "__main__":
    already = [1, 2, 3, 4, 5, 6]
    assert insertion_sort(already) == 0
    reverse = [6, 5, 4, 3, 2, 1]
    assert insertion_sort(reverse) == 15
    assert reverse == [1, 2, 3, 4, 5, 6]
    random.seed(24)
    for trial in range(200):
        data = [random.randint(0, 20) for k in range(random.randint(0, 25))]
        expected = sorted(data)
        insertion_sort(data)
        assert data == expected
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài đặt merge_sort(items, key) trả về list mới đã sắp xếp theo key(phần tử), và phải ổn định: hai phần tử có key bằng nhau giữ nguyên thứ tự ban đầu. Dùng nó để xếp danh sách (tên, điểm) theo điểm giảm dần. Đối chiếu với sorted().",
       "Khi trộn hai nửa, nếu key bằng nhau thì lấy phần tử của nửa trái trước; đó là điều làm cho thuật toán ổn định. Xếp giảm dần theo điểm bằng key trả về số đối của điểm.",
       "Bước 1: list có nhiều nhất một phần tử thì trả về bản sao. Bước 2: chia đôi, gọi đệ quy cho hai nửa. Bước 3: trộn: so sánh key(left[i]) <= key(right[j]); dấu <= bảo đảm phần tử bên trái đi trước khi hoà. Bước 4: nối phần còn lại của hai nửa. Với [(\"An\", 8), (\"Bình\", 9), (\"Chi\", 8), (\"Dũng\", 7)] và key là số đối của điểm: Bình, An, Chi, Dũng; An vẫn đứng trước Chi.",
       "Kết quả khớp sorted() trên dữ liệu ngẫu nhiên (4 điểm). Tính ổn định được giữ (3 điểm). Không sửa list đầu vào (1 điểm). Giải thích được vì sao có log n tầng chia và mỗi tầng tốn n bước (2 điểm).",
       r'''import random


def merge_sort(items, key):
    """Trả về list mới gồm các phần tử của items xếp tăng dần theo key; ổn định."""
    if len(items) <= 1:
        return items[:]
    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    scores = [("An", 8), ("Bình", 9), ("Chi", 8), ("Dũng", 7)]
    by_score_desc = merge_sort(scores, lambda p: -p[1])
    assert by_score_desc == [("Bình", 9), ("An", 8), ("Chi", 8), ("Dũng", 7)]
    assert scores == [("An", 8), ("Bình", 9), ("Chi", 8), ("Dũng", 7)]
    random.seed(2024)
    for trial in range(200):
        data = [(random.randint(0, 5), k) for k in range(random.randint(0, 40))]
        assert merge_sort(data, lambda p: p[0]) == sorted(data, key=lambda p: p[0])
    assert merge_sort([], lambda v: v) == []
    print("OK")
'''),
    ],
    ["Selection sort cần bao nhiêu phép so sánh với list n phần tử?",
     "Merge sort đổi bộ nhớ lấy cái gì?",
     "Sắp xếp ổn định có ích khi nào?"],
    note=NOTE_NO_FE),

lesson(25, "lecture-25-plotting", "Plotting",
    "Vẽ đồ thị với matplotlib", 4,
    "Vẽ được đồ thị đường, cột và histogram có nhãn đầy đủ bằng matplotlib và lưu ra file ảnh.",
    ["Vẽ đồ thị đường bằng plt.plot từ hai list",
     "Thêm tiêu đề, nhãn trục và legend",
     "Vẽ nhiều đường và dùng thang log",
     "Chia nhiều ô vẽ bằng plt.subplots",
     "Lưu hình bằng savefig"],
    "Lecture 25: lecture notes và lecture code",
    [fr("Matplotlib: Pyplot tutorial", "https://matplotlib.org/stable/tutorials/pyplot.html", "Introduction to pyplot, Formatting the style of your plot, Working with multiple figures and Axes, Logarithmic and other nonlinear axes",
        "Hướng dẫn chính thức của matplotlib cho đúng các thao tác trong bài: vẽ, định dạng, chia ô, thang log.")],
    [],
    [
    ex("nhan_biet", "code",
       "Cài matplotlib (pip install matplotlib). Vẽ đồ thị y = x² với x nguyên từ 0 đến 10, có tiêu đề, nhãn hai trục, và lưu thành file parabola.png. Viết thành hàm nhận đường dẫn file và trả về list các giá trị y.",
       "Tạo xs bằng list(range(11)) và ys bằng list comprehension. Gọi plt.savefig(path) trước plt.close().",
       "Bước 1: xs = list(range(11)); ys = [x * x for x in xs]. Bước 2: plt.figure(); plt.plot(xs, ys, marker=\"o\"). Bước 3: plt.title, plt.xlabel, plt.ylabel. Bước 4: plt.savefig(path) rồi plt.close(). Bước 5: return ys. Khi tự học có thể dùng plt.show() để xem hình thay cho savefig.",
       "File ảnh được tạo và khác rỗng (4 điểm). Có tiêu đề và nhãn hai trục (3 điểm). Dữ liệu vẽ đúng, y cuối cùng là 100 (3 điểm).",
       r'''import os

import matplotlib.pyplot as plt


def plot_parabola(path):
    """Vẽ y = x^2 với x từ 0 đến 10, lưu vào path. Trả về list các giá trị y."""
    xs = list(range(11))
    ys = [x * x for x in xs]
    plt.figure()
    plt.plot(xs, ys, marker="o")
    plt.title("Đồ thị y = x²")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig(path)
    plt.close()
    return ys


if __name__ == "__main__":
    ys = plot_parabola("parabola.png")
    assert ys[0] == 0 and ys[-1] == 100 and len(ys) == 11
    assert os.path.getsize("parabola.png") > 0
    print("OK")
'''),
    ex("van_dung", "code",
       "Vẽ trên cùng một hình hai đường cho n từ 1 đến 50: số bước của thuật toán tuyến tính (n) và bậc hai (n²). Thêm legend, nhãn trục, và dùng thang log cho trục y. Lưu thành growth.png. Nhận xét thang log làm hai đường trông khác thế nào so với thang thường.",
       "Mỗi lần gọi plt.plot thêm tham số label. plt.yscale(\"log\") đổi thang trục y. plt.legend() hiện chú thích.",
       "Bước 1: ns = list(range(1, 51)); linear = ns; quadratic = [n * n for n in ns]. Bước 2: gọi plt.plot hai lần với label \"n\" và \"n²\". Bước 3: plt.yscale(\"log\"), đặt nhãn trục, plt.legend(). Bước 4: savefig và close. Trên thang thường, đường n gần như nằm sát trục; trên thang log cả hai đều nhìn rõ và khoảng cách giữa chúng tăng đều.",
       "File ảnh được tạo (3 điểm). Có hai đường kèm legend (3 điểm). Trục y ở thang log (2 điểm). Nhận xét hợp lý về thang log (2 điểm).",
       r'''import os

import matplotlib.pyplot as plt


def plot_growth(path):
    """Vẽ n và n^2 với n từ 1 đến 50 trên thang log, lưu vào path."""
    ns = list(range(1, 51))
    quadratic = [n * n for n in ns]
    plt.figure()
    plt.plot(ns, ns, label="n")
    plt.plot(ns, quadratic, label="n²")
    plt.yscale("log")
    plt.xlabel("Kích thước đầu vào n")
    plt.ylabel("Số bước (thang log)")
    plt.title("Tuyến tính và bậc hai")
    plt.legend()
    scale = plt.gca().get_yscale()
    lines = len(plt.gca().get_lines())
    plt.savefig(path)
    plt.close()
    return (scale, lines, quadratic[-1])


if __name__ == "__main__":
    scale, lines, last = plot_growth("growth.png")
    assert scale == "log"
    assert lines == 2
    assert last == 2500
    assert os.path.getsize("growth.png") > 0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Tạo một hình gồm hai ô đặt cạnh nhau bằng plt.subplots(1, 2): ô trái là biểu đồ cột tần suất chữ cái của chuỗi \"machine learning\" (dùng lại letter_frequency ở bài 14, các cột xếp theo bảng chữ cái); ô phải là histogram của một list 20 điểm thi với 5 khoảng từ 0 đến 10. Lưu thành summary.png.",
       "plt.subplots(1, 2) trả về figure và một mảng hai Axes. Trên từng Axes dùng ax.bar, ax.hist, ax.set_title thay cho các hàm plt.",
       "Bước 1: tính freq bằng letter_frequency, lấy letters = sorted(freq) và counts tương ứng. Bước 2: fig, axes = plt.subplots(1, 2, figsize=(10, 4)). Bước 3: axes[0].bar(letters, counts) và đặt tiêu đề. Bước 4: axes[1].hist(scores, bins=5, range=(0, 10)) và đặt tiêu đề, nhãn. Bước 5: fig.tight_layout(), fig.savefig(path), plt.close(fig). Tổng chiều cao các cột histogram phải bằng 20.",
       "Hình có hai ô (2 điểm). Biểu đồ cột đúng số liệu, cột n cao 3 (3 điểm). Histogram có 5 khoảng, tổng 20 (3 điểm). Mỗi ô có tiêu đề (2 điểm).",
       r'''import os

import matplotlib.pyplot as plt


def letter_frequency(text):
    freq = {}
    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq


def plot_summary(path, text, scores):
    """Vẽ biểu đồ cột tần suất chữ cái và histogram điểm vào một hình hai ô."""
    freq = letter_frequency(text)
    letters = sorted(freq)
    counts = [freq[ch] for ch in letters]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].bar(letters, counts)
    axes[0].set_title("Tần suất chữ cái")
    heights, edges, patches = axes[1].hist(scores, bins=5, range=(0, 10))
    axes[1].set_title("Phân bố điểm")
    axes[1].set_xlabel("Điểm")
    axes[1].set_ylabel("Số bài")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return (letters, counts, list(heights))


if __name__ == "__main__":
    scores = [3.5, 4, 5, 5.5, 6, 6, 6.5, 7, 7, 7, 7.5, 8, 8, 8, 8.5, 9, 9, 9.5, 10, 2]
    letters, counts, heights = plot_summary("summary.png", "machine learning", scores)
    assert counts[letters.index("n")] == 3
    assert sum(counts) == 15
    assert len(heights) == 5 and sum(heights) == 20
    assert os.path.getsize("summary.png") > 0
    print("OK")
'''),
    ],
    ["Vì sao một đồ thị cần nhãn trục và tiêu đề?",
     "Khi nào nên dùng thang log cho trục y?",
     "plt.subplots(1, 2) trả về những gì?"],
    video=False,
    note="Mở ngày 21/12/2026: bản trang đọc được chỉ liệt kê lecture notes và lecture code, không thấy link video; trang ghi rõ bài này không có Finger Exercise. Mục Readings là sách giáo trình trả phí, không dùng trong bài này."),

lesson(26, "lecture-26-list-access-hashing-simulations-and-wrap-up", "List Access, Hashing, Simulations, and Wrap-Up",
    "Truy cập list, hashing và mô phỏng", 4,
    "Giải thích được vì sao truy cập list và tra dict nhanh, và ước lượng được xác suất bằng mô phỏng ngẫu nhiên.",
    ["Giải thích vì sao truy cập L[i] là O(1)",
     "Mô tả hàm băm ánh xạ key vào ngăn (bucket)",
     "Xử lý va chạm (collision) bằng danh sách trong mỗi ngăn",
     "Viết mô phỏng ngẫu nhiên có seed để lặp lại được",
     "So sánh kết quả mô phỏng với xác suất tính chính xác"],
    "Lecture 26: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "datastructures.html", "5.4. Sets, 5.5. Dictionaries",
        "Hai kiểu dữ liệu của Python dựng trên bảng băm; đọc để nối lý thuyết hashing với công cụ dùng hằng ngày."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 11: Program efficiency, part 2 (slides)",
        "Bảng tổng hợp độ phức tạp của các thao tác trên list và dict.")],
    [],
    [
    ex("nhan_biet", "ly_thuyet",
       "Một bảng băm có 8 ngăn và dùng hàm băm h(k) = k % 8. Các key 13, 21, 8, 30 rơi vào ngăn nào? Những key nào va chạm với nhau? Viết mã in từng key kèm số ngăn để kiểm tra.",
       "Chỉ cần lấy số dư khi chia cho 8. Hai key va chạm khi có cùng số ngăn.",
       "Bước 1: 13 % 8 = 5. Bước 2: 21 % 8 = 5. Bước 3: 8 % 8 = 0. Bước 4: 30 % 8 = 6. Bước 5: 13 và 21 cùng vào ngăn 5 nên va chạm; ngăn đó phải lưu cả hai cặp key-value.",
       "Bốn số ngăn đúng (6 điểm). Chỉ ra đúng cặp va chạm (2 điểm). Nêu được một cách xử lý va chạm (2 điểm).",
       r'''buckets = 8
for key in (13, 21, 8, 30):
    print(key, key % buckets)
''',
       expected="13 5\n21 5\n8 0\n30 6"),
    ex("van_dung", "code",
       "Cài đặt class SimpleHashMap cho key là chuỗi, với số ngăn cố định cho trước. Hàm băm: tổng mã ký tự (ord) của key chia lấy dư cho số ngăn. Mỗi ngăn là một list các cặp [key, value]. Viết put(key, value) (ghi đè nếu key đã có), get(key) (raise KeyError nếu không có), __len__ và longest_chain() trả về độ dài ngăn dài nhất.",
       "Trong put, duyệt ngăn tương ứng: gặp key trùng thì sửa value rồi return; hết ngăn mà không gặp thì append cặp mới.",
       "Bước 1: __init__ tạo list gồm buckets list rỗng (mỗi ngăn một list riêng) và size = 0. Bước 2: _index(key) trả sum(ord(ch) for ch in key) % số ngăn. Bước 3: put và get cùng duyệt ngăn self.table[self._index(key)]. Bước 4: longest_chain trả max độ dài các ngăn. \"ab\" và \"ba\" có cùng tổng mã ký tự nên luôn va chạm; bảng vẫn phải trả đúng giá trị của từng key.",
       "put, get, ghi đè và KeyError đúng (5 điểm). Hai key va chạm vẫn đọc đúng (3 điểm). Các ngăn là các list riêng biệt, không dùng [[]] * n (2 điểm).",
       r'''class SimpleHashMap:
    """Bảng băm cho key là chuỗi, xử lý va chạm bằng danh sách trong mỗi ngăn."""

    def __init__(self, buckets):
        self.table = []
        for i in range(buckets):
            self.table.append([])
        self.size = 0

    def _index(self, key):
        return sum(ord(ch) for ch in key) % len(self.table)

    def put(self, key, value):
        bucket = self.table[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1

    def get(self, key):
        for pair in self.table[self._index(key)]:
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)

    def __len__(self):
        return self.size

    def longest_chain(self):
        return max(len(bucket) for bucket in self.table)


if __name__ == "__main__":
    m = SimpleHashMap(8)
    m.put("ab", 1)
    m.put("ba", 2)                 # cùng tổng mã ký tự với "ab": va chạm
    m.put("python", 3)
    assert m.get("ab") == 1 and m.get("ba") == 2 and m.get("python") == 3
    assert len(m) == 3
    assert m.longest_chain() >= 2
    m.put("ab", 10)
    assert m.get("ab") == 10 and len(m) == 3
    try:
        m.get("java")
        raised = False
    except KeyError:
        raised = True
    assert raised
    big = SimpleHashMap(16)
    for k in range(200):
        big.put(f"key{k}", k)
    assert len(big) == 200
    assert all(big.get(f"key{k}") == k for k in range(200))
    print("OK")
'''),
    ex("mo_rong", "code",
       "Ước lượng xác suất tổng hai con xúc xắc lớn hơn hoặc bằng 10 bằng mô phỏng: viết simulate(trials, seed) gieo hai xúc xắc trials lần và trả về tỉ lệ số lần đạt. Viết exact_probability() đếm trên cả 36 kết quả có thể. So sánh hai con số với 100 000 lần gieo và seed 2027.",
       "Gọi random.seed(seed) một lần ở đầu hàm để kết quả lặp lại được. random.randint(1, 6) gieo một xúc xắc.",
       "Bước 1: simulate đặt seed, lặp trials lần, mỗi lần cộng hai lần gieo và đếm khi tổng >= 10. Bước 2: exact_probability dùng hai vòng for từ 1 đến 6, đếm các cặp có tổng >= 10; có 6 cặp là (4, 6), (5, 5), (5, 6), (6, 4), (6, 5), (6, 6), nên xác suất là 6/36 = 1/6 ≈ 0.1667. Bước 3: với 100 000 lần gieo, sai số chuẩn khoảng 0.0012 nên ước lượng nằm cách 1/6 chưa tới 0.01. Tăng số lần gieo thì ước lượng tiến gần giá trị đúng.",
       "exact_probability trả 1/6 (3 điểm). simulate dùng seed và cho kết quả lặp lại được (3 điểm). Ước lượng nằm trong khoảng 0.01 quanh 1/6 (2 điểm). Nhận xét về số lần gieo và độ chính xác (2 điểm).",
       r'''import random


def simulate(trials, seed):
    """Tỉ lệ số lần tổng hai xúc xắc >= 10 trong trials lần gieo."""
    random.seed(seed)
    hits = 0
    for t in range(trials):
        if random.randint(1, 6) + random.randint(1, 6) >= 10:
            hits += 1
    return hits / trials


def exact_probability():
    """Xác suất chính xác, đếm trên 36 kết quả đồng khả năng."""
    hits = 0
    for a in range(1, 7):
        for b in range(1, 7):
            if a + b >= 10:
                hits += 1
    return hits / 36


if __name__ == "__main__":
    exact = exact_probability()
    assert abs(exact - 1 / 6) < 1e-12
    estimate = simulate(100_000, 2027)
    assert abs(estimate - exact) < 0.01
    assert simulate(1000, 7) == simulate(1000, 7)      # cùng seed thì cùng kết quả
    print("OK")
'''),
    ],
    ["Vì sao tra một key trong dict nhanh hơn tìm một phần tử trong list?",
     "Va chạm trong bảng băm là gì?",
     "Đặt seed cho bộ sinh số ngẫu nhiên để làm gì?"],
    note=NOTE_NO_FE),

lesson(27, None, None,
    "Sản phẩm K1: chương trình dòng lệnh đọc ghi CSV", 5,
    "Hoàn thành một chương trình dòng lệnh từ 200 dòng, tổ chức bằng hàm và class, đọc và ghi dữ liệu CSV.",
    ["Đọc file CSV bằng csv.DictReader",
     "Ghi file CSV có dòng tiêu đề bằng csv.DictWriter",
     "Xử lý file không tồn tại và dòng dữ liệu sai",
     "Tách phần xử lý dữ liệu khỏi phần nhập xuất",
     "Viết vòng lặp nhận lệnh từ bàn phím"],
    "Danh sách 26 lecture; ôn lại Lecture 7, 12, 13, 14 và 17 đến 20 khi cần trong lúc làm sản phẩm",
    [fr("The Python Tutorial", PYT + "inputoutput.html", "7.2. Reading and writing files, 7.2.1. Methods of file objects",
        "Cách mở file bằng with và đọc ghi văn bản; khoá 6.100L không có lecture riêng về chủ đề này."),
     fr("Python Standard Library: csv", "https://docs.python.org/3/library/csv.html", "Module contents (DictReader, DictWriter), Examples",
        "Tài liệu chính thức của module dùng để đọc ghi CSV trong sản phẩm.")],
    [],
    [
    ex("nhan_biet", "code",
       "Viết hàm write_sample(path) tạo một file CSV có dòng tiêu đề name,score và ba dòng dữ liệu, và hàm read_rows(path) đọc file bằng csv.DictReader rồi trả về list các dict. In số dòng và tên các cột.",
       "Mở file bằng with open(path, newline=\"\", encoding=\"utf-8\"). Mỗi dòng DictReader trả về là một dict có key là tên cột; mọi giá trị đều là chuỗi.",
       "Bước 1: write_sample mở file ở chế độ \"w\", tạo csv.writer, ghi dòng tiêu đề rồi ba dòng dữ liệu. Bước 2: read_rows mở file ở chế độ đọc, tạo csv.DictReader và trả về list(reader). Bước 3: len(rows) là 3; list(rows[0].keys()) là [\"name\", \"score\"]; rows[0][\"score\"] là chuỗi \"8.5\", muốn tính toán phải đổi sang float.",
       "File được tạo đúng định dạng (3 điểm). read_rows trả list ba dict với đúng key (4 điểm). Dùng with và encoding utf-8 (2 điểm). Nhận ra giá trị đọc được là chuỗi (1 điểm).",
       r'''import csv


def write_sample(path):
    """Tạo file CSV mẫu gồm dòng tiêu đề và ba dòng dữ liệu."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score"])
        writer.writerow(["An", 8.5])
        writer.writerow(["Bình", 7])
        writer.writerow(["Chi", 9.25])


def read_rows(path):
    """Đọc file CSV có dòng tiêu đề. Trả về list các dict."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    write_sample("scores.csv")
    rows = read_rows("scores.csv")
    assert len(rows) == 3
    assert list(rows[0].keys()) == ["name", "score"]
    assert rows[0] == {"name": "An", "score": "8.5"}
    assert rows[1]["name"] == "Bình"
    assert float(rows[2]["score"]) == 9.25
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết load_expenses(path) đọc file CSV có hai cột category, amount và trả về tuple (list các dict với amount đã đổi sang int, số dòng bị bỏ qua vì amount không phải số nguyên). Nếu file chưa tồn tại thì trả ([], 0). Viết save_expenses(path, rows) ghi lại bằng csv.DictWriter. Kiểm tra bằng cách ghi rồi đọc lại.",
       "Bắt FileNotFoundError quanh lệnh open. Bắt ValueError quanh int(...) cho từng dòng. DictWriter cần fieldnames và một lần gọi writeheader().",
       "Bước 1: load_expenses thử mở file; FileNotFoundError thì return ([], 0). Bước 2: với mỗi dòng, thử int(row[\"amount\"]); ValueError thì tăng skipped và continue; ngược lại append dict mới. Bước 3: save_expenses tạo DictWriter(f, fieldnames=[\"category\", \"amount\"]), writeheader(), writerows(rows). Bước 4: ghi ba dòng, đọc lại phải ra đúng ba dòng đó; thêm tay một dòng sai rồi đọc lại phải thấy skipped = 1.",
       "File chưa có trả ([], 0) (2 điểm). Ghi rồi đọc lại ra đúng dữ liệu (4 điểm). Dòng sai được đếm, chương trình không dừng (3 điểm). amount có type int sau khi đọc (1 điểm).",
       r'''import csv

FIELDS = ["category", "amount"]


def load_expenses(path):
    """Đọc file chi tiêu. Trả về (list dict với amount là int, số dòng bị bỏ qua)."""
    try:
        f = open(path, newline="", encoding="utf-8")
    except FileNotFoundError:
        return ([], 0)
    rows = []
    skipped = 0
    with f:
        for row in csv.DictReader(f):
            try:
                amount = int(row["amount"])
            except ValueError:
                skipped += 1
                continue
            rows.append({"category": row["category"], "amount": amount})
    return (rows, skipped)


def save_expenses(path, rows):
    """Ghi list dict chi tiêu ra file CSV có dòng tiêu đề."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    assert load_expenses("khong_co.csv") == ([], 0)
    data = [{"category": "ăn trưa", "amount": 35000},
            {"category": "sách", "amount": 120000},
            {"category": "ăn trưa", "amount": 40000}]
    save_expenses("expenses.csv", data)
    loaded, skipped = load_expenses("expenses.csv")
    assert loaded == data and skipped == 0
    assert isinstance(loaded[0]["amount"], int)
    with open("expenses.csv", "a", newline="", encoding="utf-8") as f:
        f.write("xe buýt,bảy nghìn\n")
    loaded, skipped = load_expenses("expenses.csv")
    assert len(loaded) == 3 and skipped == 1
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết bộ khung cho sản phẩm: chương trình đọc lệnh từ bàn phím đến khi gặp quit. Các lệnh: add <mục> <số tiền> thêm một khoản chi; total in tổng; report in tổng theo từng mục, xếp theo tên mục; quit lưu mọi khoản chi vào expenses.csv rồi thoát. Lệnh sai hoặc số tiền không phải số nguyên phải được báo lại, chương trình không được dừng. Tách riêng hàm xử lý một dòng lệnh để kiểm thử được.",
       "Hàm handle(line, expenses) nhận một dòng lệnh và list khoản chi, trả về chuỗi cần in. Vòng lặp chính chỉ lo đọc dòng, gọi handle và in kết quả.",
       "Bước 1: handle tách dòng bằng split(). Bước 2: lệnh add cần đúng ba phần; thử int(phần thứ ba), ValueError thì trả thông báo lỗi; ngược lại append và trả dòng xác nhận. Bước 3: total trả tổng amount. Bước 4: report gom theo mục bằng dict rồi ghép các dòng theo sorted(key). Bước 5: main lặp input(); gặp quit thì ghi CSV bằng DictWriter và in số dòng đã lưu. Chỉ hiện dấu nhắc khi chạy trực tiếp trên terminal để đầu ra kiểm thử gọn.",
       "Bốn lệnh chạy đúng với kịch bản mẫu (5 điểm). Lệnh sai và số tiền sai được báo, chương trình chạy tiếp (2 điểm). handle không gọi input hay print (2 điểm). File CSV được ghi khi quit (1 điểm).",
       r'''import csv
import sys


def handle(line, expenses):
    """Xử lý một dòng lệnh trên list expenses. Trả về chuỗi cần in."""
    parts = line.split()
    if len(parts) == 0:
        return "Lệnh không hợp lệ"
    command = parts[0]
    if command == "add":
        if len(parts) != 3:
            return "Cách dùng: add <mục> <số tiền>"
        try:
            amount = int(parts[2])
        except ValueError:
            return "Số tiền phải là số nguyên"
        expenses.append({"category": parts[1], "amount": amount})
        return f"Đã thêm: {parts[1]} {amount}"
    if command == "total":
        return f"Tổng: {sum(e['amount'] for e in expenses)}"
    if command == "report":
        by_category = {}
        for e in expenses:
            by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
        return "\n".join(f"{c}: {by_category[c]}" for c in sorted(by_category))
    return "Lệnh không hợp lệ"


def save(path, expenses):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def main():
    expenses = []
    prompt = "> " if sys.stdin.isatty() else ""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            line = "quit"
        if line.strip() == "quit":
            save("expenses.csv", expenses)
            print(f"Đã lưu {len(expenses)} dòng vào expenses.csv")
            break
        print(handle(line, expenses))


if __name__ == "__main__":
    main()
''',
       stdin="add an_trua 35000\nadd sach 120000\nadd sach muoi\nadd an_trua 40000\nxoa het\ntotal\nreport\nquit\n",
       expected="Đã thêm: an_trua 35000\nĐã thêm: sach 120000\nSố tiền phải là số nguyên\nĐã thêm: an_trua 40000\nLệnh không hợp lệ\nTổng: 195000\nan_trua: 75000\nsach: 120000\nĐã lưu 3 dòng vào expenses.csv"),
    ],
    ["Vì sao nên mở file bằng with?",
     "csv.DictReader trả về giá trị thuộc type gì cho mỗi ô?",
     "Tách handle khỏi vòng lặp nhập xuất giúp gì cho việc kiểm thử?"],
    prereq=["K1-B13", "K1-B14", "K1-B20"],
    url=OCW + "material-by-lecture/",
    source_title="6.100L Fall 2022: Material by Lecture",
    note="Mở ngày 21/12/2026: trang liệt kê 26 lecture, không lecture nào có tiêu đề về đọc ghi file. Phần CSV học từ tài liệu chính thức của Python ở mục đọc mở rộng."),
]
