grades = {"Giải tích 1": 7.5, "Đại số tuyến tính": 8.0}
grades["Vật lý 1"] = 6.5
grades["Giải tích 1"] = 8.0
print(len(grades))
print("Vật lý 1" in grades)
print("Hoá học" in grades)
del grades["Vật lý 1"]
for course, score in grades.items():
    print(course, score)
print(grades.get("Hoá học", "chưa có điểm"))
