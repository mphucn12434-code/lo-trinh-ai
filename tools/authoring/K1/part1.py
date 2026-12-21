from kit import lesson, ex, fr, PYT, TP, OCW6, KAGGLE_PY, KAGGLE_CAVEAT

LESSONS = [
lesson(1, "lecture-1-introduction", "Introduction",
    "Python, object, type và biến", 4,
    "Chạy được chương trình Python đầu tiên và giải thích được object, type, biểu thức, phép gán.",
    ["Phân biệt declarative knowledge và imperative knowledge",
     "Xác định type của một giá trị bằng type()",
     "Tính đúng biểu thức có //, %, ** theo thứ tự ưu tiên",
     "Gán và gán lại biến, giải thích binding",
     "Chạy file .py trong IDE và đọc kết quả ở console"],
    "Lecture 1: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "introduction.html", "3.1.1. Numbers",
        "Thêm ví dụ về phép chia, luỹ thừa và kiểu int, float khi dùng Python như máy tính."),
     fr("Think Python, 3rd edition", TP, "Chapter 2: Variables and Statements (mở từ mục lục)",
        "Giải thích lại biến và câu lệnh gán bằng sơ đồ trạng thái.")],
    [("Finger Exercise Lecture 1", "Finger Exercise của Lecture 1, có file lời giải của nguồn"),
     ("Problem Set 0", "Problem Set 0 (không chấm điểm): cài đặt môi trường và chạy chương trình đầu tiên")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Chưa chạy máy, ghi giá trị và type của từng biểu thức: 7 // 2, 7 / 2, 7 % 2, 2 ** 3 ** 2, int(3.9), 3 == 3.0, round(2.567, 1). Sau đó chạy để đối chiếu.",
       "Toán tử ** kết hợp từ phải sang trái. int() cắt phần thập phân, không làm tròn.",
       "Bước 1: 7 // 2 là chia lấy phần nguyên, được 3 (int). Bước 2: 7 / 2 luôn cho float, được 3.5. Bước 3: 7 % 2 là số dư, được 1 (int). Bước 4: 2 ** 3 ** 2 tính 3 ** 2 = 9 trước, rồi 2 ** 9 = 512 (int). Bước 5: int(3.9) cắt phần thập phân, được 3. Bước 6: 3 == 3.0 so sánh giá trị nên là True (bool). Bước 7: round(2.567, 1) được 2.6 (float).",
       "Đúng cả giá trị và type của mỗi biểu thức: 1 điểm mỗi ý, tối đa 7. Đạt khi được từ 6 điểm và giải thích được vì sao 2 ** 3 ** 2 không phải 64.",
       r'''# Đối chiếu dự đoán: in giá trị và type của từng biểu thức
print(7 // 2, type(7 // 2))
print(7 / 2, type(7 / 2))
print(7 % 2, type(7 % 2))
print(2 ** 3 ** 2, type(2 ** 3 ** 2))
print(int(3.9), type(int(3.9)))
print(3 == 3.0, type(3 == 3.0))
print(round(2.567, 1), type(round(2.567, 1)))
''',
       expected="3 <class 'int'>\n3.5 <class 'float'>\n1 <class 'int'>\n512 <class 'int'>\n3 <class 'int'>\nTrue <class 'bool'>\n2.6 <class 'float'>"),
    ex("van_dung", "code",
       "Một bài chạy thử mô hình mất 3725 giây. Viết chương trình đổi số giây này ra giờ, phút, giây và in theo dạng: 1 giờ 2 phút 5 giây. Chỉ dùng biến, // và %.",
       "Một giờ có 3600 giây. Số giây còn lại sau khi lấy hết giờ là total % 3600.",
       "Bước 1: gán total = 3725. Bước 2: hours = total // 3600 được 1. Bước 3: phần còn lại total % 3600 = 125; minutes = 125 // 60 được 2. Bước 4: seconds = total % 60 được 5. Bước 5: in ba giá trị kèm đơn vị. Thử lại với total = 86399 phải ra 23 giờ 59 phút 59 giây.",
       "Kết quả đúng với 3725 (4 điểm) và với 86399 (3 điểm). Không gõ tay các số 1, 2, 5 vào lệnh print (3 điểm).",
       r'''total = 3725
hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60
print(hours, "giờ", minutes, "phút", seconds, "giây")
''',
       expected="1 giờ 2 phút 5 giây"),
    ex("mo_rong", "code",
       "Một vật rơi tự do từ độ cao h = 20 m, g = 9.8 m/s². Tính thời gian chạm đất t = (2h/g) ** 0.5 và vận tốc lúc chạm đất v = g·t, in hai số làm tròn 2 chữ số. Sau đó gán lại h = 45 và in t ngay lập tức. Giải thích vì sao t chưa đổi, rồi tính lại cho đúng.",
       "Phép gán t = ... tính biểu thức bên phải một lần rồi gắn tên t với kết quả. Tên t không ghi nhớ công thức.",
       "Bước 1: gán g, h rồi tính t và v; in ra 2.02 và 19.8. Bước 2: gán h = 45 rồi in t, vẫn là 2.02 vì t đang gắn với giá trị đã tính từ h cũ. Bước 3: tính lại t và v bằng đúng hai dòng công thức; in ra 3.03 và 29.7. Kết luận: muốn kết quả mới thì phải chạy lại phép gán.",
       "Hai cặp kết quả đúng (2 điểm mỗi cặp). Dòng in thứ hai cho thấy t chưa đổi (2 điểm). Lời giải thích nêu được rằng phép gán không tạo liên kết công thức (4 điểm).",
       r'''g = 9.8
h = 20
t = (2 * h / g) ** 0.5
v = g * t
print(round(t, 2), round(v, 2))

h = 45
print(round(t, 2))  # t vẫn gắn với giá trị tính từ h = 20

t = (2 * h / g) ** 0.5
v = g * t
print(round(t, 2), round(v, 2))
''',
       expected="2.02 19.8\n2.02\n3.03 29.7"),
    ],
    ["Vì sao 7 / 2 và 7 // 2 cho hai type khác nhau?",
     "Sau lệnh x = 5 rồi y = x rồi x = 9, y bằng bao nhiêu?",
     "Tên biến nào hợp lệ: 2nd_try, second_try, second-try?"]),

