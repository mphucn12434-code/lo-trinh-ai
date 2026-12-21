class Money:
    """Một số tiền nguyên tính bằng đồng."""

    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return f"{self.amount:,}".replace(",", ".") + " đ"


if __name__ == "__main__":
    assert str(Money(1250000)) == "1.250.000 đ"
    assert str(Money(500)) == "500 đ"
    assert str(Money(0)) == "0 đ"
    assert f"Học phí: {Money(15000000)}" == "Học phí: 15.000.000 đ"
    print("OK")
