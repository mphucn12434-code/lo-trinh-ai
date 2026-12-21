try:
    int("abc")
except ValueError:
    print("ValueError")

try:
    "3" + 3
except TypeError:
    print("TypeError")

try:
    [1, 2, 3][5]
except IndexError:
    print("IndexError")

try:
    10 / 0
except ZeroDivisionError:
    print("ZeroDivisionError")

try:
    print(undefined_name)
except NameError:
    print("NameError")
