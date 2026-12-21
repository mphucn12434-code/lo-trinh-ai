s = "Introduction to Computer Science"
count = 0
for ch in s.lower():
    if ch in "aeiou":
        count += 1
print(count)
