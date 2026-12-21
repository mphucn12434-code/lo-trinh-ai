class SimpleHashMap:
    """Bảng băm cho key là chuỗi, xử lý va chạm bằng danh sách trong mỗi ngăn."""

    def __init__(self, buckets):
        self.table = []
        for i in range(buckets):
            self.table.append([])
        self.size = 0

    def _index(self, key):
        return sum(ord(ch) for ch in key) % len(self.table)

    def put(self, key, value):
        bucket = self.table[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1

    def get(self, key):
        for pair in self.table[self._index(key)]:
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)

    def __len__(self):
        return self.size

    def longest_chain(self):
        return max(len(bucket) for bucket in self.table)


if __name__ == "__main__":
    m = SimpleHashMap(8)
    m.put("ab", 1)
    m.put("ba", 2)                 # cùng tổng mã ký tự với "ab": va chạm
    m.put("python", 3)
    assert m.get("ab") == 1 and m.get("ba") == 2 and m.get("python") == 3
    assert len(m) == 3
    assert m.longest_chain() >= 2
    m.put("ab", 10)
    assert m.get("ab") == 10 and len(m) == 3
    try:
        m.get("java")
        raised = False
    except KeyError:
        raised = True
    assert raised
    big = SimpleHashMap(16)
    for k in range(200):
        big.put(f"key{k}", k)
    assert len(big) == 200
    assert all(big.get(f"key{k}") == k for k in range(200))
    print("OK")
