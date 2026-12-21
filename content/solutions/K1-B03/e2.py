n = 100
total = 0
for k in range(1, n):
    if k % 3 == 0 or k % 5 == 0:
        total += k
print(total)
