class Account:
    """Tài khoản có chủ và số dư."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("số dư không đủ")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}: {self.balance}"


class SavingsAccount(Account):
    """Tài khoản tiết kiệm có lãi suất năm."""

    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        self.deposit(self.balance * self.rate)

    def __str__(self):
        return super().__str__() + f" (lãi {self.rate * 100}%/năm)"


if __name__ == "__main__":
    a = Account("An", 500)
    a.deposit(200)
    a.withdraw(100)
    assert a.balance == 600
    assert str(a) == "An: 600"
    try:
        a.withdraw(10000)
        raised = False
    except ValueError:
        raised = True
    assert raised and a.balance == 600
    s = SavingsAccount("Bình", 1000, 0.05)
    s.add_interest()
    assert s.balance == 1050.0
    assert str(s) == "Bình: 1050.0 (lãi 5.0%/năm)"
    s.withdraw(50)                    # method kế thừa
    assert s.balance == 1000.0
    print("OK")