lesson(2, "lecture-2-strings-inputoutput-branching", "Strings, Input/Output, Branching",
    "String, nhập xuất và rẽ nhánh", 4,
    "Viết được chương trình nhận dữ liệu từ bàn phím, xử lý string và chọn nhánh bằng if/elif/else.",
    ["Lấy ký tự và đoạn con của string bằng index và slice",
     "Đọc dữ liệu bằng input() và đổi type bằng int(), float()",
     "Định dạng kết quả bằng f-string",
     "Viết điều kiện với toán tử so sánh và and, or, not",
     "Dùng if/elif/else với thụt lề đúng"],
    "Lecture 2: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "introduction.html", "3.1.2. Text",
        "Bảng index dương, index âm và thêm ví dụ slice."),
     fr("The Python Tutorial", PYT + "controlflow.html", "4.1. if Statements",
        "Cú pháp chính thức của if, elif, else.")],
    [("Finger Exercise Lecture 2", "Finger Exercise của Lecture 2, có file lời giải của nguồn"),
     ("Problem Set 1", "Problem Set 1 và file code kèm theo")],
    [
    ex("nhan_biet", "code",
       "Cho s = \"OpenCourseWare\". Viết chương trình in lần lượt: độ dài của s, ký tự đầu, ký tự cuối, đoạn s[4:10], s viết ngược, và kết quả của biểu thức \"Ware\" in s. Hãy dự đoán trước khi chạy.",
       "Index bắt đầu từ 0. Slice s[a:b] lấy từ vị trí a đến trước vị trí b. Bước âm -1 đi ngược.",
       "Bước 1: len(s) là 14. Bước 2: s[0] là O, s[-1] là e. Bước 3: s[4:10] lấy các vị trí 4 đến 9, được Course. Bước 4: s[::-1] được eraWesruoCnepO. Bước 5: \"Ware\" in s là True.",
       "Mỗi dòng in đúng: 1,5 điểm, tối đa 9. Dự đoán trước khi chạy đúng ít nhất 4 trên 6 dòng: 1 điểm.",
       r'''s = "OpenCourseWare"
print(len(s))
print(s[0])
print(s[-1])
print(s[4:10])
print(s[::-1])
print("Ware" in s)
''',
       expected="14\nO\ne\nCourse\neraWesruoCnepO\nTrue"),
    ex("van_dung", "code",
       "Viết chương trình nhập một điểm hệ 10 rồi in xếp loại: từ 8.5 là A, từ 7.0 là B, từ 5.5 là C, từ 4.0 là D, còn lại là F. Điểm ngoài khoảng 0 đến 10 thì in \"Điểm không hợp lệ\". Dòng kết quả có dạng: Điểm 7.25 xếp loại B.",
       "Kiểm tra điểm không hợp lệ trước. Sau đó xét từ ngưỡng cao xuống thấp bằng elif để không phải viết điều kiện kép.",
       "Bước 1: score = float(input(...)). Bước 2: nhánh đầu kiểm tra score < 0 or score > 10. Bước 3: các nhánh elif lần lượt so với 8.5, 7.0, 5.5, 4.0 và gán grade. Bước 4: nhánh else gán F. Bước 5: in bằng f-string. Vì xét từ cao xuống, đến nhánh 7.0 thì đã chắc chắn score < 8.5.",
       "Đúng ở các ngưỡng 8.5, 7.0, 5.5, 4.0 và ngay dưới ngưỡng (5 điểm). Bắt được điểm ngoài khoảng (2 điểm). Dùng elif, không lặp điều kiện thừa (2 điểm). Dùng f-string (1 điểm).",
       r'''score = float(input("Nhập điểm hệ 10: "))
if score < 0 or score > 10:
    print("Điểm không hợp lệ")
else:
    if score >= 8.5:
        grade = "A"
    elif score >= 7.0:
        grade = "B"
    elif score >= 5.5:
        grade = "C"
    elif score >= 4.0:
        grade = "D"
    else:
        grade = "F"
    print(f"Điểm {score} xếp loại {grade}")
''',
       stdin="7.25\n", expected="Nhập điểm hệ 10: Điểm 7.25 xếp loại B"),
    ex("mo_rong", "code",
       "Viết chương trình nhập một năm. Nếu chuỗi nhập không phải toàn chữ số thì in \"Hãy nhập một số nguyên dương\". Ngược lại, in năm đó có nhuận không và tháng 2 có bao nhiêu ngày. Quy tắc: chia hết cho 4 và không chia hết cho 100, hoặc chia hết cho 400.",
       "Phương thức text.isdigit() trả True khi mọi ký tự là chữ số. Kiểm tra nó trước khi gọi int().",
       "Bước 1: đọc text bằng input(). Bước 2: nếu not text.isdigit() thì in thông báo và dừng. Bước 3: year = int(text). Bước 4: điều kiện nhuận là (year % 4 == 0 and year % 100 != 0) or year % 400 == 0. Bước 5: in kết quả bằng f-string. Kiểm tra: 2100 không nhuận, 2000 nhuận, 2028 nhuận, 2027 không nhuận.",
       "Đúng với 2100, 2000, 2028, 2027 (1,5 điểm mỗi năm). Nhập \"abc\" không làm chương trình báo lỗi (2 điểm). Điều kiện viết bằng and, or trong một biểu thức (2 điểm).",
       r'''text = input("Nhập năm: ")
if not text.isdigit():
    print("Hãy nhập một số nguyên dương")
else:
    year = int(text)
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(f"{year} là năm nhuận, tháng 2 có 29 ngày")
    else:
        print(f"{year} không nhuận, tháng 2 có 28 ngày")
''',
       stdin="2100\n", expected="Nhập năm: 2100 không nhuận, tháng 2 có 28 ngày"),
    ],
    ["input() trả về type gì, kể cả khi người dùng gõ số?",
     "s[2:5] có bao nhiêu ký tự?",
     "Khi nào nhánh else của một chuỗi if/elif được chạy?"]),

