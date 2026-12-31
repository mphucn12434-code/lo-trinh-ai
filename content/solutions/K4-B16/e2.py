# Khi tách thư mục: app/main.py, app/routers/doi.py, app/routers/bai_nop.py, app/dependencies.py; main import router từ routers.
from typing import Annotated
from fastapi import APIRouter, BackgroundTasks, Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

NHAT_KY = []
DOI = {1: "Rồng", 2: "Hổ"}


def kiem_khoa(x_api_key: Annotated[str | None, Header()] = None):
    if x_api_key != "demo":
        raise HTTPException(status_code=401, detail="thiếu khoá")


doi_router = APIRouter(prefix="/doi", tags=["doi"])


@doi_router.get("/")
def ds_doi():
    return [{"id": k, "ten": v} for k, v in DOI.items()]


@doi_router.get("/{ma}")
def mot_doi(ma: int):
    if ma not in DOI:
        raise HTTPException(status_code=404, detail="không có đội")
    return {"id": ma, "ten": DOI[ma]}


class BaiNop(BaseModel):
    doi_id: int
    tieu_de: str


def ghi_nhat_ky(doi_id, tieu_de):
    NHAT_KY.append(f"đội {doi_id} nộp: {tieu_de}")


bai_router = APIRouter(prefix="/bai-nop", tags=["bai-nop"])


@bai_router.post("/", status_code=202)
def nop(bai: BaiNop, background_tasks: BackgroundTasks):
    if bai.doi_id not in DOI:
        raise HTTPException(status_code=404, detail="không có đội")
    background_tasks.add_task(ghi_nhat_ky, bai.doi_id, bai.tieu_de)
    return {"da_nhan": True}


app = FastAPI(title="API hackathon", version="0.2.0",
              openapi_tags=[{"name": "doi", "description": "Đội thi"}, {"name": "bai-nop", "description": "Bài nộp"}])
app.include_router(doi_router, dependencies=[Depends(kiem_khoa)])
app.include_router(bai_router, dependencies=[Depends(kiem_khoa)])


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/doi/").status_code == 401 and c.post("/bai-nop/", json={"doi_id": 1, "tieu_de": "v1"}).status_code == 401
    dau = {"X-Api-Key": "demo"}
    assert c.get("/doi/2", headers=dau).json() == {"id": 2, "ten": "Hổ"}
    r = c.post("/bai-nop/", json={"doi_id": 1, "tieu_de": "bản 1"}, headers=dau)
    assert r.status_code == 202 and NHAT_KY == ["đội 1 nộp: bản 1"]
    tl = c.get("/openapi.json").json()
    assert tl["info"]["title"] == "API hackathon" and [t["name"] for t in tl["tags"]] == ["doi", "bai-nop"]
    print("OK")
