from kit import lesson, ex, fr, PYT, TP, OCW6, KAGGLE_PY, KAGGLE_CAVEAT

LESSONS = [
lesson(8, "lecture-8-functions-as-objects", "Functions as Objects",
    "Scope và hàm như object", 4,
    "Giải thích được scope của biến khi gọi hàm và truyền được hàm làm đối số cho hàm khác.",
    ["Vẽ được environment khi một hàm được gọi",
     "Phân biệt biến local và biến global",
     "Truyền một hàm làm đối số cho hàm khác",
     "Gọi hàm nhận được qua tham số",
     "Tránh sửa biến global bên trong hàm"],
    "Lecture 8: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "classes.html", "9.2. Python Scopes and Namespaces, 9.2.1. Scopes and Namespaces Example",
        "Định nghĩa chính thức của scope và namespace, kèm ví dụ local, nonlocal, global."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 4: Decomposition, abstraction, functions (slides)",
        "Các sơ đồ scope từng bước khi hàm gọi hàm.")],
    [("Finger Exercise Lecture 8", "Finger Exercise của Lecture 8, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho x = 10 ở mức global; hàm f(x) gán x = x + 1 rồi return x; hàm g() không có tham số, tính y = x * 2 rồi return y. Dự đoán kết quả của ba lệnh theo thứ tự: print(f(3)), print(x), print(g()).",
       "Tham số x của f là một tên mới trong scope của f. Hàm g không có x riêng nên tìm ra scope bên ngoài.",
       "Bước 1: gọi f(3) tạo scope mới với x = 3; sau phép gán x thành 4; in 4. Bước 2: x global không bị đụng tới, in 10. Bước 3: g đọc x global là 10, y = 20, in 20.",
       "Ba kết quả đúng (2 điểm mỗi ý). Giải thích được x trong f và x global là hai tên khác nhau (2 điểm). Giải thích được vì sao g đọc được x (2 điểm).",
       r'''x = 10


def f(x):
    x = x + 1
    return x


def g():
    y = x * 2
    return y


print(f(3))
print(x)
print(g())
''',
       expected="4\n10\n20"),
    ex("van_dung", "code",
       "Viết hàm apply_n(f, x, n) áp dụng hàm f lên x liên tiếp n lần rồi trả kết quả. Ví dụ với hàm nhân đôi: apply_n(double, 1, 10) trả 1024.",
       "Bên trong apply_n, f là một tên trỏ tới hàm; gọi nó bằng f(x) như mọi hàm khác.",
       "Bước 1: lặp n lần, mỗi lần gán x = f(x). Bước 2: return x. Bước 3: định nghĩa double(v) và add_three(v) để thử. Với n = 0 vòng lặp không chạy nên trả lại chính x.",
       "Đúng với double và add_three (5 điểm). Đúng khi n = 0 (2 điểm). Truyền tên hàm không kèm dấu ngoặc khi gọi apply_n (3 điểm).",
       r'''def apply_n(f, x, n):
    """Áp dụng hàm f lên x liên tiếp n lần (n >= 0) và trả về kết quả."""
    for i in range(n):
        x = f(x)
    return x


def double(v):
    return v * 2


def add_three(v):
    return v + 3


if __name__ == "__main__":
    assert apply_n(double, 1, 10) == 1024
    assert apply_n(add_three, 0, 4) == 12
    assert apply_n(double, 5, 0) == 5
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm central_diff(f, x, h) tính đạo hàm gần đúng của f tại x theo công thức (f(x + h) - f(x - h)) / (2h), và forward_diff(f, x, h) theo công thức (f(x + h) - f(x)) / h. Với f(x) = x³ tại x = 2 và h = 1e-4, so sánh sai số của hai công thức với giá trị đúng 12.",
       "Hai hàm đều nhận f làm tham số. Định nghĩa cube(x) riêng rồi truyền tên cube vào.",
       "Bước 1: cài hai hàm đúng theo công thức. Bước 2: giá trị đúng của đạo hàm x³ tại 2 là 3·2² = 12. Bước 3: sai số của central_diff cỡ h² (khoảng 1e-8), của forward_diff cỡ 3·x·h (khoảng 6e-4). Bước 4: kiểm tra central_diff sai lệch dưới 1e-6 và nhỏ hơn sai số của forward_diff.",
       "Hai hàm đúng công thức (4 điểm). Sai số của central_diff dưới 1e-6 (2 điểm). So sánh được hai sai số và nêu công thức nào tốt hơn (4 điểm).",
       r'''def central_diff(f, x, h):
    """Đạo hàm gần đúng của f tại x bằng sai phân trung tâm với bước h."""
    return (f(x + h) - f(x - h)) / (2 * h)


def forward_diff(f, x, h):
    """Đạo hàm gần đúng của f tại x bằng sai phân tiến với bước h."""
    return (f(x + h) - f(x)) / h


def cube(x):
    return x ** 3


def square(x):
    return x ** 2


if __name__ == "__main__":
    exact = 12
    err_central = abs(central_diff(cube, 2, 1e-4) - exact)
    err_forward = abs(forward_diff(cube, 2, 1e-4) - exact)
    assert err_central < 1e-6
    assert err_central < err_forward
    assert abs(central_diff(square, 3, 1e-4) - 6) < 1e-6
    print("OK")
'''),
    ],
    ["Biến tạo trong hàm còn tồn tại sau khi hàm return không?",
     "apply_n(double, 3, 2) trả về gì?",
     "Vì sao truyền double chứ không phải double() vào apply_n?"]),

lesson(9, "lecture-9-lambda-functions-tuples-and-lists", "Lambda Functions, Tuples, and Lists",
    "Lambda, tuple và list", 4,
    "Dùng được tuple và list để gom dữ liệu, trả nhiều giá trị từ hàm và viết hàm ngắn bằng lambda.",
    ["Viết hàm một biểu thức bằng lambda",
     "Tạo tuple, truy cập phần tử và unpack",
     "Trả nhiều giá trị từ hàm bằng tuple",
     "Tạo list, truy cập bằng index và slice",
     "Lặp qua phần tử của list để tính toán"],
    "Lecture 9: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "datastructures.html", "5.3. Tuples and Sequences",
        "Cách đóng gói và unpack tuple, khác biệt giữa tuple và list."),
     fr("The Python Tutorial", PYT + "controlflow.html", "4.9.6. Lambda Expressions",
        "Giới hạn của lambda: chỉ một biểu thức.")],
    [("Finger Exercise Lecture 9", "Finger Exercise của Lecture 9, có file lời giải của nguồn"),
     ("Problem Set 2", "Problem Set 2 và file code kèm theo")],
    [
    ex("nhan_biet", "code",
       "Viết hàm min_max(a, b, c) trả về một tuple gồm số nhỏ nhất và số lớn nhất trong ba số, không dùng min() và max(). Gọi hàm và unpack kết quả vào hai biến.",
       "Bắt đầu với smallest = a và largest = a rồi so sánh lần lượt với b và c.",
       "Bước 1: gán smallest = largest = a. Bước 2: nếu b nhỏ hơn smallest thì cập nhật; nếu b lớn hơn largest thì cập nhật; làm tương tự với c. Bước 3: return (smallest, largest). Bước 4: lo, hi = min_max(4, 9, 2) cho lo = 2, hi = 9.",
       "Đúng với ba số phân biệt, có số trùng và có số âm (6 điểm). Trả về tuple và unpack được (2 điểm). Không dùng min, max (2 điểm).",
       r'''def min_max(a, b, c):
    """Trả về tuple (số nhỏ nhất, số lớn nhất) của ba số a, b, c."""
    smallest = a
    largest = a
    if b < smallest:
        smallest = b
    if b > largest:
        largest = b
    if c < smallest:
        smallest = c
    if c > largest:
        largest = c
    return (smallest, largest)


if __name__ == "__main__":
    lo, hi = min_max(4, 9, 2)
    assert (lo, hi) == (2, 9)
    assert min_max(5, 5, 5) == (5, 5)
    assert min_max(-1, -7, 3) == (-7, 3)
    assert isinstance(min_max(1, 2, 3), tuple)
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm score_stats(scores) nhận một list điểm không rỗng và trả về tuple (điểm trung bình, điểm cao nhất, số điểm từ 5 trở lên). Tự lặp qua list, không dùng sum() và max().",
       "Dùng ba biến tích luỹ trong một vòng for duy nhất.",
       "Bước 1: total = 0, highest = scores[0], passed = 0. Bước 2: với mỗi s trong scores, cộng vào total, cập nhật highest, tăng passed nếu s >= 5. Bước 3: return (total / len(scores), highest, passed). Với [6.5, 8.0, 4.5, 9.0, 5.0]: tổng 33.0, trung bình 6.6, cao nhất 9.0, có 4 điểm đạt.",
       "Ba giá trị đúng với ví dụ (6 điểm). Chỉ một vòng lặp (2 điểm). Docstring nêu giả định list không rỗng (2 điểm).",
       r'''def score_stats(scores):
    """Nhận list điểm không rỗng. Trả về (trung bình, cao nhất, số điểm >= 5)."""
    total = 0
    highest = scores[0]
    passed = 0
    for s in scores:
        total += s
        if s > highest:
            highest = s
        if s >= 5:
            passed += 1
    return (total / len(scores), highest, passed)


if __name__ == "__main__":
    average, highest, passed = score_stats([6.5, 8.0, 4.5, 9.0, 5.0])
    assert abs(average - 6.6) < 1e-9
    assert highest == 9.0
    assert passed == 4
    assert score_stats([3]) == (3.0, 3, 0)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Tự viết my_filter(pred, items) trả về list mới gồm các phần tử mà pred(phần tử) là True, và my_map(f, items) trả về list mới gồm f(phần tử). Dùng lambda để: lọc số chẵn trong các số từ 1 đến 10, rồi bình phương các số vừa lọc.",
       "Cả hai hàm đều tạo list rỗng rồi append trong vòng lặp. Lambda viết ngay tại chỗ gọi: lambda v: v % 2 == 0.",
       "Bước 1: my_filter lặp qua items, append phần tử khi pred(phần tử) đúng. Bước 2: my_map lặp qua items, append f(phần tử). Bước 3: evens = my_filter(lambda v: v % 2 == 0, numbers) được [2, 4, 6, 8, 10]. Bước 4: my_map(lambda v: v * v, evens) được [4, 16, 36, 64, 100]. List gốc không đổi.",
       "Hai hàm trả list mới và không sửa list gốc (5 điểm). Dùng lambda đúng chỗ (3 điểm). Kết quả cuối đúng (2 điểm).",
       r'''def my_filter(pred, items):
    """Trả về list mới gồm các phần tử x của items mà pred(x) là True."""
    result = []
    for x in items:
        if pred(x):
            result.append(x)
    return result


def my_map(f, items):
    """Trả về list mới gồm f(x) với mỗi x trong items."""
    result = []
    for x in items:
        result.append(f(x))
    return result


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    evens = my_filter(lambda v: v % 2 == 0, numbers)
    assert evens == [2, 4, 6, 8, 10]
    assert my_map(lambda v: v * v, evens) == [4, 16, 36, 64, 100]
    assert numbers == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert my_filter(lambda v: v > 100, numbers) == []
    print("OK")
'''),
    ],
    ["Tuple khác list ở điểm nào quan trọng nhất?",
     "a, b = (3, 4) làm gì?",
     "Khi nào nên dùng lambda thay vì def?"]),

lesson(10, "lecture-10-lists-mutability", "Lists, Mutability",
    "List và mutability", 4,
    "Thay đổi được list tại chỗ bằng các phương thức của list và tránh được lỗi khi sửa list đang lặp.",
    ["Dùng append, extend, pop, remove, sort, reverse",
     "Phân biệt phương thức sửa tại chỗ với phương thức trả về giá trị mới",
     "Chuyển giữa string và list bằng split và join",
     "Giải thích mutation: sửa object mà không tạo object mới",
     "Tránh xoá phần tử khi đang lặp bằng for"],
    "Lecture 10: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "datastructures.html", "5.1. More on Lists, 5.2. The del statement",
        "Bảng đầy đủ các phương thức của list và cách dùng del."),
     fr("Kaggle Learn: Python", KAGGLE_PY, "Bài \"Lists\". " + KAGGLE_CAVEAT,
        "Bài tập tương tác về index, slice và các phương thức sửa list.", verified=False)],
    [("Finger Exercise Lecture 10", "Finger Exercise của Lecture 10, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Bắt đầu với L = [3, 1, 2]. Lần lượt thực hiện: L.append(5); L.extend([4, 1]); L.remove(1); last = L.pop(); L.sort(); L.reverse(). Dự đoán L và last. Sau đó gán M = L.sort() và dự đoán M và L.",
       "remove chỉ xoá phần tử đầu tiên bằng giá trị cho trước. sort() sửa tại chỗ và trả về None.",
       "Bước 1: sau append: [3, 1, 2, 5]. Bước 2: sau extend: [3, 1, 2, 5, 4, 1]. Bước 3: remove(1) xoá số 1 đầu tiên: [3, 2, 5, 4, 1]. Bước 4: pop() lấy ra 1, còn [3, 2, 5, 4]. Bước 5: sort rồi reverse: [5, 4, 3, 2]. Bước 6: M = L.sort() làm L thành [2, 3, 4, 5] và M là None.",
       "L và last đúng sau sáu thao tác (5 điểm). M là None (3 điểm). Giải thích được vì sao không nên viết L = L.sort() (2 điểm).",
       r'''L = [3, 1, 2]
L.append(5)
L.extend([4, 1])
L.remove(1)
last = L.pop()
L.sort()
L.reverse()
print(L, last)

M = L.sort()
print(M)
print(L)
''',
       expected="[5, 4, 3, 2] 1\nNone\n[2, 3, 4, 5]"),
    ex("van_dung", "code",
       "Viết hàm dedupe_in_place(items) xoá các phần tử trùng lặp khỏi list, giữ lại lần xuất hiện đầu tiên và giữ thứ tự. Hàm phải sửa chính list được truyền vào và không return gì.",
       "Dùng while với index i. Chỉ tăng i khi không xoá, vì sau khi pop(i) phần tử kế tiếp đã trượt về vị trí i.",
       "Bước 1: i = 0. Bước 2: lặp khi i < len(items). Bước 3: nếu items[i] đã có trong items[:i] thì items.pop(i); ngược lại i += 1. Với [3, 1, 3, 2, 1, 3] kết quả là [3, 1, 2]. Nếu dùng for qua items và xoá bên trong, vòng lặp sẽ bỏ sót phần tử đứng ngay sau phần tử bị xoá.",
       "Kết quả đúng và giữ thứ tự (5 điểm). List gốc bị sửa, hàm trả None (3 điểm). Giải thích được lỗi bỏ sót khi dùng for (2 điểm).",
       r'''def dedupe_in_place(items):
    """Xoá phần tử trùng lặp trong items, giữ lần xuất hiện đầu. Sửa tại chỗ, không trả về."""
    i = 0
    while i < len(items):
        if items[i] in items[:i]:
            items.pop(i)
        else:
            i += 1


if __name__ == "__main__":
    data = [3, 1, 3, 2, 1, 3]
    same_object = data
    result = dedupe_in_place(data)
    assert result is None
    assert data == [3, 1, 2]
    assert same_object is data
    empty = []
    dedupe_in_place(empty)
    assert empty == []
    words = ["a", "a", "a"]
    dedupe_in_place(words)
    assert words == ["a"]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết rotate_left(items, k) xoay list sang trái k vị trí tại chỗ (phần tử đầu chuyển về cuối), đúng cả khi k lớn hơn độ dài hoặc list rỗng. Viết thêm reverse_words(sentence) trả về câu có thứ tự các từ đảo ngược, dùng split và join.",
       "Xoay len(items) lần thì list trở lại như cũ, nên chỉ cần xoay k % len(items) lần. Kiểm tra list rỗng trước khi lấy số dư.",
       "Bước 1: nếu list rỗng thì return ngay. Bước 2: lặp k % len(items) lần: items.append(items.pop(0)). Bước 3: reverse_words tách câu bằng split(), đảo list bằng slice [::-1], rồi \" \".join(...). Ví dụ: rotate_left([1, 2, 3, 4, 5], 2) cho [3, 4, 5, 1, 2]; reverse_words(\"học máy cơ bản\") cho \"bản cơ máy học\".",
       "rotate_left đúng với k nhỏ, k lớn hơn độ dài, k = 0 và list rỗng (6 điểm). reverse_words đúng và không sửa gì ngoài giá trị trả về (4 điểm).",
       r'''def rotate_left(items, k):
    """Xoay items sang trái k vị trí, sửa tại chỗ."""
    if len(items) == 0:
        return
    for i in range(k % len(items)):
        items.append(items.pop(0))


def reverse_words(sentence):
    """Trả về câu mới có thứ tự các từ đảo ngược."""
    words = sentence.split()
    return " ".join(words[::-1])


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5]
    rotate_left(a, 2)
    assert a == [3, 4, 5, 1, 2]
    b = [1, 2, 3]
    rotate_left(b, 7)
    assert b == [2, 3, 1]
    c = []
    rotate_left(c, 3)
    assert c == []
    d = [9, 8]
    rotate_left(d, 0)
    assert d == [9, 8]
    assert reverse_words("học máy cơ bản") == "bản cơ máy học"
    assert reverse_words("AI") == "AI"
    print("OK")
'''),
    ],
    ["L.sort() và sorted(L) khác nhau thế nào?",
     "Vì sao xoá phần tử trong vòng for qua chính list đó dễ sai?",
     "\"a,b,c\".split(\",\") trả về gì?"]),

