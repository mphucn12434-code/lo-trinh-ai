from datetime import date
from typing import Annotated
from fastapi import FastAPI, HTTPException, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/bao-cao")
def bao_cao(tu_ngay: Annotated[date, Query(alias="from", description="Ngày đầu, dạng yyyy-mm-dd")],
            den_ngay: Annotated[date, Query(alias="to", description="Ngày cuối, tính cả ngày này")]):
    if den_ngay < tu_ngay:
        raise HTTPException(status_code=422, detail="to phải không trước from")
    return {"tu": tu_ngay.isoformat(), "den": den_ngay.isoformat(), "so_ngay": (den_ngay - tu_ngay).days + 1}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/bao-cao", params={"from": "2027-03-01", "to": "2027-03-03"}).json()["so_ngay"] == 3
    r = c.get("/bao-cao", params={"from": "2027-03-05", "to": "2027-03-03"})
    assert r.status_code == 422 and "không trước" in r.text
    assert c.get("/bao-cao", params={"from": "2027-03-01"}).status_code == 422
    assert c.get("/bao-cao", params={"from": "01/03/2027", "to": "2027-03-03"}).status_code == 422
    ps = c.get("/openapi.json").json()["paths"]["/bao-cao"]["get"]["parameters"]
    assert sorted(p["name"] for p in ps) == ["from", "to"] and all(p["required"] for p in ps)
    print("OK")
