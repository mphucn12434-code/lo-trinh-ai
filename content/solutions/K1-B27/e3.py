import csv
import sys


def handle(line, expenses):
    """Xử lý một dòng lệnh trên list expenses. Trả về chuỗi cần in."""
    parts = line.split()
    if len(parts) == 0:
        return "Lệnh không hợp lệ"
    command = parts[0]
    if command == "add":
        if len(parts) != 3:
            return "Cách dùng: add <mục> <số tiền>"
        try:
            amount = int(parts[2])
        except ValueError:
            return "Số tiền phải là số nguyên"
        expenses.append({"category": parts[1], "amount": amount})
        return f"Đã thêm: {parts[1]} {amount}"
    if command == "total":
        return f"Tổng: {sum(e['amount'] for e in expenses)}"
    if command == "report":
        by_category = {}
        for e in expenses:
            by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
        return "\n".join(f"{c}: {by_category[c]}" for c in sorted(by_category))
    return "Lệnh không hợp lệ"


def save(path, expenses):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def main():
    expenses = []
    prompt = "> " if sys.stdin.isatty() else ""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            line = "quit"
        if line.strip() == "quit":
            save("expenses.csv", expenses)
            print(f"Đã lưu {len(expenses)} dòng vào expenses.csv")
            break
        print(handle(line, expenses))


if __name__ == "__main__":
    main()
