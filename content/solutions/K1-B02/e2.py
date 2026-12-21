score = float(input("Nhập điểm hệ 10: "))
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
