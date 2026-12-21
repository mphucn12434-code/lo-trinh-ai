def group_by_class(students):
    """Nhận dict tên -> lớp. Trả về dict lớp -> list tên đã sắp xếp."""
    groups = {}
    for name, cls in students.items():
        if cls not in groups:
            groups[cls] = []
        groups[cls].append(name)
    for cls in groups:
        groups[cls].sort()
    return groups


if __name__ == "__main__":
    students = {"Chi": "71CS1", "Bình": "71CS2", "An": "71CS1"}
    assert group_by_class(students) == {"71CS1": ["An", "Chi"], "71CS2": ["Bình"]}
    assert group_by_class({}) == {}
    point_names = {(0, 0): "gốc toạ độ"}       # tuple làm key được
    assert point_names[(0, 0)] == "gốc toạ độ"
    try:
        bad = {[0, 0]: "gốc toạ độ"}            # list thì không
        raised = False
    except TypeError:
        raised = True
    assert raised
    print("OK")
