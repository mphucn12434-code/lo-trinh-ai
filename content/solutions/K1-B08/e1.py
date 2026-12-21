x = 10


def f(x):
    x = x + 1
    return x


def g():
    y = x * 2
    return y


print(f(3))
print(x)
print(g())
