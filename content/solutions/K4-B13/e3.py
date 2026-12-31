import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated
import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.testclient import TestClient
from pwdlib import PasswordHash
from pydantic import BaseModel

app = FastAPI()
BI_MAT = secrets.token_hex(32)
bam = PasswordHash.recommended()
NGUOI_DUNG = {"an": {"ten": "an", "mat_khau_bam": bam.hash("cu-123")}}
oauth2 = OAuth2PasswordBearer(tokenUrl="token")


def tao_token(ten, phut=30):
    return jwt.encode({"sub": ten, "exp": datetime.now(timezone.utc) + timedelta(minutes=phut)}, BI_MAT, algorithm="HS256")


@app.post("/token")
def dang_nhap(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    nd = NGUOI_DUNG.get(form.username)
    if not nd or not bam.verify(form.password, nd["mat_khau_bam"]):
        raise HTTPException(status_code=401, detail="sai tên hoặc mật khẩu", headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": tao_token(nd["ten"]), "token_type": "bearer"}


def nguoi_hien_tai(token: Annotated[str, Depends(oauth2)]):
    try:
        ten = jwt.decode(token, BI_MAT, algorithms=["HS256"])["sub"]
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="token hết hạn", headers={"WWW-Authenticate": "Bearer"})
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="token không hợp lệ", headers={"WWW-Authenticate": "Bearer"})
    return NGUOI_DUNG[ten]


class DoiMatKhau(BaseModel):
    cu: str
    moi: str


@app.post("/doi-mat-khau")
def doi_mat_khau(body: DoiMatKhau, nd: Annotated[dict, Depends(nguoi_hien_tai)]):
    if not bam.verify(body.cu, nd["mat_khau_bam"]):
        raise HTTPException(status_code=400, detail="mật khẩu cũ sai")
    nd["mat_khau_bam"] = bam.hash(body.moi)
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    het_han = tao_token("an", phut=-1)
    r = c.post("/doi-mat-khau", json={"cu": "cu-123", "moi": "moi-456"}, headers={"Authorization": f"Bearer {het_han}"})
    assert r.status_code == 401 and r.json()["detail"] == "token hết hạn"
    tk = c.post("/token", data={"username": "an", "password": "cu-123"}).json()["access_token"]
    dau = {"Authorization": f"Bearer {tk}"}
    assert c.post("/doi-mat-khau", json={"cu": "sai", "moi": "moi-456"}, headers=dau).status_code == 400
    assert c.post("/doi-mat-khau", json={"cu": "cu-123", "moi": "moi-456"}, headers=dau).json() == {"ok": True}
    assert c.post("/token", data={"username": "an", "password": "cu-123"}).status_code == 401
    assert c.post("/token", data={"username": "an", "password": "moi-456"}).status_code == 200
    print("OK")
