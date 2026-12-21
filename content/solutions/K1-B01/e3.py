g = 9.8
h = 20
t = (2 * h / g) ** 0.5
v = g * t
print(round(t, 2), round(v, 2))

h = 45
print(round(t, 2))  # t vẫn gắn với giá trị tính từ h = 20

t = (2 * h / g) ** 0.5
v = g * t
print(round(t, 2), round(v, 2))
