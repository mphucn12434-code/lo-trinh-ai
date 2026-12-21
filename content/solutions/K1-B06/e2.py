low = 0.0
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