lesson(3, "lecture-3-iteration", "Iteration",
    "Vòng lặp while và for", 4,
    "Dùng được while, for và range() để lặp, biết khi nào chọn loại nào và tránh lặp vô hạn.",
    ["Viết vòng while có điều kiện dừng và bước cập nhật",
     "Dùng for với range(start, stop, step)",
     "Tích luỹ kết quả bằng biến đếm và biến tổng",
     "Dừng sớm bằng break",
     "Nhận ra và sửa vòng lặp vô hạn"],
    "Lecture 3: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "controlflow.html", "4.2. for Statements, 4.3. The range() Function, 4.4. break and continue Statements",
        "Mô tả chính thức của for, range() và break, kèm ví dụ ngắn."),
     fr("The Python Tutorial", PYT + "introduction.html", "3.2. First Steps Towards Programming",
        "Một ví dụ while hoàn chỉnh được giải thích từng dòng.")],
    [("Finger Exercise Lecture 3", "Finger Exercise của Lecture 3, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Dự đoán kết quả in ra của ba đoạn sau rồi chạy để đối chiếu: (1) in i với i trong range(2, 11, 3); (2) đếm số lần lặp của range(5, 0, -2) rồi in số đếm; (3) bắt đầu x = 1, lặp x = x * 3 khi x < 50, rồi in x.",
       "range không bao gồm giá trị stop. Với đoạn (3), ghi lại x sau mỗi vòng.",
       "Bước 1: range(2, 11, 3) sinh 2, 5, 8. Bước 2: range(5, 0, -2) sinh 5, 3, 1 nên đếm được 3. Bước 3: x lần lượt là 3, 9, 27, 81; vòng lặp dừng khi x = 81 vì 81 không nhỏ hơn 50.",
       "Dự đoán đúng mỗi đoạn: 3 điểm. Giải thích được vì sao đoạn (3) in 81 chứ không phải 27: 1 điểm.",
       r'''for i in range(2, 11, 3):
    print(i)

count = 0
for i in range(5, 0, -2):
    count += 1
print(count)

x = 1
while x < 50:
    x = x * 3
print(x)
''',
       expected="2\n5\n8\n3\n81"),
    ex("van_dung", "code",
       "Tính tổng mọi số nguyên dương nhỏ hơn 100 chia hết cho 3 hoặc cho 5. In ra tổng.",
       "Dùng một biến total bắt đầu từ 0 và một vòng for qua range(1, 100). Số chia hết cho cả 3 và 5 chỉ được cộng một lần.",
       "Bước 1: total = 0. Bước 2: lặp k từ 1 đến 99. Bước 3: nếu k % 3 == 0 or k % 5 == 0 thì cộng k vào total. Bước 4: in total, được 2318. Kiểm tra tay: bội của 3 cộng lại là 1683, bội của 5 là 950, bội của 15 bị tính hai lần là 315; 1683 + 950 - 315 = 2318.",
       "Kết quả 2318 (5 điểm). Dùng or trong một điều kiện, không cộng trùng bội của 15 (3 điểm). Đổi được giới hạn 100 thành biến n (2 điểm).",
       r'''n = 100
total = 0
for k in range(1, n):
    if k % 3 == 0 or k % 5 == 0:
        total += k
print(total)
''',
       expected="2318"),
    ex("mo_rong", "code",
       "Dãy Collatz: bắt đầu từ n; nếu n chẵn thì chia đôi, nếu lẻ thì thay bằng 3n + 1; lặp đến khi n = 1. Với n = 27, in số bước cần thiết và giá trị lớn nhất dãy đạt tới.",
       "Chưa biết trước số lần lặp nên dùng while. Giữ thêm một biến ghi giá trị lớn nhất đã gặp.",
       "Bước 1: steps = 0, biggest = n. Bước 2: lặp khi n != 1. Bước 3: trong vòng lặp, cập nhật n theo chẵn lẻ, dùng // để n luôn là int. Bước 4: tăng steps; nếu n > biggest thì cập nhật biggest. Bước 5: in steps và biggest, được 111 và 9232.",
       "Kết quả 111 và 9232 (6 điểm). Dùng // thay vì / (2 điểm). Giải thích được vì sao dùng while chứ không dùng for (2 điểm).",
       r'''n = 27
steps = 0
biggest = n
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
    if n > biggest:
        biggest = n
print(steps, biggest)
''',
       expected="111 9232"),
    ],
    ["range(1, 10, 2) sinh những số nào?",
     "Điều gì xảy ra nếu quên cập nhật biến điều kiện trong while?",
     "Khi nào nên dùng for thay cho while?"]),

