from typing import Annotated
import pytest
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/xep-loai")
def xep_loai(diem: Annotated[float, Query(ge=0, le=10)]):
    if diem < 5:
        loai = "yeu"
    elif diem < 6.5:
        loai = "trung_binh"
    elif diem < 8:
        loai = "kha"
    else:
        loai = "gioi"
    return {"diem": diem, "xep_loai": loai}


client = TestClient(app)
CA = [(0, "yeu"), (4.9, "yeu"), (5, "trung_binh"), (6.4, "trung_binh"), (6.5, "kha"), (7.9, "kha"), (8, "gioi"), (10, "gioi")]
CA_LOI = [-0.1, 10.1, "abc"]


@pytest.mark.parametrize("diem,mong_doi", CA)
def test_xep_loai(diem, mong_doi):
    r = client.get("/xep-loai", params={"diem": diem})
    assert r.status_code == 200 and r.json()["xep_loai"] == mong_doi


@pytest.mark.parametrize("diem", CA_LOI)
def test_ngoai_doan(diem):
    assert client.get("/xep-loai", params={"diem": diem}).status_code == 422


if __name__ == "__main__":
    for d, m in CA:
        test_xep_loai(d, m)
    for d in CA_LOI:
        test_ngoai_doan(d)
    print("OK")
