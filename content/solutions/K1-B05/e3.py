n = 10
previous_error = 0.0
while n <= 100000:
    total = 0.0
    for i in range(n):
        total += 0.1
    error = abs(total - n / 10)
    print(n, total == n / 10, error > previous_error)
    previous_error = error
    n = n * 100
