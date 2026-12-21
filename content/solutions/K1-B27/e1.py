import csv


def write_sample(path):
    """Tạo file CSV mẫu gồm dòng tiêu đề và ba dòng dữ liệu."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score"])
        writer.writerow(["An", 8.5])
        writer.writerow(["Bình", 7])
        writer.writerow(["Chi", 9.25])


def read_rows(path):
    """Đọc file CSV có dòng tiêu đề. Trả về list các dict."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    write_sample("scores.csv")
    rows = read_rows("scores.csv")
    assert len(rows) == 3
    assert list(rows[0].keys()) == ["name", "score"]
    assert rows[0] == {"name": "An", "score": "8.5"}
    assert rows[1]["name"] == "Bình"
    assert float(rows[2]["score"]) == 9.25
    print("OK")
