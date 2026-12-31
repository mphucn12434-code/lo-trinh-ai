from decimal import ROUND_HALF_UP, Decimal
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def lam_tron_2(x):
    return float(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


@app.post("/trung-binh")
def trung_binh(diem: list[float]):
    if not diem:   # trước đây chia cho 0 và trả 500
        raise HTTPException(status_code=422, detail="danh sách điểm rỗng")
    return {"trung_binh": lam_tron_2(sum(diem) / len(diem))}


client = TestClient(app)


def test_regression_list_rong():
    """Regression: list rỗng từng gây ZeroDivisionError và 500; nay phải là 422 có thông điệp."""
    r = client.post("/trung-binh", json=[])
    assert r.status_code == 422 and "rỗng" in r.json()["detail"]


def test_lam_tron_half_up():
    """Quy ước: làm tròn nửa lên (7,345 thành 7,35), không dùng round() mặc định của Python."""
    assert client.post("/trung-binh", json=[7.345]).json() == {"trung_binh": 7.35}
    assert client.post("/trung-binh", json=[8, 7.5, 9]).json() == {"trung_binh": 8.17}


if __name__ == "__main__":
    test_regression_list_rong()
    test_lam_tron_half_up()
    print("OK")