lesson(4, "lecture-4-loops-over-strings-guess-and-check-binary", "Loops over Strings, Guess-and-Check, Binary",
    "Lặp qua string, guess-and-check và số nhị phân", 4,
    "Duyệt được từng ký tự của string, giải bài toán bằng guess-and-check và đổi số giữa hệ 10 và hệ 2.",
    ["Lặp trực tiếp qua ký tự bằng for ch in s",
     "Giải bài toán bằng thử lần lượt mọi khả năng (guess-and-check)",
     "Nêu được giới hạn của guess-and-check",
     "Đổi số nguyên từ hệ 10 sang hệ 2 và ngược lại",
     "Giải thích vì sao máy tính lưu số ở hệ 2"],
    "Lecture 4: video, lecture notes và lecture code",
    [fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 3: String manipulation, guess-and-check, approximations, bisection (slides)",
        "Cùng chủ đề guess-and-check, trình bày gọn hơn trong một bộ slide của khoá tiền thân."),
     fr("Think Python, 3rd edition", TP + "chap07.html", "7.1. Loops and strings, 7.4. Looping and counting",
        "Thêm ví dụ lặp qua string và đếm.")],
    [("Finger Exercise Lecture 4", "Finger Exercise của Lecture 4, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Đếm số nguyên âm (a, e, i, o, u, không phân biệt hoa thường) trong chuỗi \"Introduction to Computer Science\" bằng một vòng for qua từng ký tự.",
       "Đổi chuỗi về chữ thường bằng .lower() trước khi lặp. Dùng toán tử in để kiểm tra ký tự có thuộc \"aeiou\" không.",
       "Bước 1: count = 0. Bước 2: for ch in s.lower(). Bước 3: nếu ch in \"aeiou\" thì tăng count. Bước 4: in count, được 12 (Introduction có 5, to có 1, Computer có 3, Science có 3).",
       "Kết quả 12 (5 điểm). Lặp trực tiếp qua ký tự, không dùng index (3 điểm). Xử lý được chữ hoa (2 điểm).",
       r'''s = "Introduction to Computer Science"
count = 0
for ch in s.lower():
    if ch in "aeiou":
        count += 1
print(count)
''',
       expected="12"),
    ex("van_dung", "code",
       "Bài toán cổ: vừa gà vừa chó có 36 con, đếm được 100 chân. Dùng guess-and-check để tìm số gà và số chó. Chương trình phải in \"Không có nghiệm\" nếu không tìm được (thử đổi 100 thành 101).",
       "Thử số chó từ 0 đến 36; số gà là phần còn lại. Dùng một biến found để biết đã tìm thấy hay chưa.",
       "Bước 1: lặp dogs từ 0 đến 36. Bước 2: chickens = 36 - dogs. Bước 3: nếu 4 * dogs + 2 * chickens == 100 thì in kết quả và đặt found = True. Bước 4: sau vòng lặp, nếu not found thì in \"Không có nghiệm\". Kết quả: 22 gà, 14 chó. Kiểm tra: 22 + 14 = 36 và 44 + 56 = 100.",
       "Kết quả 22 gà, 14 chó (5 điểm). In \"Không có nghiệm\" khi số chân là 101 (3 điểm). Không giải phương trình bằng tay rồi in đáp số (2 điểm).",
       r'''heads = 36
legs = 100
found = False
for dogs in range(heads + 1):
    chickens = heads - dogs
    if 4 * dogs + 2 * chickens == legs:
        print(f"{chickens} gà, {dogs} chó")
        found = True
if not found:
    print("Không có nghiệm")
''',
       expected="22 gà, 14 chó"),
    ex("mo_rong", "code",
       "Không dùng bin(), đổi n = 2027 sang hệ 2 bằng cách chia liên tiếp cho cơ số và ghép các số dư. Sau đó đổi chuỗi vừa có về lại hệ 10 để kiểm tra. Cuối cùng lặp lại phép đổi với cơ số 8.",
       "Số dư tìm được sau cùng là chữ số đứng đầu, nên ghép số dư mới vào bên trái chuỗi. Khi đổi ngược: value = value * base + chữ số.",
       "Bước 1: m = n, digits rỗng. Bước 2: khi m > 0, ghép str(m % base) vào trước digits rồi m = m // base. Bước 3: với base 2 được 11111101011. Bước 4: đổi ngược bằng vòng for qua từng ký tự, được 2027. Bước 5: với base 8 được 3753. Kiểm tra tay: 3·512 + 7·64 + 5·8 + 3 = 2027.",
       "Chuỗi hệ 2 đúng (4 điểm). Đổi ngược ra 2027 (3 điểm). Chuỗi hệ 8 đúng (2 điểm). Nhận xét được rằng đoạn mã bị lặp lại và nên gom thành hàm ở bài 7 (1 điểm).",
       r'''n = 2027

base = 2
digits = ""
m = n
while m > 0:
    digits = str(m % base) + digits
    m = m // base
print(digits)

value = 0
for ch in digits:
    value = value * base + int(ch)
print(value)

base = 8
digits = ""
m = n
while m > 0:
    digits = str(m % base) + digits
    m = m // base
print(digits)
''',
       expected="11111101011\n2027\n3753"),
    ],
    ["Guess-and-check cần điều kiện gì để chắc chắn dừng?",
     "Số 13 viết ở hệ 2 là gì?",
     "Vì sao ghép số dư vào bên trái chứ không phải bên phải?"]),

