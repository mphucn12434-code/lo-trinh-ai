items = [5, 2, 9, 1]
for i in range(len(items) - 1):
    smallest = i
    for j in range(i + 1, len(items)):
        if items[j] < items[smallest]:
            smallest = j
    items[i], items[smallest] = items[smallest], items[i]
    print(items)
