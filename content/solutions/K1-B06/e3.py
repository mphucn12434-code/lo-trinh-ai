c = 2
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
