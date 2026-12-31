from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
NHAT_KY = []


def ghi_nhat_ky():
    NHAT_KY.append("bat_dau")
    try:
        yield
    except Exception:
        NHAT_KY.append("ket_thuc:loi")
        raise
    else:
        NHAT_KY.append("ket_thuc:thanh_cong")


@app.get("/tinh/{n}", dependencies=[Depends(ghi_nhat_ky)])
def tinh(n: int):
    if n < 0:
        raise HTTPException(status_code=400, detail="n phải không âm")
    return {"tong": n * (n + 1) // 2}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/tinh/10").json() == {"tong": 55}
    assert c.get("/tinh/-1").status_code == 400
    assert NHAT_KY == ["bat_dau", "ket_thuc:thanh_cong", "bat_dau", "ket_thuc:loi"], NHAT_KY
    print("OK")
