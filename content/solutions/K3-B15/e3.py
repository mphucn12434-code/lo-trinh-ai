import json


def van_ban(o):
    nguon = o.get("source", "")
    return "".join(nguon) if isinstance(nguon, list) else nguon


def kiem_tra_notebook(duong_dan):
    """Trả về list các yêu cầu chưa đạt của notebook sản phẩm K3."""
    with open(duong_dan, encoding="utf-8") as f:
        cells = json.load(f)["cells"]
    loi = []
    markdown = [o for o in cells if o["cell_type"] == "markdown"]
    code = [o for o in cells if o["cell_type"] == "code"]

    if not cells or cells[0]["cell_type"] != "markdown" or not van_ban(cells[0]).lstrip().startswith("# "):
        loi.append("ô đầu tiên phải là markdown có tiêu đề cấp 1")
    if not any("NASA" in van_ban(o) and "https://" in van_ban(o) for o in markdown):
        loi.append("thiếu ô ghi nguồn dữ liệu (NASA, có địa chỉ https)")
    so_hinh = sum(1 for o in code if any("image/png" in out.get("data", {}) for out in o.get("outputs", [])))
    if so_hinh < 3:
        loi.append(f"mới có {so_hinh} đồ thị, cần từ 3")
    thu_tu = [o.get("execution_count") for o in code]
    if None in thu_tu or thu_tu != sorted(thu_tu):
        loi.append("các ô code chưa được chạy lại theo thứ tự từ trên xuống")
    if not markdown or "Kết luận" not in van_ban(markdown[-1]):
        loi.append("ô markdown cuối cùng phải là phần Kết luận")
    return loi


def o_md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text}


def o_code(n, co_hinh):
    outputs = [{"output_type": "display_data", "data": {"image/png": "iVBORw0KGgo="}, "metadata": {}}] if co_hinh else []
    return {"cell_type": "code", "metadata": {}, "execution_count": n, "source": "pass", "outputs": outputs}


def ghi(ten, cells):
    with open(ten, "w", encoding="utf-8") as f:
        json.dump({"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 5}, f)


if __name__ == "__main__":
    ghi("dat.ipynb", [
        o_md("# Nhiệt độ toàn cầu thay đổi thế nào từ 1961?"),
        o_md("Nguồn: NASA GISS, GISTEMP v4, https://data.giss.nasa.gov/gistemp/, truy cập ngày ..."),
        o_code(1, False), o_code(2, True), o_code(3, True), o_code(4, True),
        o_md("## Kết luận\nXu hướng ... kèm giới hạn của phân tích."),
    ])
    ghi("thieu.ipynb", [
        o_md("# Phân tích"),
        o_code(3, True), o_code(1, False),
        o_md("## Kết luận"),
    ])
    assert kiem_tra_notebook("dat.ipynb") == []
    thieu = kiem_tra_notebook("thieu.ipynb")
    for dong in thieu:
        print("CHƯA ĐẠT:", dong)
    assert len(thieu) == 3
    print("OK")
