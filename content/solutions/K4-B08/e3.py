from typing import Annotated
from fastapi import Cookie, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
KHOA = {"demo-123", "doi-rong-456"}
CHAO = {"vi": "Xin chào", "en": "Hello"}


@app.get("/toi")
def toi(x_api_key: Annotated[str, Header()],
        ngon_ngu: Annotated[str, Cookie()] = "vi",
        user_agent: Annotated[str | None, Header()] = None):
    if x_api_key not in KHOA:
        raise HTTPException(status_code=401, detail="khoá không hợp lệ")
    return {"loi_chao": CHAO.get(ngon_ngu, CHAO["vi"]), "user_agent": user_agent}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/toi").status_code == 422
    assert c.get("/toi", headers={"X-Api-Key": "sai"}).status_code == 401
    r = c.get("/toi", headers={"X-Api-Key": "demo-123", "User-Agent": "thu/1.0"}, cookies={"ngon_ngu": "en"})
    assert r.json() == {"loi_chao": "Hello", "user_agent": "thu/1.0"}
    assert c.get("/toi", headers={"x-api-key": "demo-123"}).json()["loi_chao"] == "Xin chào"
    print("OK")