lesson(11, "lecture-11-aliasing-cloning", "Aliasing, Cloning",
    "Aliasing và cloning", 4,
    "Phân biệt được alias với bản sao của list và chọn đúng cách sao chép cho list lồng nhau.",
    ["Nhận ra hai tên cùng trỏ một list (alias)",
     "Tạo bản sao nông bằng L[:] hoặc L.copy()",
     "Phân biệt is với ==",
     "Dự đoán tác động khi hàm sửa list được truyền vào",
     "Sao chép đúng list lồng nhau"],
    "Lecture 11: video, lecture notes và lecture code",
    [fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 5: Tuples, lists, aliasing, mutability, cloning (slides)",
        "Các slide về alias và clone với sơ đồ mũi tên tới object."),
     fr("The Python Tutorial", PYT + "classes.html", "9.1. A Word About Names and Objects",
        "Một đoạn ngắn giải thích vì sao nhiều tên có thể gắn với cùng một object.")],
    [("Finger Exercise Lecture 11", "Finger Exercise của Lecture 11, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho a = [1, 2, 3]; b = a; c = a[:]. Sau a.append(4), dự đoán b, c và ba biểu thức a is b, a is c, a == c. Tiếp theo c.append(4), dự đoán a == c và a is c.",
       "b = a không tạo list mới. a[:] tạo một list mới có cùng phần tử.",
       "Bước 1: b là alias của a nên b cũng là [1, 2, 3, 4]. Bước 2: c là bản sao tạo trước khi append nên vẫn là [1, 2, 3]. Bước 3: a is b là True; a is c là False; a == c là False vì nội dung đang khác. Bước 4: sau c.append(4) hai list có nội dung bằng nhau nên a == c là True, nhưng vẫn là hai object nên a is c là False.",
       "Dự đoán đúng b và c (4 điểm). Đúng năm biểu thức so sánh (5 điểm). Nêu được khác biệt giữa is và == (1 điểm).",
       r'''a = [1, 2, 3]
b = a
c = a[:]
a.append(4)
print(b)
print(c)
print(a is b, a is c, a == c)
c.append(4)
print(a == c, a is c)
''',
       expected="[1, 2, 3, 4]\n[1, 2, 3]\nTrue False False\nTrue False"),
    ex("van_dung", "code",
       "Viết hai hàm: scaled_copy(items, k) trả về list mới có mỗi phần tử nhân k và không đụng tới list gốc; scale_in_place(items, k) nhân k từng phần tử ngay trong list gốc và không return. Kiểm chứng bằng is.",
       "Muốn sửa tại chỗ phải gán qua index: items[i] = items[i] * k. Gán cho biến lặp x không làm đổi list.",
       "Bước 1: scaled_copy tạo result rỗng, append x * k, return result. Bước 2: scale_in_place lặp i qua range(len(items)) và gán items[i] *= k. Bước 3: với data = [1, 2, 3], new = scaled_copy(data, 10) cho [10, 20, 30], data không đổi và new is not data. Sau scale_in_place(data, 10), data là [10, 20, 30].",
       "scaled_copy không sửa list gốc (4 điểm). scale_in_place sửa list gốc và trả None (4 điểm). Có kiểm tra bằng is (2 điểm).",
       r'''def scaled_copy(items, k):
    """Trả về list mới gồm các phần tử của items nhân k. Không sửa items."""
    result = []
    for x in items:
        result.append(x * k)
    return result


def scale_in_place(items, k):
    """Nhân k từng phần tử của items ngay tại chỗ. Không trả về."""
    for i in range(len(items)):
        items[i] = items[i] * k


if __name__ == "__main__":
    data = [1, 2, 3]
    new = scaled_copy(data, 10)
    assert new == [10, 20, 30]
    assert data == [1, 2, 3]
    assert new is not data
    alias = data
    assert scale_in_place(data, 10) is None
    assert data == [10, 20, 30]
    assert alias is data
    print("OK")
'''),
    ex("mo_rong", "code",
       "Biểu thức [[0] * 3] * 3 tạo ra ba hàng cùng là một list. Viết make_grid(rows, cols, value) tạo bảng mà mỗi hàng là một list riêng, và deep_copy_2d(grid) sao chép bảng sao cho sửa bản sao không ảnh hưởng bản gốc. Chứng minh cả cái bẫy lẫn cách làm đúng.",
       "Tạo từng hàng trong vòng lặp để mỗi hàng là một object mới. Bản sao nông grid[:] chỉ tạo list ngoài mới, các hàng bên trong vẫn dùng chung.",
       "Bước 1: bad = [[0] * 3] * 3; gán bad[0][0] = 1 làm cả ba hàng thành [1, 0, 0] vì ba hàng là một object. Bước 2: make_grid lặp rows lần, mỗi lần append [value] * cols. Bước 3: deep_copy_2d lặp qua từng hàng và append row[:]. Bước 4: sửa bản sao rồi kiểm tra bản gốc không đổi; kiểm tra thêm rằng bản sao nông grid[:] thì có đổi.",
       "Minh hoạ đúng cái bẫy (2 điểm). make_grid tạo các hàng độc lập (3 điểm). deep_copy_2d độc lập với bản gốc (3 điểm). Chỉ ra được bản sao nông chưa đủ (2 điểm).",
       r'''def make_grid(rows, cols, value):
    """Trả về bảng rows x cols chứa value; mỗi hàng là một list riêng."""
    grid = []
    for r in range(rows):
        grid.append([value] * cols)
    return grid


def deep_copy_2d(grid):
    """Trả về bản sao của bảng hai chiều; các hàng cũng được sao chép."""
    result = []
    for row in grid:
        result.append(row[:])
    return result


if __name__ == "__main__":
    bad = [[0] * 3] * 3
    bad[0][0] = 1
    assert bad == [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
    assert bad[0] is bad[1]

    good = make_grid(3, 3, 0)
    good[0][0] = 1
    assert good == [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
    assert good[0] is not good[1]

    shallow = good[:]
    shallow[1][1] = 7
    assert good[1][1] == 7          # bản sao nông vẫn dùng chung hàng

    deep = deep_copy_2d(good)
    deep[2][2] = 9
    assert good[2][2] == 0
    print("OK")
'''),
    ],
    ["b = a và b = a[:] khác nhau thế nào?",
     "Khi nào a == b đúng nhưng a is b sai?",
     "Vì sao a[:] chưa đủ để sao chép một list chứa list?"]),