lesson(5, "lecture-5-floats-and-approximation-methods", "Floats and Approximation Methods",
    "Số float và phương pháp xấp xỉ", 4,
    "Giải thích được sai số của float và tìm nghiệm gần đúng bằng cách tăng dần một bước nhỏ.",
    ["Giải thích vì sao 0.1 không biểu diễn chính xác ở hệ 2",
     "So sánh hai float bằng abs(a - b) < epsilon",
     "Tìm nghiệm xấp xỉ bằng cách tăng guess theo step",
     "Chọn epsilon và step để cân bằng độ chính xác và số lần thử",
     "Nhận ra trường hợp vòng lặp xấp xỉ vượt quá nghiệm"],
    "Lecture 5: lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "floatingpoint.html", "15. Floating-Point Arithmetic: Issues and Limitations, gồm 15.1. Representation Error",
        "Giải thích chính thức vì sao 0.1 + 0.2 khác 0.3 và cách làm việc với sai số."),
     fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 3: String manipulation, guess-and-check, approximations, bisection (slides)",
        "Phần approximations trình bày cùng ý tưởng tăng dần guess.")],
    [("Finger Exercise Lecture 5", "Finger Exercise của Lecture 5, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Dự đoán kết quả của ba biểu thức: 0.1 + 0.2 == 0.3; abs((0.1 + 0.2) - 0.3) < 1e-9; 0.5 + 0.25 == 0.75. Giải thích vì sao biểu thức thứ nhất và thứ ba cho kết quả khác nhau.",
       "0.5 và 0.25 là luỹ thừa của 1/2. 0.1 thì không viết được thành tổng hữu hạn các luỹ thừa của 1/2.",
       "Bước 1: 0.1 và 0.2 được lưu gần đúng ở hệ 2, nên tổng của chúng lệch khỏi 0.3 một lượng rất nhỏ; biểu thức đầu là False. Bước 2: độ lệch đó nhỏ hơn 1e-9 nên biểu thức thứ hai là True. Bước 3: 0.5, 0.25, 0.75 đều biểu diễn chính xác ở hệ 2 nên biểu thức thứ ba là True.",
       "Ba kết quả đúng (2 điểm mỗi ý). Giải thích nhắc tới biểu diễn hệ 2 (3 điểm). Nêu được cách so sánh an toàn bằng epsilon (1 điểm).",
       r'''a = 0.1 + 0.2
print(a == 0.3)
print(abs(a - 0.3) < 1e-9)
print(0.5 + 0.25 == 0.75)
''',
       expected="False\nTrue\nTrue"),
    ex("van_dung", "code",
       "Tìm nghiệm gần đúng của phương trình x³ + x = 10 trên đoạn [0, 3] bằng cách bắt đầu từ guess = 0 và tăng mỗi lần 0.0001, dừng khi |guess³ + guess - 10| < 0.01. In nghiệm làm tròn 4 chữ số và số lần tăng. Nếu vượt quá 3 mà chưa đạt thì in thông báo.",
       "Điều kiện lặp gồm hai phần nối bằng and: chưa đủ gần, và guess chưa vượt 3. Sau vòng lặp phải kiểm tra lại vì sao đã dừng.",
       "Bước 1: đặt target, epsilon, step, guess = 0.0, num_guesses = 0. Bước 2: lặp khi sai số còn từ epsilon trở lên và guess <= 3; mỗi vòng tăng guess và đếm. Bước 3: sau vòng lặp, nếu sai số vẫn từ epsilon trở lên thì in không tìm được; ngược lại in kết quả. Kết quả: 1.9993 sau 19993 lần. Nghiệm đúng là x = 2 vì 8 + 2 = 10; vòng lặp dừng sớm hơn một chút vì chỉ đòi sai số dưới 0.01.",
       "In đúng 1.9993 và 19993 (5 điểm). Có kiểm tra sau vòng lặp để phân biệt hai lý do dừng (3 điểm). Giải thích được vì sao kết quả không phải đúng 2 (2 điểm).",
       r'''target = 10
epsilon = 0.01
step = 0.0001
guess = 0.0
num_guesses = 0
while abs(guess**3 + guess - target) >= epsilon and guess <= 3:
    guess += step
    num_guesses += 1
if abs(guess**3 + guess - target) >= epsilon:
    print("Không tìm được nghiệm trong [0, 3]")
else:
    print(round(guess, 4), num_guesses)
''',
       expected="1.9993 19993"),
    ex("mo_rong", "tinh_toan",
       "Cộng 0.1 liên tiếp n lần với n = 10, 1000, 100000. Với mỗi n, in ba thứ: n, tổng có đúng bằng n / 10 không, và sai số lần này có lớn hơn sai số của n trước đó không. Rút ra nhận xét về sai số khi cộng dồn float.",
       "Dùng vòng while bên ngoài với n = n * 100 và một vòng for bên trong để cộng. Sai số là abs(total - n / 10).",
       "Bước 1: n = 10, previous_error = 0.0. Bước 2: với mỗi n, cộng 0.1 đủ n lần vào total. Bước 3: error = abs(total - n / 10). Bước 4: in n, total == n / 10 và error > previous_error. Bước 5: gán previous_error = error, n = n * 100. Cả ba dòng đều in False và True: tổng không bao giờ đúng tuyệt đối, và sai số tăng theo số phép cộng (cỡ 1e-16, 1e-12, 1e-8).",
       "Ba dòng kết quả đúng (5 điểm). Nhận xét nêu được rằng sai số tích luỹ theo số phép tính (3 điểm). Đề xuất được một cách tránh, ví dụ tính n * 0.1 hoặc dùng số nguyên (2 điểm).",
       r'''n = 10
previous_error = 0.0
while n <= 100000:
    total = 0.0
    for i in range(n):
        total += 0.1
    error = abs(total - n / 10)
    print(n, total == n / 10, error > previous_error)
    previous_error = error
    n = n * 100
''',
       expected="10 False True\n1000 False True\n100000 False True"),
    ],
    ["Vì sao không nên so sánh hai float bằng ==?",
     "Giảm step đi 10 lần thì số lần thử thay đổi thế nào?",
     "Điều gì xảy ra nếu step lớn hơn khoảng mà epsilon cho phép?"]),

