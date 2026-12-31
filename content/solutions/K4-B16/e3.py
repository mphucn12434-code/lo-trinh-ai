import tempfile
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.testclient import TestClient

thu_muc = Path(tempfile.mkdtemp())
(thu_muc / "index.html").write_text("<!doctype html><title>Demo</title><h1>Đội Rồng</h1>", encoding="utf-8")
(thu_muc / "style.css").write_text("h1 { color: navy }", encoding="utf-8")

app = FastAPI(docs_url="/tai-lieu", redoc_url=None)
app.mount("/static", StaticFiles(directory=thu_muc), name="static")


@app.get("/")
def goc():
    return {"xem": "/static/index.html"}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.get("/static/index.html")
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/html") and "Đội Rồng" in r.text
    assert c.get("/static/style.css").headers["content-type"].startswith("text/css")
    assert c.get("/static/khong-co.css").status_code == 404
    assert c.get("/tai-lieu").status_code == 200 and c.get("/docs").status_code == 404 and c.get("/redoc").status_code == 404
    print("OK")