lesson(12, "lecture-12-list-comprehension-functions-as-objects-testing-debugging",
    "List Comprehension, Functions as Objects, Testing, Debugging",
    "List comprehension, đối số mặc định, testing và debugging", 4,
    "Viết được list comprehension, dùng được đối số mặc định và keyword, lập được bộ test để tìm lỗi.",
    ["Viết list comprehension có điều kiện lọc",
     "Khai báo và dùng default argument, keyword argument",
     "Thiết kế ca thử theo black-box và glass-box testing",
     "Khoanh vùng lỗi bằng cách in giá trị trung gian",
     "Phân biệt syntax error, runtime error và lỗi logic"],
    "Lecture 12: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "datastructures.html", "5.1.3. List Comprehensions",
        "Cú pháp đầy đủ của list comprehension, có ví dụ với điều kiện."),
     fr("The Python Tutorial", PYT + "controlflow.html", "4.9.1. Default Argument Values, 4.9.2. Keyword Arguments",
        "Quy tắc về giá trị mặc định và thứ tự đối số."),
    ],
    [("Finger Exercise Lecture 12", "Trang liệt kê file lời giải Finger Exercise của Lecture 12"),
     ("Problem Set 3", "Problem Set 3 và file code kèm theo")],
    [
    ex("nhan_biet", "code",
       "Viết ba hàm, mỗi hàm chỉ gồm một list comprehension: odd_squares(n) trả bình phương các số lẻ nhỏ hơn n; lengths(words) trả độ dài từng từ; long_upper(words) trả các từ dài hơn 3 ký tự, viết hoa.",
       "Dạng chung: [biểu_thức for biến in dãy if điều_kiện].",
       "Bước 1: odd_squares: [k * k for k in range(n) if k % 2 == 1]. Bước 2: lengths: [len(w) for w in words]. Bước 3: long_upper: [w.upper() for w in words if len(w) > 3]. Kiểm tra: odd_squares(10) là [1, 9, 25, 49, 81].",
       "Ba hàm đúng (2 điểm mỗi hàm). Mỗi hàm chỉ một biểu thức return (2 điểm). Viết lại được một hàm bằng vòng for để đối chiếu (2 điểm).",
       r'''def odd_squares(n):
    """Trả về list bình phương các số lẻ nhỏ hơn n."""
    return [k * k for k in range(n) if k % 2 == 1]


def lengths(words):
    """Trả về list độ dài của từng từ."""
    return [len(w) for w in words]


def long_upper(words):
    """Trả về list các từ dài hơn 3 ký tự, viết hoa."""
    return [w.upper() for w in words if len(w) > 3]


if __name__ == "__main__":
    assert odd_squares(10) == [1, 9, 25, 49, 81]
    assert odd_squares(0) == []
    words = ["data", "ai", "model", "gpu"]
    assert lengths(words) == [4, 2, 5, 3]
    assert long_upper(words) == ["DATA", "MODEL"]
    loop_version = []
    for k in range(10):
        if k % 2 == 1:
            loop_version.append(k * k)
    assert loop_version == odd_squares(10)
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm format_name(first, last, upper=False, sep=\" \") trả về họ tên ghép bằng sep; nếu upper là True thì viết hoa toàn bộ. Gọi hàm theo bốn cách: chỉ đối số vị trí, dùng một keyword, dùng hai keyword đảo thứ tự, và toàn keyword.",
       "Tham số có giá trị mặc định phải đứng sau tham số không có mặc định. Keyword argument có thể viết theo thứ tự bất kỳ.",
       "Bước 1: full = first + sep + last. Bước 2: nếu upper thì full = full.upper(). Bước 3: return full. Các lời gọi: format_name(\"Minh\", \"Phúc\") cho \"Minh Phúc\"; format_name(\"Minh\", \"Phúc\", upper=True) cho \"MINH PHÚC\"; format_name(\"Minh\", \"Phúc\", sep=\"_\", upper=True) cho \"MINH_PHÚC\"; format_name(last=\"Phúc\", first=\"Minh\") cho \"Minh Phúc\".",
       "Hàm đúng với cả bốn cách gọi (6 điểm). Giá trị mặc định đặt đúng vị trí (2 điểm). Giải thích được lời gọi nào dễ đọc hơn và vì sao (2 điểm).",
       r'''def format_name(first, last, upper=False, sep=" "):
    """Ghép first và last bằng sep. Nếu upper là True thì viết hoa toàn bộ."""
    full = first + sep + last
    if upper:
        full = full.upper()
    return full


if __name__ == "__main__":
    assert format_name("Minh", "Phúc") == "Minh Phúc"
    assert format_name("Minh", "Phúc", upper=True) == "MINH PHÚC"
    assert format_name("Minh", "Phúc", sep="_", upper=True) == "MINH_PHÚC"
    assert format_name(last="Phúc", first="Minh") == "Minh Phúc"
    print("OK")
'''),
    ex("mo_rong", "code",
       "Hàm median_buggy dưới đây sắp xếp list bằng L.sort() rồi trả L[len(L) // 2]. Nó có hai lỗi. Hãy viết một bảng ca thử black-box (một phần tử, số phần tử lẻ, số phần tử chẵn, có trùng, chưa sắp xếp), chạy để tìm ca thất bại, rồi viết hàm median đúng.",
       "Một lỗi nằm ở giá trị trả về, một lỗi là tác dụng phụ lên dữ liệu đầu vào. Ca thử nên kiểm tra cả list gốc sau khi gọi hàm.",
       "Bước 1: lập bảng ca thử gồm (đầu vào, kết quả mong đợi). Bước 2: chạy median_buggy trên bản sao của từng ca; ca có số phần tử chẵn sai vì hàm không lấy trung bình hai phần tử giữa. Bước 3: gọi median_buggy trên list gốc và thấy list bị sắp xếp lại. Bước 4: hàm đúng dùng sorted(L) để không sửa đầu vào, và khi độ dài chẵn trả (s[mid - 1] + s[mid]) / 2.",
       "Bảng ca thử phủ đủ năm nhóm (3 điểm). Chỉ ra được cả hai lỗi (4 điểm). Hàm median qua mọi ca và không sửa list gốc (3 điểm).",
       r'''def median_buggy(L):
    """Bản có lỗi, giữ lại để chạy thử."""
    L.sort()
    mid = len(L) // 2
    return L[mid]


def median(L):
    """Trả về trung vị của list số không rỗng. Không sửa L."""
    s = sorted(L)
    mid = len(s) // 2
    if len(s) % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2


CASES = [
    ([7], 7),
    ([3, 1, 2], 2),
    ([4, 1, 3, 2], 2.5),
    ([5, 5, 1, 5], 5),
    ([9, 2, 7, 4, 6], 6),
    ([10, 20], 15),
]


if __name__ == "__main__":
    buggy_failures = 0
    for data, want in CASES:
        if median_buggy(data[:]) != want:
            buggy_failures += 1
    assert buggy_failures >= 1                 # ca có số phần tử chẵn làm lộ lỗi

    original = [3, 1, 2]
    median_buggy(original)
    assert original != [3, 1, 2]               # lỗi thứ hai: sửa list gốc

    for data, want in CASES:
        before = data[:]
        assert median(data) == want
        assert data == before
    print("OK")
'''),
    ],
    ["Viết [x for x in range(5) if x != 2] bằng vòng for thì gồm mấy dòng?",
     "Black-box testing dựa vào đâu để chọn ca thử?",
     "Vì sao tham số có mặc định phải đứng sau tham số không có mặc định?"]),

lesson(13, "lecture-13-exceptions-assertions", "Exceptions, Assertions",
    "Exception và assertion", 4,
    "Xử lý được lỗi lúc chạy bằng try/except, chủ động báo lỗi bằng raise và ghi giả định bằng assert.",
    ["Đọc traceback để biết loại exception và dòng gây lỗi",
     "Bắt exception cụ thể bằng try/except",
     "Dùng else và finally trong khối try",
     "Báo lỗi dữ liệu bằng raise kèm thông điệp",
     "Dùng assert để kiểm tra giả định của người viết mã"],
    "Lecture 13: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "errors.html", "8.2. Exceptions, 8.3. Handling Exceptions, 8.4. Raising Exceptions",
        "Mô tả chính thức của try/except/else/finally và raise."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 7: Testing, debugging, exceptions, assertions (slides)",
        "Tóm tắt khi nào dùng exception, khi nào dùng assertion.")],
    [("Finger Exercise Lecture 13", "Finger Exercise của Lecture 13, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Nêu tên exception mà mỗi lệnh sau gây ra: int(\"abc\"); \"3\" + 3; [1, 2, 3][5]; 10 / 0; print(undefined_name). Sau đó viết mỗi lệnh trong một khối try/except bắt đúng loại để kiểm tra.",
       "Dòng cuối của traceback luôn ghi tên exception. ValueError là đúng type nhưng sai giá trị; TypeError là sai type.",
       "Bước 1: int(\"abc\") gây ValueError vì chuỗi không biểu diễn số. Bước 2: \"3\" + 3 gây TypeError vì không cộng được str với int. Bước 3: index 5 nằm ngoài list ba phần tử nên là IndexError. Bước 4: chia cho 0 gây ZeroDivisionError. Bước 5: tên chưa được gán gây NameError.",
       "Đúng tên exception của mỗi lệnh: 2 điểm, tối đa 10. Đạt khi được từ 8 điểm.",
       r'''try:
    int("abc")
except ValueError:
    print("ValueError")

try:
    "3" + 3
except TypeError:
    print("TypeError")

try:
    [1, 2, 3][5]
except IndexError:
    print("IndexError")

try:
    10 / 0
except ZeroDivisionError:
    print("ZeroDivisionError")

try:
    print(undefined_name)
except NameError:
    print("NameError")
''',
       expected="ValueError\nTypeError\nIndexError\nZeroDivisionError\nNameError"),
    ex("van_dung", "code",
       "Viết hàm parse_scores(text) nhận chuỗi các điểm cách nhau bằng dấu phẩy, ví dụ \"8.5, 7, abc, 11, -1, 9\". Hàm trả về tuple gồm list các điểm hợp lệ (số từ 0 đến 10) và list các mục bị loại (giữ nguyên dạng chuỗi). Chương trình không được dừng vì một mục sai.",
       "Tách bằng split(\",\"), bỏ khoảng trắng bằng strip(). Dùng try/except ValueError quanh float(); mục đổi được nhưng ngoài khoảng cũng bị loại.",
       "Bước 1: tạo valid và rejected rỗng. Bước 2: với mỗi mục sau khi strip, thử value = float(mục). Bước 3: nếu ValueError thì thêm mục vào rejected và continue. Bước 4: nếu 0 <= value <= 10 thì thêm vào valid, ngược lại thêm mục vào rejected. Với ví dụ: valid là [8.5, 7.0, 9.0], rejected là [\"abc\", \"11\", \"-1\"].",
       "Kết quả đúng với ví dụ (5 điểm). Chỉ bắt ValueError, không dùng except trống (3 điểm). Mục ngoài khoảng được ghi nhận, không bị bỏ qua lặng lẽ (2 điểm).",
       r'''def parse_scores(text):
    """Tách chuỗi điểm cách nhau bằng dấu phẩy. Trả về (list điểm hợp lệ, list mục bị loại)."""
    valid = []
    rejected = []
    for item in text.split(","):
        item = item.strip()
        try:
            value = float(item)
        except ValueError:
            rejected.append(item)
            continue
        if 0 <= value <= 10:
            valid.append(value)
        else:
            rejected.append(item)
    return (valid, rejected)


if __name__ == "__main__":
    valid, rejected = parse_scores("8.5, 7, abc, 11, -1, 9")
    assert valid == [8.5, 7.0, 9.0]
    assert rejected == ["abc", "11", "-1"]
    assert parse_scores("10,0") == ([10.0, 0.0], [])
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm average(values): nếu list rỗng thì raise ValueError với thông điệp \"danh sách rỗng\"; trước khi return, dùng assert kiểm tra kết quả nằm giữa giá trị nhỏ nhất và lớn nhất. Viết thêm safe_average(values, default) gọi average và trả default khi gặp ValueError. Giải thích vì sao một chỗ dùng raise, một chỗ dùng assert.",
       "raise dành cho dữ liệu đầu vào sai mà người gọi có thể gặp. assert dành cho điều mà người viết hàm tin là luôn đúng; nếu sai thì mã có lỗi.",
       "Bước 1: nếu len(values) == 0 thì raise ValueError(\"danh sách rỗng\"). Bước 2: result = sum(values) / len(values). Bước 3: assert min(values) <= result <= max(values). Bước 4: safe_average bọc lời gọi trong try/except ValueError và return default. List rỗng là tình huống của dữ liệu nên dùng raise; trung bình nằm ngoài khoảng chỉ xảy ra khi công thức bị viết sai nên dùng assert.",
       "average báo ValueError đúng thông điệp (3 điểm). Có assert hậu điều kiện (2 điểm). safe_average trả default (2 điểm). Giải thích được khác biệt raise và assert (3 điểm).",
       r'''def average(values):
    """Trả về trung bình cộng của list số. Raise ValueError nếu list rỗng."""
    if len(values) == 0:
        raise ValueError("danh sách rỗng")
    result = sum(values) / len(values)
    assert min(values) <= result <= max(values), "trung bình nằm ngoài khoảng dữ liệu"
    return result


def safe_average(values, default):
    """Như average nhưng trả về default khi list rỗng."""
    try:
        return average(values)
    except ValueError:
        return default


if __name__ == "__main__":
    assert average([2, 4, 9]) == 5
    caught = False
    try:
        average([])
    except ValueError as error:
        caught = True
        assert str(error) == "danh sách rỗng"
    assert caught
    assert safe_average([], 0.0) == 0.0
    assert safe_average([1, 2], 0.0) == 1.5
    print("OK")
'''),
    ],
    ["Vì sao nên bắt ValueError thay vì viết except trống?",
     "Khối finally chạy khi nào?",
     "Người dùng nhập sai dữ liệu: dùng assert hay raise?"]),

