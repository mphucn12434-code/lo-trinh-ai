L = [3, 1, 2]
L.append(5)
L.extend([4, 1])
L.remove(1)
last = L.pop()
L.sort()
L.reverse()
print(L, last)

M = L.sort()
print(M)
print(L)
