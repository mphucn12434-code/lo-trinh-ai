import csv

FIELDS = ["category", "amount"]


def load_expenses(path):
    """Đọc file chi tiêu. Trả về (list dict với amount là int, số dòng bị bỏ qua)."""
    try:
        f = open(path, newline="", encoding="utf-8")
    except FileNotFoundError:
        return ([], 0)
    rows = []
    skipped = 0
    with f:
        for row in csv.DictReader(f):
            try:
                amount = int(row["amount"])
            except ValueError:
                skipped += 1
                continue
            rows.append({"category": row["category"], "amount": amount})
    return (rows, skipped)


def save_expenses(path, rows):
    """Ghi list dict chi tiêu ra file CSV có dòng tiêu đề."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    assert load_expenses("khong_co.csv") == ([], 0)
    data = [{"category": "ăn trưa", "amount": 35000},
            {"category": "sách", "amount": 120000},
            {"category": "ăn trưa", "amount": 40000}]
    save_expenses("expenses.csv", data)
    loaded, skipped = load_expenses("expenses.csv")
    assert loaded == data and skipped == 0
    assert isinstance(loaded[0]["amount"], int)
    with open("expenses.csv", "a", newline="", encoding="utf-8") as f:
        f.write("xe buýt,bảy nghìn\n")
    loaded, skipped = load_expenses("expenses.csv")
    assert len(loaded) == 3 and skipped == 1
    print("OK")
