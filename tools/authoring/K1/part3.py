from kit import lesson, ex, fr, PYT, TP, OCW6

LESSONS = [
lesson(15, "lecture-15-recursion", "Recursion",
    "Đệ quy", 4,
    "Viết được hàm đệ quy có base case và bước đệ quy, lần theo được chuỗi lời gọi.",
    ["Xác định base case và recursive step của một bài toán",
     "Lần theo chuỗi lời gọi và giá trị trả về",
     "Giải thích tính đúng bằng lập luận quy nạp",
     "So sánh lời giải đệ quy với lời giải lặp",
     "Nhận ra đệ quy không dừng do thiếu base case"],
    "Lecture 15: video, lecture notes và lecture code",
    [fr("Think Python, 3rd edition", TP + "chap05.html", "5.8. Recursion, 5.9. Stack diagrams for recursive functions, 5.10. Infinite recursion",
        "Sơ đồ stack cho thấy mỗi lời gọi có bộ biến riêng, và điều gì xảy ra khi thiếu base case."),
     fr("Think Python, 3rd edition", TP + "chap06.html", "6.6. Recursion with return values, 6.7. Leap of faith",
        "Cách tin vào lời gọi đệ quy khi viết hàm có giá trị trả về.")],
    [("Finger Exercise Lecture 15", "Finger Exercise của Lecture 15, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Viết hàm đệ quy sum_digits(n) trả về tổng các chữ số của số nguyên không âm n. Ghi rõ trong docstring đâu là base case, đâu là recursive step.",
       "Chữ số cuối là n % 10, phần còn lại là n // 10. Số chỉ có một chữ số thì tổng chính là nó.",
       "Bước 1: base case: n < 10 thì return n. Bước 2: recursive step: return n % 10 + sum_digits(n // 10). Bước 3: lần theo sum_digits(2027): 7 + sum_digits(202), rồi 2 + sum_digits(20), rồi 0 + sum_digits(2), base case trả 2. Cộng ngược lên được 11.",
       "Kết quả đúng với 2027, 0, 9 và 1000 (5 điểm). Không dùng vòng lặp hay str() (3 điểm). Docstring chỉ ra base case và recursive step (2 điểm).",
       r'''def sum_digits(n):
    """Tổng các chữ số của số nguyên không âm n.

    Base case: n có một chữ số thì trả về n.
    Recursive step: chữ số cuối cộng với tổng các chữ số của phần còn lại.
    """
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


if __name__ == "__main__":
    assert sum_digits(2027) == 11
    assert sum_digits(0) == 0
    assert sum_digits(9) == 9
    assert sum_digits(1000) == 1
    assert sum_digits(999999) == 54
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm đệ quy gcd(a, b) tìm ước chung lớn nhất của hai số nguyên không âm theo thuật toán Euclid: gcd(a, 0) = a và gcd(a, b) = gcd(b, a % b). Dùng nó để viết lcm(a, b) tính bội chung nhỏ nhất.",
       "Mỗi lời gọi đệ quy có đối số thứ hai nhỏ hơn hẳn, nên chắc chắn chạm base case.",
       "Bước 1: nếu b == 0 thì return a. Bước 2: return gcd(b, a % b). Bước 3: lần theo gcd(48, 18): gcd(18, 12), gcd(12, 6), gcd(6, 0), trả 6. Bước 4: lcm(a, b) = a * b // gcd(a, b); lcm(4, 6) = 12.",
       "gcd đúng với (48, 18), (17, 5), (10, 0) (5 điểm). lcm đúng (2 điểm). Giải thích được vì sao hàm chắc chắn dừng (3 điểm).",
       r'''def gcd(a, b):
    """Ước chung lớn nhất của hai số nguyên không âm a, b (không cùng bằng 0)."""
    if b == 0:
        return a
    return gcd(b, a % b)


def lcm(a, b):
    """Bội chung nhỏ nhất của hai số nguyên dương a, b."""
    return a * b // gcd(a, b)


if __name__ == "__main__":
    assert gcd(48, 18) == 6
    assert gcd(18, 48) == 6
    assert gcd(17, 5) == 1
    assert gcd(10, 0) == 10
    assert lcm(4, 6) == 12
    assert lcm(7, 3) == 21
    print("OK")
'''),
    ex("mo_rong", "code",
       "Một cầu thang có n bậc; mỗi bước được lên 1, 2 hoặc 3 bậc. Viết hàm đệ quy count_ways(n) trả về một tuple gồm số cách lên hết cầu thang và tổng số lời gọi hàm đã thực hiện. Chạy với n = 10 và n = 20, nhận xét về số lời gọi.",
       "Bước đầu tiên có ba lựa chọn, sau đó còn lại n - 1, n - 2 hoặc n - 3 bậc. Hai base case: n == 0 có đúng 1 cách (đã tới nơi), n < 0 có 0 cách.",
       "Bước 1: n < 0 trả (0, 1); n == 0 trả (1, 1). Bước 2: gọi đệ quy cho n - 1, n - 2, n - 3; cộng ba số cách; số lời gọi là 1 cộng tổng ba số lời gọi con. Bước 3: n = 10 có 274 cách; n = 20 có 121415 cách. Bước 4: số lời gọi ở n = 20 lên tới hàng trăm nghìn vì cùng một bài toán con bị tính lại rất nhiều lần; bài 16 sẽ khắc phục bằng memoization.",
       "Số cách đúng với n = 0 đến 5, 10 và 20 (5 điểm). Đếm đúng số lời gọi (2 điểm). Nhận xét nêu được nguyên nhân bùng nổ là tính lặp bài toán con (3 điểm).",
       r'''def count_ways(n):
    """Trả về (số cách lên n bậc với bước 1, 2 hoặc 3; số lời gọi hàm đã dùng)."""
    if n < 0:
        return (0, 1)
    if n == 0:
        return (1, 1)
    ways = 0
    calls = 1
    for step in (1, 2, 3):
        sub_ways, sub_calls = count_ways(n - step)
        ways += sub_ways
        calls += sub_calls
    return (ways, calls)


if __name__ == "__main__":
    expected = [1, 1, 2, 4, 7, 13]
    for n in range(6):
        assert count_ways(n)[0] == expected[n]
    assert count_ways(10)[0] == 274
    ways20, calls20 = count_ways(20)
    assert ways20 == 121415
    assert calls20 > ways20            # số lời gọi còn nhiều hơn cả số cách
    assert count_ways(10)[1] < calls20
    print("OK")
'''),
    ],
    ["Điều gì xảy ra nếu hàm đệ quy không có base case?",
     "Trong sum_digits(305), có bao nhiêu lời gọi hàm?",
     "Vì sao gcd(a, b) chắc chắn dừng?"]),

lesson(16, "lecture-16-recursion-on-non-numerics", "Recursion on Non-Numerics",
    "Đệ quy trên string, list và memoization", 4.5,
    "Viết được hàm đệ quy trên string và list lồng nhau, và tăng tốc đệ quy bằng memoization với dict.",
    ["Viết đệ quy trên string bằng cách tách ký tự đầu",
     "Viết đệ quy trên list lồng nhau",
     "Nhận ra bài toán con bị tính lặp",
     "Lưu kết quả bài toán con vào dict (memoization)",
     "So sánh số lời gọi trước và sau khi memoize"],
    "Lecture 16: video, lecture notes và lecture code",
    [fr("Think Python, 3rd edition", TP + "chap06.html", "6.8. Fibonacci, 6.9. Checking types",
        "Ví dụ đệ quy hai nhánh và cách kiểm tra type của đối số trước khi đệ quy."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 6: Recursion, dictionaries (slides)",
        "Phần cuối bộ slide trình bày memoization bằng dict.")],
    [("Finger Exercise Lecture 16", "Finger Exercise của Lecture 16, có file lời giải của nguồn"),
     ("Problem Set 4", "Problem Set 4 và file code kèm theo")],
    [
    ex("nhan_biet", "code",
       "Viết hàm đệ quy count_char_rec(s, ch) đếm số lần ký tự ch xuất hiện trong chuỗi s, không dùng vòng lặp và không dùng s.count.",
       "Chuỗi rỗng là base case. Với chuỗi khác rỗng, xét ký tự đầu s[0] rồi đệ quy trên phần còn lại s[1:].",
       "Bước 1: nếu s == \"\" thì return 0. Bước 2: first = 1 nếu s[0] == ch, ngược lại 0. Bước 3: return first + count_char_rec(s[1:], ch). Lần theo với (\"aba\", \"a\"): 1 + (0 + (1 + 0)) = 2.",
       "Đúng với chuỗi rỗng, không có ký tự khớp, nhiều ký tự khớp (6 điểm). Không có vòng lặp (2 điểm). Chỉ ra được base case (2 điểm).",
       r'''def count_char_rec(s, ch):
    """Đếm số lần ký tự ch xuất hiện trong s bằng đệ quy."""
    if s == "":
        return 0
    first = 1 if s[0] == ch else 0
    return first + count_char_rec(s[1:], ch)


if __name__ == "__main__":
    assert count_char_rec("", "a") == 0
    assert count_char_rec("aba", "a") == 2
    assert count_char_rec("python", "z") == 0
    assert count_char_rec("mississippi", "s") == 4
    print("OK")
'''),
    ex("van_dung", "code",
       "Cho list có thể chứa số hoặc list khác lồng bên trong với độ sâu bất kỳ, ví dụ [1, [2, 3], [4, [5, [6]]]]. Viết nested_sum(items) trả về tổng mọi số, và max_depth(items) trả về độ sâu lồng lớn nhất (list phẳng có độ sâu 1).",
       "Dùng isinstance(x, list) để biết phần tử là list hay số. Gặp list thì gọi đệ quy trên chính phần tử đó.",
       "Bước 1: nested_sum lặp qua items; phần tử là list thì cộng nested_sum(phần tử), là số thì cộng trực tiếp. Bước 2: max_depth giữ deepest = 0; với mỗi phần tử là list, cập nhật deepest bằng max_depth của nó nếu lớn hơn; cuối cùng return 1 + deepest. Với ví dụ: tổng 21, độ sâu 4.",
       "nested_sum đúng với list phẳng, lồng sâu và list rỗng (5 điểm). max_depth đúng (3 điểm). Vòng lặp chỉ đi qua một tầng, tầng sâu hơn do đệ quy xử lý (2 điểm).",
       r'''def nested_sum(items):
    """Tổng mọi số trong list có thể lồng nhau."""
    total = 0
    for x in items:
        if isinstance(x, list):
            total += nested_sum(x)
        else:
            total += x
    return total


def max_depth(items):
    """Độ sâu lồng lớn nhất của list; list không chứa list nào có độ sâu 1."""
    deepest = 0
    for x in items:
        if isinstance(x, list):
            depth = max_depth(x)
            if depth > deepest:
                deepest = depth
    return 1 + deepest


if __name__ == "__main__":
    data = [1, [2, 3], [4, [5, [6]]]]
    assert nested_sum(data) == 21
    assert max_depth(data) == 4
    assert nested_sum([]) == 0
    assert max_depth([]) == 1
    assert nested_sum([1, 2, 3]) == 6
    assert max_depth([1, 2, 3]) == 1
    assert nested_sum([[[[10]]]]) == 10
    print("OK")
'''),
    ex("mo_rong", "code",
       "Quay lại bài cầu thang ở bài 15 (mỗi bước lên 1, 2 hoặc 3 bậc). Viết count_ways_memo(n, memo) dùng dict memo để mỗi bài toán con chỉ tính một lần. Tính số cách với n = 30, kiểm tra bằng một hàm lặp count_ways_loop(n), và cho biết dict lưu bao nhiêu kết quả.",
       "Trước khi tính, kiểm tra n đã có trong memo chưa. Sau khi tính xong, ghi kết quả vào memo rồi mới return.",
       "Bước 1: n < 0 trả 0; n == 0 trả 1. Bước 2: nếu n in memo thì return memo[n]. Bước 3: tính tổng ba lời gọi đệ quy, gán memo[n], return. Bước 4: count_ways_loop giữ ba giá trị gần nhất và cập nhật dần. Kết quả n = 30 là 53798080 ở cả hai cách; memo chỉ chứa 30 key (từ 1 đến 30) thay cho hàng trăm triệu lời gọi nếu không memoize.",
       "Kết quả 53798080 (4 điểm). Hàm lặp cho cùng kết quả với mọi n từ 0 đến 30 (3 điểm). Nêu được số key trong memo và ý nghĩa của nó (3 điểm).",
       r'''def count_ways_memo(n, memo):
    """Số cách lên n bậc với bước 1, 2 hoặc 3; memo là dict lưu kết quả đã tính."""
    if n < 0:
        return 0
    if n == 0:
        return 1
    if n in memo:
        return memo[n]
    result = (count_ways_memo(n - 1, memo)
              + count_ways_memo(n - 2, memo)
              + count_ways_memo(n - 3, memo))
    memo[n] = result
    return result


def count_ways_loop(n):
    """Cùng bài toán, tính bằng vòng lặp để đối chiếu."""
    a, b, c = 0, 0, 1          # số cách của n-3, n-2, n-1 so với bậc đang xét
    for i in range(n):
        a, b, c = b, c, a + b + c
    return c


if __name__ == "__main__":
    memo = {}
    assert count_ways_memo(30, memo) == 53798080
    assert len(memo) == 30
    for n in range(31):
        assert count_ways_memo(n, {}) == count_ways_loop(n)
    assert count_ways_memo(10, {}) == 274
    print("OK")
'''),
    ],
    ["Memoization đổi cái gì lấy cái gì?",
     "Vì sao dùng dict chứ không dùng list để làm memo trong trường hợp tổng quát?",
     "s[1:] của chuỗi một ký tự là gì?"]),

lesson(17, "lecture-17-python-classes", "Python Classes",
    "Class: data abstraction, instance và method", 4,
    "Định nghĩa được class có __init__ và method, tạo instance và dùng chúng như một kiểu dữ liệu mới.",
    ["Định nghĩa class với __init__ và data attribute",
     "Giải thích vai trò của self",
     "Viết method và gọi bằng dấu chấm",
     "Phân biệt class với instance",
     "Che giấu cách lưu dữ liệu sau các method (data abstraction)"],
    "Lecture 17: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "classes.html", "9.3. A First Look at Classes (9.3.1 đến 9.3.4)",
        "Cú pháp class, class object, instance object và method object theo tài liệu chính thức."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 8: Object-oriented programming (slides)",
        "Phần mở đầu giải thích vì sao gom dữ liệu và thao tác vào một object.")],
    [("Finger Exercise Lecture 17", "Finger Exercise của Lecture 17, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Định nghĩa class Thermometer lưu một nhiệt độ theo độ C. Class có method to_fahrenheit() trả về nhiệt độ theo độ F (F = C · 9 / 5 + 32) và is_freezing() trả True khi nhiệt độ từ 0 độ C trở xuống. Tạo hai instance và gọi các method.",
       "__init__(self, celsius) gán self.celsius = celsius. Mọi method đều nhận self là tham số đầu.",
       "Bước 1: trong __init__, lưu celsius vào self.celsius. Bước 2: to_fahrenheit trả self.celsius * 9 / 5 + 32. Bước 3: is_freezing trả self.celsius <= 0. Bước 4: Thermometer(100).to_fahrenheit() là 212.0; Thermometer(-5).is_freezing() là True. Hai instance giữ hai giá trị độc lập.",
       "Class có __init__ và hai method đúng (6 điểm). Hai instance không ảnh hưởng nhau (2 điểm). Giải thích được self là gì (2 điểm).",
       r'''class Thermometer:
    """Một nhiệt độ đo theo độ C."""

    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def is_freezing(self):
        return self.celsius <= 0


if __name__ == "__main__":
    boiling = Thermometer(100)
    cold = Thermometer(-5)
    assert boiling.to_fahrenheit() == 212
    assert cold.to_fahrenheit() == 23
    assert cold.is_freezing()
    assert not boiling.is_freezing()
    assert Thermometer(0).is_freezing()
    assert boiling.celsius == 100 and cold.celsius == -5
    print("OK")
'''),
    ex("van_dung", "code",
       "Định nghĩa class Student có tên và một dict điểm theo môn. Các method: add_score(course, score) ghi điểm (ghi đè nếu môn đã có); average() trả điểm trung bình, raise ValueError nếu chưa có điểm nào; best_course() trả tên môn điểm cao nhất.",
       "Tạo dict rỗng trong __init__, không khai báo ở mức class. Dùng self.scores.values() và items() để tính.",
       "Bước 1: __init__ gán self.name và self.scores = {}. Bước 2: add_score gán self.scores[course] = score. Bước 3: average kiểm tra dict rỗng thì raise, ngược lại trả sum(values) / len. Bước 4: best_course duyệt items(), giữ môn có điểm lớn nhất. Với điểm 7.5, 8.0, 6.5 trung bình là 7.333..., môn tốt nhất là môn có 8.0.",
       "Ba method đúng (6 điểm). ValueError khi chưa có điểm (2 điểm). Dict điểm thuộc về từng instance (2 điểm).",
       r'''class Student:
    """Sinh viên với điểm theo từng môn."""

    def __init__(self, name):
        self.name = name
        self.scores = {}

    def add_score(self, course, score):
        self.scores[course] = score

    def average(self):
        if len(self.scores) == 0:
            raise ValueError("chưa có điểm")
        return sum(self.scores.values()) / len(self.scores)

    def best_course(self):
        best = None
        for course, score in self.scores.items():
            if best is None or score > self.scores[best]:
                best = course
        return best


if __name__ == "__main__":
    s = Student("Phúc")
    try:
        s.average()
        raised = False
    except ValueError:
        raised = True
    assert raised
    s.add_score("Giải tích 1", 7.5)
    s.add_score("Đại số tuyến tính", 8.0)
    s.add_score("Vật lý 1", 6.5)
    assert abs(s.average() - 22 / 3) < 1e-9
    assert s.best_course() == "Đại số tuyến tính"
    s.add_score("Vật lý 1", 9.0)
    assert s.best_course() == "Vật lý 1"
    other = Student("An")
    assert other.scores == {}
    print("OK")
'''),
    ex("mo_rong", "code",
       "Định nghĩa class Stack với push(item), pop() (raise IndexError khi rỗng), peek() và is_empty(). Bên ngoài chỉ dùng các method, không đụng trực tiếp vào list bên trong. Dùng Stack để viết hàm balanced(text) kiểm tra các dấu ngoặc (), [], {} trong text có cân bằng không.",
       "Gặp ngoặc mở thì push. Gặp ngoặc đóng thì stack phải khác rỗng và phần tử lấy ra phải là ngoặc mở tương ứng. Cuối cùng stack phải rỗng.",
       "Bước 1: Stack giữ self._items = []; push dùng append, pop dùng pop của list sau khi kiểm tra rỗng. Bước 2: balanced tạo dict pairs ánh xạ ngoặc đóng sang ngoặc mở. Bước 3: duyệt từng ký tự: ngoặc mở thì push; ngoặc đóng thì nếu stack rỗng hoặc pop() khác pairs[ch] thì return False. Bước 4: return stack.is_empty(). \"([]{})\" cân bằng; \"([)]\" và \"((\" thì không.",
       "Stack đúng, pop trên stack rỗng báo IndexError (4 điểm). balanced đúng với các ca cân bằng, sai thứ tự, thiếu ngoặc đóng, thừa ngoặc đóng (4 điểm). balanced chỉ dùng method của Stack (2 điểm).",
       r'''class Stack:
    """Ngăn xếp: vào sau, ra trước."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("stack rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("stack rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0


def balanced(text):
    """Trả về True nếu các dấu ngoặc (), [], {} trong text cân bằng."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    try:
        s.pop()
        raised = False
    except IndexError:
        raised = True
    assert raised
    assert balanced("([]{})")
    assert balanced("f(a[0]) + {x: (1, 2)}")
    assert not balanced("([)]")
    assert not balanced("((")
    assert not balanced(")")
    assert balanced("")
    print("OK")
'''),
    ],
    ["self trong một method trỏ tới cái gì?",
     "Điều gì xảy ra nếu khai báo scores = {} ở mức class thay vì trong __init__?",
     "Vì sao bên ngoài không nên truy cập trực tiếp _items của Stack?"]),

lesson(18, "lecture-18-more-python-class-methods", "More Python Class Methods",
    "Dunder method", 4,
    "Định nghĩa được các dunder method để object in ra đẹp, so sánh được và dùng được với toán tử.",
    ["Định nghĩa __str__ để kiểm soát cách in object",
     "Nạp chồng toán tử bằng __add__, __sub__, __mul__",
     "Định nghĩa __eq__ và __lt__ để so sánh và sắp xếp",
     "Trả về instance mới thay vì sửa self trong toán tử",
     "Giải thích vì sao print(obj) gọi __str__"],
    "Lecture 18: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "classes.html", "9.3.5. Class and Instance Variables, 9.7. Odds and Ends",
        "Củng cố khác biệt giữa biến của class và của instance trước khi thêm dunder method."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 8: Object-oriented programming (slides)",
        "Nửa sau bộ slide minh hoạ __str__ và nạp chồng toán tử trên một class số học.")],
    [("Finger Exercise Lecture 18", "Finger Exercise của Lecture 18, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Định nghĩa class Money lưu một số tiền nguyên (đồng). Viết __str__ sao cho print(Money(1250000)) in ra: 1.250.000 đ.",
       "f\"{n:,}\" chèn dấu phẩy phân cách hàng nghìn; thay dấu phẩy bằng dấu chấm bằng replace.",
       "Bước 1: __init__ lưu self.amount. Bước 2: __str__ trả f\"{self.amount:,}\".replace(\",\", \".\") + \" đ\". Bước 3: print gọi str(obj), và str gọi __str__. Money(500) in ra 500 đ; Money(1250000) in ra 1.250.000 đ.",
       "Chuỗi đúng với số nhỏ hơn 1000, số hàng triệu và số 0 (6 điểm). __str__ return chuỗi, không print bên trong (2 điểm). Giải thích được vì sao print dùng __str__ (2 điểm).",
       r'''class Money:
    """Một số tiền nguyên tính bằng đồng."""

    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"{self.amount:,}".replace(",", ".") + " đ"


if __name__ == "__main__":
    assert str(Money(1250000)) == "1.250.000 đ"
    assert str(Money(500)) == "500 đ"
    assert str(Money(0)) == "0 đ"
    assert f"Học phí: {Money(15000000)}" == "Học phí: 15.000.000 đ"
    print("OK")
'''),
    ex("van_dung", "code",
       "Định nghĩa class Vector2D với toạ độ x, y. Hỗ trợ v + w, v - w, v * k (k là số), v == w, str(v) dạng (x, y), và method length(). Các toán tử phải trả về Vector2D mới, không sửa vector gốc.",
       "__add__(self, other) được gọi khi viết v + w. Trả về Vector2D(self.x + other.x, self.y + other.y).",
       "Bước 1: __init__ lưu x, y. Bước 2: __add__, __sub__ trả vector mới từ từng toạ độ. Bước 3: __mul__(self, k) trả Vector2D(self.x * k, self.y * k). Bước 4: __eq__ so sánh cả hai toạ độ. Bước 5: __str__ trả f\"({self.x}, {self.y})\". Bước 6: length trả (x² + y²) ** 0.5. Kiểm tra: (1, 2) + (3, 4) là (4, 6); độ dài của (3, 4) là 5.0.",
       "Bốn toán tử và __str__ đúng (6 điểm). Vector gốc không đổi sau phép toán (2 điểm). length đúng (2 điểm).",
       r'''class Vector2D:
    """Vector hai chiều."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        return Vector2D(self.x * k, self.y * k)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def length(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5


if __name__ == "__main__":
    v = Vector2D(1, 2)
    w = Vector2D(3, 4)
    assert v + w == Vector2D(4, 6)
    assert w - v == Vector2D(2, 2)
    assert v * 3 == Vector2D(3, 6)
    assert str(v) == "(1, 2)"
    assert w.length() == 5.0
    assert v == Vector2D(1, 2) and (v.x, v.y) == (1, 2)   # v không bị sửa
    assert not (v == w)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Định nghĩa class Duration lưu một khoảng thời gian tính bằng phút (không âm, nếu âm thì raise ValueError). Hỗ trợ: cộng hai Duration, so sánh ==, so sánh <, và str dạng 1h 30m. Sau đó sắp xếp một list Duration bằng sorted() mà không truyền key.",
       "sorted() chỉ cần __lt__ để so sánh hai phần tử. Giờ là minutes // 60, phút lẻ là minutes % 60.",
       "Bước 1: __init__ kiểm tra minutes < 0 thì raise ValueError; lưu self.minutes. Bước 2: __add__ trả Duration(self.minutes + other.minutes). Bước 3: __eq__ và __lt__ so sánh thuộc tính minutes. Bước 4: __str__ trả f\"{self.minutes // 60}h {self.minutes % 60}m\". Bước 5: sorted([Duration(90), Duration(30), Duration(60)]) cho thứ tự 30, 60, 90 phút vì sorted gọi __lt__.",
       "Cộng, ==, < và str đúng (6 điểm). ValueError với số âm (2 điểm). sorted hoạt động không cần key (2 điểm).",
       r'''class Duration:
    """Khoảng thời gian tính bằng phút, không âm."""

    def __init__(self, minutes):
        if minutes < 0:
            raise ValueError("số phút phải không âm")
        self.minutes = minutes

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)

    def __eq__(self, other):
        return self.minutes == other.minutes

    def __lt__(self, other):
        return self.minutes < other.minutes

    def __str__(self):
        return f"{self.minutes // 60}h {self.minutes % 60}m"


if __name__ == "__main__":
    assert str(Duration(90)) == "1h 30m"
    assert str(Duration(59)) == "0h 59m"
    total = Duration(45) + Duration(50)
    assert total == Duration(95)
    assert str(total) == "1h 35m"
    assert Duration(30) < Duration(31)
    ordered = sorted([Duration(90), Duration(30), Duration(60)])
    assert [d.minutes for d in ordered] == [30, 60, 90]
    try:
        Duration(-1)
        raised = False
    except ValueError:
        raised = True
    assert raised
    print("OK")
'''),
    ],
    ["Lệnh print(obj) gọi method nào của obj?",
     "v + w được Python dịch thành lời gọi method nào?",
     "Vì sao __add__ nên trả về object mới?"]),

lesson(19, "lecture-19-inheritance", "Inheritance",
    "Kế thừa", 4,
    "Tạo được subclass kế thừa và ghi đè method của superclass, dùng được đa hình qua một giao diện chung.",
    ["Khai báo subclass và gọi super().__init__",
     "Ghi đè (override) method của superclass",
     "Dùng lại method của superclass qua super()",
     "Kiểm tra quan hệ bằng isinstance",
     "Gọi cùng một method trên các object thuộc class khác nhau"],
    "Lecture 19: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "classes.html", "9.5. Inheritance",
        "Quy tắc tìm method qua chuỗi kế thừa và cách gọi method của class cha."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 9: Python classes and inheritance (slides)",
        "Sơ đồ phân cấp class và ví dụ override từng bước.")],
    [("Finger Exercise Lecture 19", "Finger Exercise 19, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Định nghĩa class Sensor có tên, method read() raise NotImplementedError, và method describe() trả chuỗi \"<tên>: <giá trị đọc>\". Tạo hai subclass TemperatureSensor và HumiditySensor, mỗi class nhận một giá trị đo trong __init__ và ghi đè read(). Kiểm tra describe() của subclass dùng read() của chính nó.",
       "Subclass gọi super().__init__(name) để superclass lưu tên. describe chỉ viết một lần ở Sensor.",
       "Bước 1: Sensor.__init__ lưu name; read raise NotImplementedError; describe trả f\"{self.name}: {self.read()}\". Bước 2: TemperatureSensor.__init__(name, celsius) gọi super().__init__(name) rồi lưu celsius; read trả f\"{celsius} °C\". Bước 3: HumiditySensor tương tự với phần trăm. Bước 4: describe() của mỗi subclass gọi self.read(), và self là instance của subclass nên bản read đã ghi đè được dùng.",
       "Hai subclass đúng (4 điểm). describe không bị viết lại trong subclass (3 điểm). Gọi read trên Sensor gốc báo NotImplementedError (1 điểm). isinstance đúng (2 điểm).",
       r'''class Sensor:
    """Cảm biến chung; subclass phải ghi đè read()."""

    def __init__(self, name):
        self.name = name

    def read(self):
        raise NotImplementedError

    def describe(self):
        return f"{self.name}: {self.read()}"


class TemperatureSensor(Sensor):
    def __init__(self, name, celsius):
        super().__init__(name)
        self.celsius = celsius

    def read(self):
        return f"{self.celsius} °C"


class HumiditySensor(Sensor):
    def __init__(self, name, percent):
        super().__init__(name)
        self.percent = percent

    def read(self):
        return f"{self.percent} %"


if __name__ == "__main__":
    t = TemperatureSensor("Phòng máy", 27.5)
    h = HumiditySensor("Phòng máy", 60)
    assert t.describe() == "Phòng máy: 27.5 °C"
    assert h.describe() == "Phòng máy: 60 %"
    assert isinstance(t, Sensor) and isinstance(t, TemperatureSensor)
    assert not isinstance(t, HumiditySensor)
    try:
        Sensor("chung").read()
        raised = False
    except NotImplementedError:
        raised = True
    assert raised
    print("OK")
'''),
    ex("van_dung", "code",
       "Định nghĩa class Account có chủ tài khoản và số dư, với deposit(amount), withdraw(amount) (raise ValueError nếu rút quá số dư) và __str__. Định nghĩa SavingsAccount kế thừa Account, thêm lãi suất năm và method add_interest() cộng lãi một năm vào số dư; __str__ của nó dùng lại __str__ của Account rồi nối thêm lãi suất.",
       "Trong subclass, super().__str__() trả về chuỗi do Account tạo; chỉ việc nối thêm phần mới.",
       "Bước 1: Account lưu owner, balance; deposit cộng; withdraw kiểm tra rồi trừ; __str__ trả f\"{owner}: {balance}\". Bước 2: SavingsAccount.__init__(owner, balance, rate) gọi super().__init__(owner, balance) và lưu rate. Bước 3: add_interest gọi self.deposit(self.balance * self.rate). Bước 4: __str__ trả super().__str__() + f\" (lãi {rate * 100}%/năm)\". Với số dư 1000 và lãi 0.05, sau một năm là 1050.0.",
       "Account đúng, kể cả ValueError (4 điểm). SavingsAccount dùng super().__init__ và super().__str__ (4 điểm). add_interest dùng lại deposit (2 điểm).",
       r'''class Account:
    """Tài khoản có chủ và số dư."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("số dư không đủ")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}: {self.balance}"


class SavingsAccount(Account):
    """Tài khoản tiết kiệm có lãi suất năm."""

    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        self.deposit(self.balance * self.rate)

    def __str__(self):
        return super().__str__() + f" (lãi {self.rate * 100}%/năm)"


if __name__ == "__main__":
    a = Account("An", 500)
    a.deposit(200)
    a.withdraw(100)
    assert a.balance == 600
    assert str(a) == "An: 600"
    try:
        a.withdraw(10000)
        raised = False
    except ValueError:
        raised = True
    assert raised and a.balance == 600
    s = SavingsAccount("Bình", 1000, 0.05)
    s.add_interest()
    assert s.balance == 1050.0
    assert str(s) == "Bình: 1050.0 (lãi 5.0%/năm)"
    s.withdraw(50)                    # method kế thừa
    assert s.balance == 1000.0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Thiết kế bộ chấm bài kiểm tra: class Question có nội dung và số điểm, method check(answer) do subclass định nghĩa. Ba subclass: MultipleChoice (đáp án là chỉ số lựa chọn đúng), TrueFalse (đáp án là True hoặc False), ShortAnswer (chấp nhận một trong các chuỗi cho trước, không phân biệt hoa thường và khoảng trắng đầu cuối). Viết hàm grade(questions, answers) trả về tổng điểm mà không cần biết từng câu thuộc loại nào.",
       "grade chỉ gọi q.check(a) cho từng cặp. Mỗi subclass tự quyết định thế nào là đúng.",
       "Bước 1: Question.__init__ lưu prompt, points; check raise NotImplementedError. Bước 2: MultipleChoice lưu choices và correct_index; check so sánh answer với correct_index. Bước 3: TrueFalse lưu correct; check so sánh answer is correct. Bước 4: ShortAnswer lưu list accepted đã chuẩn hoá; check chuẩn hoá answer bằng strip().lower() rồi kiểm tra in. Bước 5: grade lặp qua chỉ số, cộng q.points khi q.check(answer) đúng. Thêm loại câu hỏi mới không cần sửa grade.",
       "Ba subclass chấm đúng (5 điểm). grade không chứa isinstance hay if theo loại câu hỏi (3 điểm). ShortAnswer chuẩn hoá chuỗi (2 điểm).",
       r'''class Question:
    """Câu hỏi chung; subclass định nghĩa check(answer)."""

    def __init__(self, prompt, points):
        self.prompt = prompt
        self.points = points

    def check(self, answer):
        raise NotImplementedError


class MultipleChoice(Question):
    def __init__(self, prompt, choices, correct_index, points=1):
        super().__init__(prompt, points)
        self.choices = choices
        self.correct_index = correct_index

    def check(self, answer):
        return answer == self.correct_index


class TrueFalse(Question):
    def __init__(self, prompt, correct, points=1):
        super().__init__(prompt, points)
        self.correct = correct

    def check(self, answer):
        return answer is self.correct


class ShortAnswer(Question):
    def __init__(self, prompt, accepted, points=1):
        super().__init__(prompt, points)
        self.accepted = [a.strip().lower() for a in accepted]

    def check(self, answer):
        return answer.strip().lower() in self.accepted


def grade(questions, answers):
    """Tổng điểm của các câu trả lời đúng; answers[i] là câu trả lời cho questions[i]."""
    total = 0
    for i in range(len(questions)):
        if questions[i].check(answers[i]):
            total += questions[i].points
    return total


if __name__ == "__main__":
    quiz = [
        MultipleChoice("7 // 2 bằng?", ["3.5", "3", "4"], 1, points=2),
        TrueFalse("List là immutable.", False),
        ShortAnswer("Từ khoá định nghĩa hàm?", ["def"], points=2),
    ]
    assert grade(quiz, [1, False, "  DEF "]) == 5
    assert grade(quiz, [0, False, "def"]) == 3
    assert grade(quiz, [2, True, "function"]) == 0
    print("OK")
'''),
    ],
    ["super().__init__(...) dùng để làm gì?",
     "Khi subclass và superclass cùng có method read, bản nào được gọi?",
     "isinstance(x, Sensor) đúng với instance của những class nào?"]),

lesson(20, "lecture-20-fitness-tracker-object-oriented-programming-example",
    "Fitness Tracker Object-Oriented Programming Example",
    "Thiết kế một chương trình hướng đối tượng hoàn chỉnh", 4.5,
    "Thiết kế được một nhóm class phối hợp với nhau, dùng class variable và mở rộng bằng kế thừa mà không sửa mã cũ.",
    ["Phân biệt class variable với instance variable",
     "Thiết kế class chứa các object của class khác",
     "Chọn thuộc tính nào lưu, thuộc tính nào tính khi cần",
     "Mở rộng chương trình bằng subclass mới",
     "Viết ca thử cho từng method của class"],
    "Lecture 20: lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "classes.html", "9.3.5. Class and Instance Variables",
        "Ví dụ chính thức về lỗi dùng chung một list ở mức class."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 9: Python classes and inheritance (slides)",
        "Phần cuối nói về class variable và cách dùng nó để đánh số instance.")],
    [("Finger Exercise Lecture 20", "Finger Exercise của Lecture 20, có file lời giải của nguồn"),
     ("Problem Set 5", "Problem Set 5 và file code kèm theo")],
    [
    ex("nhan_biet", "code",
       "Định nghĩa class Ticket có class variable next_id bắt đầu từ 1. Mỗi Ticket mới nhận id bằng next_id hiện tại, rồi next_id tăng 1. Tạo ba ticket và kiểm tra id của chúng cùng giá trị Ticket.next_id.",
       "Trong __init__, đọc và ghi class variable qua tên class: Ticket.next_id. Gán self.next_id sẽ tạo một instance variable mới.",
       "Bước 1: khai báo next_id = 1 ngay dưới dòng class. Bước 2: trong __init__, gán self.id = Ticket.next_id rồi Ticket.next_id += 1. Bước 3: ba ticket có id 1, 2, 3; Ticket.next_id là 4. Class variable dùng chung cho mọi instance, còn id là riêng của từng instance.",
       "Ba id đúng và next_id là 4 (6 điểm). Cập nhật qua Ticket.next_id, không qua self (2 điểm). Giải thích được khác biệt hai loại biến (2 điểm).",
       r'''class Ticket:
    """Phiếu yêu cầu có số thứ tự tăng dần."""

    next_id = 1

    def __init__(self, title):
        self.title = title
        self.id = Ticket.next_id
        Ticket.next_id += 1


if __name__ == "__main__":
    a = Ticket("Sửa lỗi đăng nhập")
    b = Ticket("Thêm trang tiến độ")
    c = Ticket("Viết README")
    assert (a.id, b.id, c.id) == (1, 2, 3)
    assert Ticket.next_id == 4
    assert a.next_id == 4          # đọc qua instance vẫn thấy class variable
    print("OK")
'''),
    ex("van_dung", "code",
       "Thiết kế hai class: Task có title, minutes và trạng thái done (mặc định False); StudyPlan chứa nhiều Task với các method add(task), total_minutes(), remaining_minutes() (chỉ tính task chưa xong), mark_done(title) (raise ValueError nếu không có task đó) và __len__.",
       "StudyPlan giữ một list Task trong __init__. remaining_minutes là giá trị tính từ list mỗi lần gọi, không lưu sẵn.",
       "Bước 1: Task.__init__ lưu title, minutes, done = False. Bước 2: StudyPlan.__init__ tạo self.tasks = []. Bước 3: add append; total_minutes cộng minutes của mọi task; remaining_minutes chỉ cộng task chưa done. Bước 4: mark_done duyệt tìm task theo title, đặt done = True rồi return; hết vòng lặp mà không thấy thì raise ValueError. Bước 5: __len__ trả len(self.tasks). Tính remaining mỗi lần gọi giúp nó không bao giờ lệch với trạng thái thật.",
       "Các method đúng (6 điểm). ValueError khi title không tồn tại (2 điểm). remaining_minutes không được lưu thành thuộc tính riêng (2 điểm).",
       r'''class Task:
    """Một việc học với thời lượng ước tính (phút)."""

    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes
        self.done = False


class StudyPlan:
    """Danh sách việc học."""

    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append(task)

    def total_minutes(self):
        return sum(t.minutes for t in self.tasks)

    def remaining_minutes(self):
        return sum(t.minutes for t in self.tasks if not t.done)

    def mark_done(self, title):
        for t in self.tasks:
            if t.title == title:
                t.done = True
                return
        raise ValueError(f"không có việc: {title}")

    def __len__(self):
        return len(self.tasks)


if __name__ == "__main__":
    plan = StudyPlan()
    plan.add(Task("Xem lecture 20", 80))
    plan.add(Task("Làm finger exercise", 30))
    plan.add(Task("Viết bài tập tự soạn", 90))
    assert len(plan) == 3
    assert plan.total_minutes() == 200
    assert plan.remaining_minutes() == 200
    plan.mark_done("Làm finger exercise")
    assert plan.remaining_minutes() == 170
    assert plan.total_minutes() == 200
    try:
        plan.mark_done("Không tồn tại")
        raised = False
    except ValueError:
        raised = True
    assert raised
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mở rộng bài trước mà không sửa StudyPlan: thêm ReadingTask (số trang và tốc độ trang mỗi giờ) và VideoTask (độ dài video và tốc độ phát, ví dụ 1.5). Mỗi subclass tự tính minutes rồi chuyển cho Task. Chứng minh StudyPlan cũ vẫn tính đúng với cả ba loại task.",
       "Subclass tính số phút trong __init__ rồi gọi super().__init__(title, minutes). StudyPlan chỉ cần thuộc tính minutes và done nên không phải đổi.",
       "Bước 1: ReadingTask.__init__(title, pages, pages_per_hour) tính minutes = pages / pages_per_hour * 60 rồi gọi super().__init__. Bước 2: VideoTask.__init__(title, video_minutes, speed) tính minutes = video_minutes / speed. Bước 3: đưa cả Task thường, ReadingTask và VideoTask vào một StudyPlan. Ví dụ: đọc 30 trang với 20 trang mỗi giờ là 90 phút; video 90 phút ở tốc độ 1.5 là 60 phút; cộng task thường 30 phút được 180 phút.",
       "Hai subclass tính đúng số phút (4 điểm). Class StudyPlan không bị sửa (3 điểm). Tổng và phần còn lại đúng với danh sách hỗn hợp (3 điểm).",
       r'''class Task:
    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes
        self.done = False


class StudyPlan:
    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append(task)

    def total_minutes(self):
        return sum(t.minutes for t in self.tasks)

    def remaining_minutes(self):
        return sum(t.minutes for t in self.tasks if not t.done)

    def mark_done(self, title):
        for t in self.tasks:
            if t.title == title:
                t.done = True
                return
        raise ValueError(f"không có việc: {title}")


class ReadingTask(Task):
    """Việc đọc: thời lượng suy ra từ số trang và tốc độ đọc."""

    def __init__(self, title, pages, pages_per_hour):
        super().__init__(title, pages / pages_per_hour * 60)
        self.pages = pages


class VideoTask(Task):
    """Việc xem video: thời lượng suy ra từ độ dài và tốc độ phát."""

    def __init__(self, title, video_minutes, speed):
        super().__init__(title, video_minutes / speed)
        self.speed = speed


if __name__ == "__main__":
    plan = StudyPlan()
    plan.add(Task("Ôn bài cũ", 30))
    plan.add(ReadingTask("Đọc lecture notes", 30, 20))
    plan.add(VideoTask("Xem lecture", 90, 1.5))
    assert plan.total_minutes() == 180
    plan.mark_done("Xem lecture")
    assert plan.remaining_minutes() == 120
    assert isinstance(plan.tasks[1], Task)
    print("OK")
'''),
    ],
    ["Class variable được lưu ở đâu và ai dùng chung nó?",
     "Vì sao remaining_minutes nên được tính khi gọi thay vì lưu sẵn?",
     "Cần sửa gì trong StudyPlan khi thêm một loại task mới?"],
    video=False),

lesson(21, "lecture-21-timing-programs-counting-operations", "Timing Programs, Counting Operations",
    "Đo thời gian chạy và đếm số phép toán", 4,
    "Đánh giá được hiệu năng chương trình bằng cách đo thời gian và đếm phép toán, biết hạn chế của từng cách.",
    ["Đo thời gian chạy bằng time.perf_counter",
     "Nêu vì sao thời gian đo phụ thuộc máy và đầu vào",
     "Đếm số phép toán cơ bản theo kích thước đầu vào",
     "Viết công thức số phép toán cho vòng lặp lồng nhau",
     "So sánh hai thuật toán bằng số bước thay vì giây"],
    "Lecture 21: video, lecture notes và lecture code",
    [fr("Python Standard Library: timeit", "https://docs.python.org/3/library/timeit.html", "Basic examples, Python interface",
        "Công cụ chuẩn để đo thời gian đoạn mã ngắn, giảm nhiễu so với tự bấm giờ."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 10: Program efficiency, part 1 (slides)",
        "So sánh ba cách đánh giá: bấm giờ, đếm phép toán, bậc tăng trưởng.")],
    [],
    [
    ex("nhan_biet", "code",
       "Viết hàm timed_sum(n) tính tổng các số từ 0 đến n - 1 bằng vòng lặp và trả về tuple (tổng, số giây đã chạy), đo bằng time.perf_counter(). Gọi với n = 10 000, 100 000, 1 000 000 và in kết quả. Chạy lại vài lần, nhận xét số giây có giống nhau không.",
       "Lấy thời điểm trước và sau vòng lặp rồi trừ nhau. Chỉ đặt phần cần đo vào giữa hai lần đọc đồng hồ.",
       "Bước 1: start = time.perf_counter(). Bước 2: chạy vòng lặp cộng. Bước 3: elapsed = time.perf_counter() - start. Bước 4: return (total, elapsed). Tổng luôn đúng bằng n(n - 1)/2. Số giây thay đổi giữa các lần chạy và giữa các máy; tăng n lên 10 lần thì thời gian tăng xấp xỉ 10 lần, nhưng không đúng tuyệt đối.",
       "Tổng đúng với ba giá trị n (4 điểm). Chỉ vòng lặp nằm trong khoảng đo (3 điểm). Nhận xét nêu được vì sao số giây không ổn định (3 điểm).",
       r'''import time


def timed_sum(n):
    """Trả về (tổng các số từ 0 đến n - 1, số giây đã dùng để tính)."""
    start = time.perf_counter()
    total = 0
    for k in range(n):
        total += k
    elapsed = time.perf_counter() - start
    return (total, elapsed)


if __name__ == "__main__":
    for n in (10_000, 100_000, 1_000_000):
        total, elapsed = timed_sum(n)
        assert total == n * (n - 1) // 2
        assert elapsed >= 0
        print(n, f"{elapsed:.4f} giây")
    print("OK")
'''),
    ex("van_dung", "tinh_toan",
       "Xét đoạn mã: vòng ngoài cho i chạy từ 0 đến n - 1, vòng trong cho j chạy từ 0 đến i - 1, thân vòng trong tăng một biến đếm. Lập công thức số lần thân vòng trong chạy theo n. Tính với n = 10 và n = 100, rồi viết mã đếm để kiểm tra.",
       "Với mỗi i, vòng trong chạy đúng i lần. Cộng 0 + 1 + ... + (n - 1).",
       "Bước 1: số lần chạy là 0 + 1 + 2 + ... + (n - 1). Bước 2: tổng này bằng n(n - 1)/2. Bước 3: n = 10 cho 45; n = 100 cho 4950. Bước 4: hàm count_inner(n) đếm trực tiếp và cho cùng kết quả. Khi n tăng 10 lần, số phép toán tăng khoảng 100 lần.",
       "Công thức n(n - 1)/2 (4 điểm). Hai giá trị 45 và 4950 (2 điểm). Mã đếm khớp công thức với nhiều n (2 điểm). Nhận xét về tốc độ tăng (2 điểm).",
       r'''def count_inner(n):
    """Đếm số lần thân vòng lặp trong được chạy."""
    count = 0
    for i in range(n):
        for j in range(i):
            count += 1
    return count


if __name__ == "__main__":
    assert count_inner(10) == 45
    assert count_inner(100) == 4950
    for n in range(0, 60):
        assert count_inner(n) == n * (n - 1) // 2
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hai hàm kiểm tra một list có phần tử trùng hay không, mỗi hàm trả về tuple (kết quả, số bước): has_dup_nested so sánh mọi cặp bằng hai vòng lặp lồng nhau và đếm số phép so sánh; has_dup_dict duyệt một lần, dùng dict ghi các phần tử đã gặp và đếm số lần tra dict. Chạy với list 200 số phân biệt (trường hợp xấu nhất) và so sánh số bước.",
       "Ở cách thứ nhất, vòng trong chỉ cần bắt đầu từ i + 1. Ở cách thứ hai, kiểm tra x in seen trước khi thêm x vào seen.",
       "Bước 1: has_dup_nested lặp i rồi j từ i + 1; mỗi lần so sánh tăng steps; gặp cặp bằng nhau thì return (True, steps). Bước 2: has_dup_dict tạo seen = {}; với mỗi x tăng steps, nếu x in seen thì return (True, steps), ngược lại seen[x] = True. Bước 3: với 200 số phân biệt, cách thứ nhất cần 200 · 199 / 2 = 19900 phép so sánh, cách thứ hai cần 200 lần tra. Đổi lại, cách thứ hai tốn thêm bộ nhớ cho dict.",
       "Hai hàm trả kết quả đúng với list có và không có phần tử trùng (4 điểm). Số bước 19900 và 200 (3 điểm). Nêu được sự đánh đổi thời gian và bộ nhớ (3 điểm).",
       r'''def has_dup_nested(items):
    """Trả về (có phần tử trùng không, số phép so sánh đã dùng)."""
    steps = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            steps += 1
            if items[i] == items[j]:
                return (True, steps)
    return (False, steps)


def has_dup_dict(items):
    """Trả về (có phần tử trùng không, số lần tra dict đã dùng)."""
    steps = 0
    seen = {}
    for x in items:
        steps += 1
        if x in seen:
            return (True, steps)
        seen[x] = True
    return (False, steps)


if __name__ == "__main__":
    distinct = list(range(200))
    assert has_dup_nested(distinct) == (False, 19900)
    assert has_dup_dict(distinct) == (False, 200)
    with_dup = [5, 3, 8, 3, 9]
    assert has_dup_nested(with_dup)[0] is True
    assert has_dup_dict(with_dup) == (True, 4)
    assert has_dup_nested([]) == (False, 0)
    print("OK")
'''),
    ],
    ["Vì sao đo bằng giây không đủ để so sánh hai thuật toán?",
     "Vòng lặp lồng nhau với vòng trong chạy i lần có tổng bao nhiêu bước?",
     "Đếm phép toán còn phụ thuộc vào điều gì ngoài kích thước đầu vào?"],
    note="Mở ngày 21/12/2026: trang có video, lecture notes và lecture code; trang ghi rõ bài này không có Finger Exercise. Mục Readings là sách giáo trình trả phí, không dùng trong bài này."),
]
