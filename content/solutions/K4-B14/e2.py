import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
DEM = {"n": 0}


@app.middleware("http")
async def danh_so(request: Request, call_next):
    DEM["n"] += 1
    so = DEM["n"]
    bat_dau = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Request-Id"] = str(so)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - bat_dau:.6f}"
    return response


app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5500", "https://doi-rong.github.io"],
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


@app.get("/ping")
def ping():
    return {"pong": True}


if __name__ == "__main__":
    c = TestClient(app)
    a, b = c.get("/ping"), c.get("/ping")
    assert a.headers["x-request-id"] == "1" and b.headers["x-request-id"] == "2" and float(a.headers["x-process-time"]) >= 0
    pre = c.options("/ping", headers={"Origin": "http://localhost:5500", "Access-Control-Request-Method": "POST"})
    assert pre.status_code == 200 and pre.headers["access-control-allow-origin"] == "http://localhost:5500"
    la = c.options("/ping", headers={"Origin": "http://ke-la.example", "Access-Control-Request-Method": "POST"})
    assert "access-control-allow-origin" not in la.headers
    print("OK")
