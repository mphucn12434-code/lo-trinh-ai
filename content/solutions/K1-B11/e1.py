a = [1, 2, 3]
b = a
c = a[:]
a.append(4)
print(b)
print(c)
print(a is b, a is c, a == c)
c.append(4)
print(a == c, a is c)