lesson(6, "lecture-6-bisection-search", "Bisection Search",
    "Bisection search và Newton-Raphson", 4,
    "Tìm được nghiệm gần đúng bằng bisection search và Newton-Raphson, so sánh được tốc độ hội tụ.",
    ["Thu hẹp khoảng chứa nghiệm một nửa sau mỗi bước",
     "Nêu điều kiện áp dụng bisection: hàm đơn điệu trên khoảng",
     "Ước lượng số bước bisection từ độ rộng khoảng và epsilon",
     "Cài đặt công thức lặp Newton-Raphson",
     "So sánh số bước của các phương pháp xấp xỉ"],
    "Lecture 6: lecture notes và lecture code",
    [fr("MIT 6.0001 Fall 2016: Lecture Slides and Code", OCW6, "Lecture 3: String manipulation, guess-and-check, approximations, bisection (slides)",
        "Phần bisection minh hoạ bằng hình cách khoảng tìm kiếm co lại."),
     fr("Think Python, 3rd edition", TP + "chap07.html", "7.6. Search",
        "Mẫu hình tìm kiếm tổng quát, giúp nối bisection với các bài tìm kiếm trên dữ liệu ở bài 23.")],
    [("Finger Exercise Lecture 6", "Finger Exercise của Lecture 6, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "tinh_toan",
       "Bisection search bắt đầu với khoảng [0, 1000]. Cần bao nhiêu bước chia đôi để độ rộng khoảng nhỏ hơn 0.001? Tính tay bằng luỹ thừa của 2, rồi viết vòng lặp đếm để kiểm tra.",
       "Sau n bước độ rộng là 1000 / 2ⁿ. Cần 2ⁿ > 1 000 000.",
       "Bước 1: điều kiện 1000 / 2ⁿ < 0.001 tương đương 2ⁿ > 10⁶. Bước 2: 2¹⁹ = 524 288 chưa đủ, 2²⁰ = 1 048 576 đủ, nên n = 20. Bước 3: kiểm tra bằng vòng while chia đôi width và đếm số bước, cũng được 20.",
       "Đáp số 20 (4 điểm). Trình bày bất đẳng thức với luỹ thừa của 2 (3 điểm). Có đoạn mã đếm cho cùng kết quả (3 điểm).",
       r'''width = 1000.0
steps = 0
while width >= 0.001:
    width = width / 2
    steps += 1
print(steps)
''',
       expected="20"),
    ex("van_dung", "code",
       "Quãng đường của một vật theo thời gian là s(t) = 4.9t² - 0.1t³ (mét), tăng dần trên [0, 10]. Dùng bisection search tìm thời điểm t mà s(t) = 50, dừng khi khoảng tìm kiếm hẹp hơn 1e-6. In t làm tròn 3 chữ số và số bước.",
       "Giữ hai biến low, high. Nếu s(mid) < 50 thì nghiệm nằm bên phải mid, gán low = mid; ngược lại gán high = mid.",
       "Bước 1: low = 0.0, high = 10.0, steps = 0. Bước 2: lặp khi high - low >= 1e-6. Bước 3: mid = (low + high) / 2; so sánh s(mid) với 50 để bỏ một nửa khoảng. Bước 4: sau vòng lặp lấy t là trung điểm. Kết quả: 3.308 sau 24 bước. Kiểm tra: 4.9 · 3.308² - 0.1 · 3.308³ ≈ 50.000. Số bước khớp với ước lượng 10 / 2²⁴ < 1e-6.",
       "Kết quả 3.308 (4 điểm) và 24 bước (2 điểm). Cập nhật low, high đúng chiều (2 điểm). Nêu được vì sao cần hàm đơn điệu trên khoảng (2 điểm).",
       r'''low = 0.0
high = 10.0
steps = 0
while high - low >= 1e-6:
    mid = (low + high) / 2
    if 4.9 * mid**2 - 0.1 * mid**3 < 50:
        low = mid
    else:
        high = mid
    steps += 1
t = (low + high) / 2
print(round(t, 3), steps)
''',
       expected="3.308 24"),
    ex("mo_rong", "code",
       "Tìm căn bậc hai của 2 bằng hai cách với cùng điều kiện dừng |guess² - 2| < 1e-6: (1) Newton-Raphson, bắt đầu từ guess = 1.0, công thức guess = guess - (guess² - 2) / (2·guess); (2) bisection trên [0, 2]. In nghiệm của Newton làm tròn 5 chữ số cùng số bước, rồi in Newton có ít bước hơn bisection không.",
       "Viết hai vòng while riêng, mỗi vòng có biến đếm riêng. Ở bisection, tính lại mid sau mỗi lần thu hẹp khoảng.",
       "Bước 1: Newton đi qua 1.5, 1.41667, 1.414216, 1.41421356 và dừng sau 4 bước. Bước 2: bisection bắt đầu với mid = 1.0 và mỗi bước chỉ giảm sai số khoảng một nửa nên cần khoảng hai chục bước. Bước 3: in 1.41421 và 4, rồi in True. Newton nhanh hơn vì dùng thêm thông tin về độ dốc của hàm.",
       "Nghiệm 1.41421 và 4 bước (4 điểm). Bisection cài đúng, cùng điều kiện dừng (3 điểm). So sánh và giải thích được vì sao Newton ít bước hơn (3 điểm).",
       r'''c = 2
k = 2
epsilon = 1e-6

guess = 1.0
newton_steps = 0
while abs(guess**k - c) >= epsilon:
    guess = guess - (guess**k - c) / (k * guess**(k - 1))
    newton_steps += 1
print(round(guess, 5), newton_steps)

low = 0.0
high = 2.0
mid = (low + high) / 2
bisection_steps = 0
while abs(mid**k - c) >= epsilon:
    if mid**k < c:
        low = mid
    else:
        high = mid
    mid = (low + high) / 2
    bisection_steps += 1
print(newton_steps < bisection_steps)
''',
       expected="1.41421 4\nTrue"),
    ],
    ["Mỗi bước bisection loại bỏ bao nhiêu phần của khoảng tìm kiếm?",
     "Bisection có dùng được cho hàm không đơn điệu không? Vì sao?",
     "Newton-Raphson cần thêm thông tin gì so với bisection?"]),

