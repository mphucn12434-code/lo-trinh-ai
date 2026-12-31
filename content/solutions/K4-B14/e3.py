from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()
NHAT_KY = []


@app.middleware("http")
async def trong(request: Request, call_next):
    NHAT_KY.append("trong:vao")
    r = await call_next(request)
    NHAT_KY.append("trong:ra")
    return r


@app.middleware("http")
async def ngoai(request: Request, call_next):
    NHAT_KY.append("ngoai:vao")
    if request.headers.get("x-block") == "1":
        NHAT_KY.append("ngoai:chan")
        return JSONResponse(status_code=403, content={"detail": "bị chặn"})
    r = await call_next(request)
    NHAT_KY.append("ngoai:ra")
    return r


@app.get("/")
def goc():
    NHAT_KY.append("ham")
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/").status_code == 200
    assert NHAT_KY == ["ngoai:vao", "trong:vao", "ham", "trong:ra", "ngoai:ra"], NHAT_KY
    NHAT_KY.clear()
    assert c.get("/", headers={"X-Block": "1"}).status_code == 403
    assert NHAT_KY == ["ngoai:vao", "ngoai:chan"], NHAT_KY
    print("OK")
