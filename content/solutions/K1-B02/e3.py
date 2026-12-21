text = input("Nhập năm: ")
if not text.isdigit():
    print("Hãy nhập một số nguyên dương")
else:
    year = int(text)
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(f"{year} là năm nhuận, tháng 2 có 29 ngày")
    else:
        print(f"{year} không nhuận, tháng 2 có 28 ngày")