lesson(7, "lecture-7-decomposition-abstraction-functions", "Decomposition, Abstraction, Functions",
    "Hàm: decomposition và abstraction", 4,
    "Tách được chương trình thành các hàm có specification rõ ràng và gọi lại chúng.",
    ["Định nghĩa hàm với def, tham số và return",
     "Viết docstring nêu đầu vào, đầu ra, giả định",
     "Phân biệt return với print",
     "Tách một bài toán thành các hàm nhỏ (decomposition)",
     "Dùng hàm mà không cần biết phần cài đặt (abstraction)"],
    "Lecture 7: video, lecture notes và lecture code",
    [fr("The Python Tutorial", PYT + "controlflow.html", "4.8. Defining Functions, 4.9.7. Documentation Strings",
        "Cú pháp def và quy ước viết docstring chính thức."),
     fr("Kaggle Learn: Python", KAGGLE_PY, "Bài \"Functions and Getting Help\". " + KAGGLE_CAVEAT,
        "Bài tập tương tác ngắn về gọi hàm, định nghĩa hàm và dùng help().", verified=False)],
    [("Finger Exercise Lecture 7", "Finger Exercise 7, có file lời giải của nguồn")],
    [
    ex("nhan_biet", "code",
       "Viết hai hàm: is_even(n) trả True khi n chẵn, và show_even(n) chỉ in ra kết quả đó mà không return. Gán kết quả của mỗi hàm vào một biến rồi so sánh hai biến. Mỗi hàm phải có docstring.",
       "Hàm không có lệnh return sẽ trả về None.",
       "Bước 1: is_even trả n % 2 == 0. Bước 2: show_even gọi print(n % 2 == 0) và không return. Bước 3: a = is_even(10) là True; b = show_even(10) in True ra màn hình nhưng b là None. Kết luận: giá trị muốn dùng tiếp phải được return.",
       "is_even đúng với số chẵn, lẻ, 0 và số âm (4 điểm). Chỉ ra được b là None (3 điểm). Có docstring cho cả hai hàm (3 điểm).",
       r'''def is_even(n):
    """Nhận số nguyên n. Trả về True nếu n chẵn, ngược lại False."""
    return n % 2 == 0


def show_even(n):
    """Nhận số nguyên n. In ra n có chẵn không. Không trả về giá trị."""
    print(n % 2 == 0)


if __name__ == "__main__":
    a = is_even(10)
    b = show_even(10)
    assert a is True
    assert b is None
    assert is_even(7) is False
    assert is_even(0) is True
    assert is_even(-4) is True
    print("OK")
'''),
    ex("van_dung", "code",
       "Viết hàm count_char(s, ch) đếm số lần ký tự ch xuất hiện trong s (không dùng s.count), và hàm is_palindrome(s) trả True khi s đọc xuôi ngược như nhau sau khi bỏ khoảng trắng và đổi về chữ thường.",
       "Với is_palindrome, tạo trước một chuỗi sạch bằng vòng lặp, rồi so sánh nó với chính nó viết ngược.",
       "Bước 1: count_char lặp qua từng ký tự, tăng biến đếm khi ký tự bằng ch, rồi return biến đếm. Bước 2: is_palindrome tạo clean bằng cách ghép các ký tự khác khoảng trắng của s.lower(). Bước 3: return clean == clean[::-1]. Kiểm tra: count_char(\"banana\", \"a\") là 3; \"A man a plan a canal Panama\" là palindrome; \"Python\" thì không.",
       "count_char đúng, kể cả khi không có ký tự nào khớp (4 điểm). is_palindrome bỏ được khoảng trắng và hoa thường (4 điểm). Hàm return giá trị, không print (2 điểm).",
       r'''def count_char(s, ch):
    """Trả về số lần ký tự ch xuất hiện trong chuỗi s."""
    count = 0
    for c in s:
        if c == ch:
            count += 1
    return count


def is_palindrome(s):
    """Trả về True nếu s đọc xuôi ngược như nhau, bỏ qua khoảng trắng và hoa thường."""
    clean = ""
    for c in s.lower():
        if c != " ":
            clean += c
    return clean == clean[::-1]


if __name__ == "__main__":
    assert count_char("banana", "a") == 3
    assert count_char("banana", "z") == 0
    assert count_char("", "a") == 0
    assert is_palindrome("A man a plan a canal Panama")
    assert is_palindrome("level")
    assert not is_palindrome("Python")
    assert is_palindrome("")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm is_strong(password) trả True khi mật khẩu dài ít nhất 10 ký tự, có ít nhất một chữ số và một chữ hoa. Bắt buộc tách thành ba hàm con has_digit(s), has_upper(s), long_enough(s, n); is_strong chỉ gọi ba hàm này.",
       "Mỗi hàm con trả về bool. Các phương thức ch.isdigit() và ch.isupper() kiểm tra một ký tự.",
       "Bước 1: has_digit lặp qua s, gặp ký tự isdigit() thì return True ngay; hết vòng lặp thì return False. Bước 2: has_upper làm tương tự với isupper(). Bước 3: long_enough trả len(s) >= n. Bước 4: is_strong trả long_enough(password, 10) and has_digit(password) and has_upper(password). Thay đổi yêu cầu độ dài sau này chỉ cần sửa một chỗ.",
       "Bốn hàm đúng với các ca kiểm thử (6 điểm). is_strong không chứa vòng lặp nào (2 điểm). Mỗi hàm có docstring một dòng (2 điểm).",
       r'''def has_digit(s):
    """Trả về True nếu s có ít nhất một chữ số."""
    for ch in s:
        if ch.isdigit():
            return True
    return False


def has_upper(s):
    """Trả về True nếu s có ít nhất một chữ hoa."""
    for ch in s:
        if ch.isupper():
            return True
    return False


def long_enough(s, n):
    """Trả về True nếu s dài ít nhất n ký tự."""
    return len(s) >= n


def is_strong(password):
    """Trả về True nếu password dài từ 10 ký tự, có chữ số và chữ hoa."""
    return long_enough(password, 10) and has_digit(password) and has_upper(password)


if __name__ == "__main__":
    assert is_strong("Hackathon2027")
    assert not is_strong("hackathon2027")   # thiếu chữ hoa
    assert not is_strong("HackathonAI")     # thiếu chữ số
    assert not is_strong("Hack2027")        # quá ngắn
    assert not is_strong("")
    print("OK")
'''),
    ],
    ["Hàm không có return trả về gì?",
     "Docstring nên nêu những thông tin nào?",
     "Lợi ích của việc tách is_strong thành ba hàm con là gì?"]),
]
