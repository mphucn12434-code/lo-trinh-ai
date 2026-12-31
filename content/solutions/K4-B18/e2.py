import logging
from datetime import date
from fastapi import FastAPI
from fastapi.testclient import TestClient

logger = logging.getLogger(__name__)
BAI = [{"id": 1, "ngay_nop": "2027-07-01"}, {"id": 2, "ngay_nop": None}, {"id": 3, "ngay_nop": "2027-07-02"}]


def loc_cu(ngay):   # bản cũ: giữ lại để chứng minh lỗi
    return [b for b in BAI if b["ngay_nop"].startswith(ngay)]


app = FastAPI()


@app.get("/loc")
def loc(ngay: date):
    bo_qua = 0
    kq = []
    for b in BAI:
        if b["ngay_nop"] is None:
            bo_qua += 1
            continue
        if date.fromisoformat(b["ngay_nop"]) == ngay:
            kq.append(b["id"])
    logger.debug("lọc ngày %s: %d khớp, bỏ qua %d bản ghi thiếu ngày", ngay, len(kq), bo_qua)
    return {"ids": kq}


class BatLog(logging.Handler):
    def __init__(self):
        super().__init__(); self.dong = []

    def emit(self, record):
        self.dong.append(self.format(record))


if __name__ == "__main__":
    try:
        loc_cu("2027-07-01")
    except AttributeError:
        pass
    else:
        raise AssertionError("bản cũ phải lỗi với None")
    bat = BatLog(); bat.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
    logger.addHandler(bat); logger.setLevel(logging.DEBUG)
    c = TestClient(app)
    assert c.get("/loc", params={"ngay": "2027-07-01"}).json() == {"ids": [1]}
    assert c.get("/loc", params={"ngay": "31/02/2027"}).status_code == 422
    assert any("bỏ qua 1" in d and d.startswith("DEBUG") for d in bat.dong), bat.dong
    print("OK")
