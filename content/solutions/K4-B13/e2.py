import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated
import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.testclient import TestClient
from pwdlib import PasswordHash

app = FastAPI()
BI_MAT = os.environ.get("BI_MAT") or secrets.token_hex(32)   # thiếu biến môi trường thì khoá tạm, chỉ để chạy thử
THUAT_TOAN = "HS256"
bam = PasswordHash.recommended()
NGUOI_DUNG = {"an": {"ten": "an", "ho_ten": "Nguyễn An", "mat_khau_bam": bam.hash("mat-khau-cua-an")}}
oauth2 = OAuth2PasswordBearer(tokenUrl="token")


def tao_token(ten):
    het_han = datetime.now(timezone.utc) + timedelta(minutes=30)
    return jwt.encode({"sub": ten, "exp": het_han}, BI_MAT, algorithm=THUAT_TOAN)


@app.post("/token")
def dang_nhap(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    nd = NGUOI_DUNG.get(form.username)
    if not nd or not bam.verify(form.password, nd["mat_khau_bam"]):
        raise HTTPException(status_code=401, detail="sai tên hoặc mật khẩu", headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": tao_token(nd["ten"]), "token_type": "bearer"}


def nguoi_hien_tai(token: Annotated[str, Depends(oauth2)]):
    loi = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="token không hợp lệ", headers={"WWW-Authenticate": "Bearer"})
    try:
        ten = jwt.decode(token, BI_MAT, algorithms=[THUAT_TOAN]).get("sub")
    except jwt.InvalidTokenError:
        raise loi
    if ten not in NGUOI_DUNG:
        raise loi
    return NGUOI_DUNG[ten]


@app.get("/toi")
def toi(nd: Annotated[dict, Depends(nguoi_hien_tai)]):
    return {"ten": nd["ten"], "ho_ten": nd["ho_ten"]}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.post("/token", data={"username": "an", "password": "sai"}).status_code == 401
    r = c.get("/toi"); assert r.status_code == 401 and r.headers["www-authenticate"] == "Bearer"
    tk = c.post("/token", data={"username": "an", "password": "mat-khau-cua-an"}).json()
    assert tk["token_type"] == "bearer"
    assert c.get("/toi", headers={"Authorization": f"Bearer {tk['access_token']}"}).json() == {"ten": "an", "ho_ten": "Nguyễn An"}
    hong = tk["access_token"][:-2] + ("aa" if not tk["access_token"].endswith("aa") else "bb")
    assert c.get("/toi", headers={"Authorization": f"Bearer {hong}"}).status_code == 401
    assert "mat-khau-cua-an" not in NGUOI_DUNG["an"]["mat_khau_bam"]
    print("OK")