lesson(14, "lecture-14-dictionaries", "Dictionaries",
    "Dictionary", 4,
    "Dùng được dictionary để tra cứu theo key, đếm tần suất và gom nhóm dữ liệu.",
    ["Tạo dict, thêm, sửa, xoá cặp key-value",
     "Kiểm tra key bằng in và đọc an toàn bằng get",
     "Duyệt keys, values và items",
     "Nêu điều kiện để một object làm key được",
     "Dùng dict để đếm và gom nhóm"],
    "Lecture 14: lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "datastructures.html", "5.5. Dictionaries, 5.6. Looping Techniques",
        "Các thao tác chính trên dict và cách lặp qua items()."),
     fr("Kaggle Learn: Python", KAGGLE_PY, "Bài \"Strings and Dictionaries\". " + KAGGLE_CAVEAT,
        "Bài tập tương tác về các thao tác trên dict và string.", verified=False)],
    [("Finger Exercise Lecture 14", "Finger Exercise của Lecture 14 (hai câu), có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Tạo dict grades với \"Giải tích 1\": 7.5 và \"Đại số tuyến tính\": 8.0. Thêm \"Vật lý 1\": 6.5, sửa \"Giải tích 1\" thành 8.0. In số môn, kiểm tra \"Vật lý 1\" và \"Hoá học\" có trong dict không. Xoá \"Vật lý 1\", in từng môn kèm điểm, rồi dùng get để đọc \"Hoá học\" với giá trị thay thế \"chưa có điểm\".",
       "Thêm và sửa đều dùng cú pháp grades[key] = value. Đọc key không tồn tại bằng grades[key] sẽ gây KeyError; get thì không.",
       "Bước 1: tạo dict và gán hai lần để thêm, sửa. Bước 2: len(grades) là 3; \"Vật lý 1\" in grades là True; \"Hoá học\" in grades là False. Bước 3: del grades[\"Vật lý 1\"]. Bước 4: lặp for course, score in grades.items(). Bước 5: grades.get(\"Hoá học\", \"chưa có điểm\") trả chuỗi thay thế.",
       "Sáu dòng in đúng (6 điểm). Dùng items() để lặp (2 điểm). Dùng get thay cho truy cập trực tiếp ở bước cuối (2 điểm).",
       r'''grades = {"Giải tích 1": 7.5, "Đại số tuyến tính": 8.0}
grades["Vật lý 1"] = 6.5
grades["Giải tích 1"] = 8.0
print(len(grades))
print("Vật lý 1" in grades)
print("Hoá học" in grades)
del grades["Vật lý 1"]
for course, score in grades.items():
    print(course, score)
print(grades.get("Hoá học", "chưa có điểm"))
''',
       expected="3\nTrue\nFalse\nGiải tích 1 8.0\nĐại số tuyến tính 8.0\nchưa có điểm"),
    ex("van_dung", "code",
       "Viết letter_frequency(text) trả về dict đếm số lần xuất hiện của từng chữ cái (không phân biệt hoa thường, bỏ qua ký tự không phải chữ). Viết most_common(freq) trả về chữ cái xuất hiện nhiều nhất; nếu hoà thì lấy chữ đứng trước theo bảng chữ cái.",
       "Mẫu đếm: freq[ch] = freq.get(ch, 0) + 1. Với most_common, duyệt các key đã sắp xếp và chỉ cập nhật khi số đếm lớn hơn hẳn.",
       "Bước 1: lặp qua text.lower(); nếu ch.isalpha() thì tăng freq[ch]. Bước 2: most_common duyệt sorted(freq); giữ best và best_count; chỉ thay khi freq[ch] > best_count nên khi hoà chữ đứng trước được giữ. Với \"Machine Learning\": n xuất hiện 3 lần, nhiều nhất.",
       "letter_frequency đúng, bỏ qua khoảng trắng và hoa thường (5 điểm). most_common đúng cả khi hoà (3 điểm). Dùng get hoặc kiểm tra in để tránh KeyError (2 điểm).",
       r'''def letter_frequency(text):
    """Trả về dict: chữ cái (viết thường) -> số lần xuất hiện trong text."""
    freq = {}
    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq


def most_common(freq):
    """Trả về key có giá trị lớn nhất; nếu hoà, lấy key nhỏ hơn theo thứ tự chữ cái."""
    best = None
    best_count = 0
    for ch in sorted(freq):
        if freq[ch] > best_count:
            best = ch
            best_count = freq[ch]
    return best


if __name__ == "__main__":
    freq = letter_frequency("Machine Learning")
    assert freq["n"] == 3
    assert freq["a"] == 2
    assert freq["m"] == 1
    assert " " not in freq
    assert most_common(freq) == "n"
    assert most_common(letter_frequency("abab")) == "a"
    assert letter_frequency("123 !") == {}
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cho dict ánh xạ tên sinh viên sang lớp, ví dụ {\"An\": \"71CS1\", \"Bình\": \"71CS2\", \"Chi\": \"71CS1\"}. Viết group_by_class(students) trả về dict ánh xạ lớp sang list tên đã sắp xếp. Giải thích vì sao list không làm key được còn tuple thì được.",
       "Khi gặp một lớp lần đầu, tạo list rỗng cho lớp đó rồi mới append. Key của dict phải là object immutable.",
       "Bước 1: groups = {}. Bước 2: với mỗi name, cls trong students.items(): nếu cls chưa có trong groups thì groups[cls] = []; sau đó append name. Bước 3: sắp xếp từng list bằng sort(). Kết quả: {\"71CS1\": [\"An\", \"Chi\"], \"71CS2\": [\"Bình\"]}. List là mutable nên không hash được; tuple immutable thì hash được và dùng làm key được.",
       "Kết quả đúng với ví dụ và với dict rỗng (5 điểm). Mỗi list tên được sắp xếp (2 điểm). Giải thích đúng về key immutable (3 điểm).",
       r'''def group_by_class(students):
    """Nhận dict tên -> lớp. Trả về dict lớp -> list tên đã sắp xếp."""
    groups = {}
    for name, cls in students.items():
        if cls not in groups:
            groups[cls] = []
        groups[cls].append(name)
    for cls in groups:
        groups[cls].sort()
    return groups


if __name__ == "__main__":
    students = {"Chi": "71CS1", "Bình": "71CS2", "An": "71CS1"}
    assert group_by_class(students) == {"71CS1": ["An", "Chi"], "71CS2": ["Bình"]}
    assert group_by_class({}) == {}
    point_names = {(0, 0): "gốc toạ độ"}       # tuple làm key được
    assert point_names[(0, 0)] == "gốc toạ độ"
    try:
        bad = {[0, 0]: "gốc toạ độ"}            # list thì không
        raised = False
    except TypeError:
        raised = True
    assert raised
    print("OK")
'''),
    ],
    ["d[\"x\"] và d.get(\"x\") khác nhau thế nào khi không có key \"x\"?",
     "Vì sao list không làm key của dict được?",
     "Vòng for k in d lặp qua key hay value?"],
    video=False),
]
