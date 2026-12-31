from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
MON = [{"ma": "GT1", "ten": "Giải tích 1"}, {"ma": "DSTT", "ten": "Đại số tuyến tính"}, {"ma": "VL1", "ten": "Vật lý 1"}]


@app.get("/")
def goc():
    return {"ten_app": "bang-diem", "phien_ban": "0.1"}


@app.get("/mon-hoc")
def mon_hoc():
    return MON


@app.get("/suc-khoe")
def suc_khoe():
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/").json() == {"ten_app": "bang-diem", "phien_ban": "0.1"}
    r = c.get("/mon-hoc"); assert r.status_code == 200 and [m["ma"] for m in r.json()] == ["GT1", "DSTT", "VL1"]
    assert c.get("/suc-khoe").json() == {"ok": True}
    paths = set(c.get("/openapi.json").json()["paths"])
    assert {"/", "/mon-hoc", "/suc-khoe"} <= paths, paths
    assert c.get("/khong-co").status_code == 404
    print("OK")
