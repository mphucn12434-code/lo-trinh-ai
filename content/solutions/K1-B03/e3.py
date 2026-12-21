n = 27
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
