import hashlib
from fastapi import FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
KHO: dict[int, "TaiKhoanLuu"] = {}


class TaiKhoanGoc(BaseModel):
    email: str
    ho_ten: str


class TaiKhoanTao(TaiKhoanGoc):
    mat_khau: str


class TaiKhoanXem(TaiKhoanGoc):
    id: int


class TaiKhoanLuu(TaiKhoanXem):
    mat_khau_bam: str


def bam_minh_hoa(mk):   # chỉ để minh hoạ; bài 13 dùng pwdlib với Argon2
    return hashlib.sha256(mk.encode()).hexdigest()


@app.post("/tai-khoan", status_code=status.HTTP_201_CREATED)
def tao(tk: TaiKhoanTao) -> TaiKhoanXem:
    ma = len(KHO) + 1
    KHO[ma] = TaiKhoanLuu(**tk.model_dump(exclude={"mat_khau"}), id=ma, mat_khau_bam=bam_minh_hoa(tk.mat_khau))
    return KHO[ma]


@app.get("/tai-khoan/{ma}")
def xem(ma: int) -> TaiKhoanXem:
    if ma not in KHO:
        raise HTTPException(status_code=404, detail="không có")
    return KHO[ma]


if __name__ == "__main__":
    c = TestClient(app)
    r = c.post("/tai-khoan", json={"email": "an@example.org", "ho_ten": "An", "mat_khau": "bi-mat"})
    assert r.status_code == 201 and set(r.json()) == {"id", "email", "ho_ten"}, r.text
    assert "bi-mat" not in r.text and "mat_khau" not in r.text
    assert set(c.get("/tai-khoan/1").json()) == {"id", "email", "ho_ten"}
    assert c.get("/tai-khoan/2").status_code == 404
    print("OK")
