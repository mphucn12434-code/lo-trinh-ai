class Stack:
    """Ngăn xếp: vào sau, ra trước."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("stack rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("stack rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0


def balanced(text):
    """Trả về True nếu các dấu ngoặc (), [], {} trong text cân bằng."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    try:
        s.pop()
        raised = False
    except IndexError:
        raised = True
    assert raised
    assert balanced("([]{})")
    assert balanced("f(a[0]) + {x: (1, 2)}")
    assert not balanced("([)]")
    assert not balanced("((")
    assert not balanced(")")
    assert balanced("")
    print("OK")
