target = 10
epsilon = 0.01
step = 0.0001
guess = 0.0
num_guesses = 0
while abs(guess**3 + guess - target) >= epsilon and guess <= 3:
    guess += step
    num_guesses += 1
if abs(guess**3 + guess - target) >= epsilon:
    print("Không tìm được nghiệm trong [0, 3]")
else:
    print(round(guess, 4), num_guesses)
