class Ticket:
    """Phiếu yêu cầu có số thứ tự tăng dần."""

    next_id = 1

    def __init__(self, title):
        self.title = title
        self.id = Ticket.next_id
        Ticket.next_id += 1


if __name__ == "__main__":
    a = Ticket("Sửa lỗi đăng nhập")
    b = Ticket("Thêm trang tiến độ")
    c = Ticket("Viết README")
    assert (a.id, b.id, c.id) == (1, 2, 3)
    assert Ticket.next_id == 4
    assert a.next_id == 4          # đọc qua instance vẫn thấy class variable
    print("OK")
