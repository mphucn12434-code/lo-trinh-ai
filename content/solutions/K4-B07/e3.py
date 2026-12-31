from typing import Annotated
from fastapi import Body, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class GhiChu(BaseModel):
    noi_dung: str
    cong_khai: bool = False


@app.patch("/doi/{ma}/uu-tien")
def dat_uu_tien(ma: int, uu_tien: Annotated[int, Body(ge=1, le=5, embed=True)]):
    return {"ma": ma, "uu_tien": uu_tien}


@app.post("/doi/{ma}/ghi-chu")
def them_ghi_chu(ma: int, ghi_chu: Annotated[GhiChu, Body(embed=True)]):
    return {"ma": ma, "ghi_chu": ghi_chu.model_dump()}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.patch("/doi/3/uu-tien", json={"uu_tien": 3}).json() == {"ma": 3, "uu_tien": 3}
    assert c.patch("/doi/3/uu-tien", json={"uu_tien": 9}).status_code == 422
    r = c.post("/doi/3/ghi-chu", json={"ghi_chu": {"noi_dung": "nộp sớm"}})
    assert r.json() == {"ma": 3, "ghi_chu": {"noi_dung": "nộp sớm", "cong_khai": False}}
    assert c.post("/doi/3/ghi-chu", json={"noi_dung": "nộp sớm"}).status_code == 422
    print("OK")
