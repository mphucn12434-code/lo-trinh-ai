import logging

log = logging.getLogger("diem")


def doc_diem(dong):
    """Trả về (tên, điểm) hoặc None nếu dòng hỏng."""
    try:
        ten, diem = dong.split(",")
        diem = float(diem)
    except ValueError:
        log.error("Dòng hỏng: %r", dong)
        return None
    if not 0 <= diem <= 10:
        log.warning("Điểm ngoài khoảng 0-10: %r", dong)
    log.debug("Đọc được %s = %s", ten, diem)
    return ten, diem


class Dem(logging.Handler):
    """Handler gom các bản ghi log để đếm trong ca thử."""
    def __init__(self):
        super().__init__()
        self.ban_ghi = []

    def emit(self, record):
        self.ban_ghi.append(record.levelname)


if __name__ == "__main__":
    dem = Dem()
    log.addHandler(dem)
    dong_thu = ["An,8.5", "Binh,11", "hong"]

    log.setLevel(logging.WARNING)
    ket_qua = [doc_diem(d) for d in dong_thu]
    assert ket_qua == [("An", 8.5), ("Binh", 11.0), None]
    assert dem.ban_ghi == ["WARNING", "ERROR"]
    print("mức WARNING:", len(dem.ban_ghi), "dòng log")

    dem.ban_ghi.clear()
    log.setLevel(logging.DEBUG)
    for d in dong_thu:
        doc_diem(d)
    assert dem.ban_ghi == ["DEBUG", "WARNING", "DEBUG", "ERROR"]
    print("mức DEBUG:", len(dem.ban_ghi), "dòng log")
    print("OK")
