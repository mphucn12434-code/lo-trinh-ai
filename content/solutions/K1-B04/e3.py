n = 2027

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
