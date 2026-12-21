width = 1000.0
steps = 0
while width >= 0.001:
    width = width / 2
    steps += 1
print(steps)
