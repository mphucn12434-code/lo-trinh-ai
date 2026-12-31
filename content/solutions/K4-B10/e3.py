from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.testclient import TestClient

app = FastAPI()
CHU_KY = {b"\x89PNG": "png", b"\xff\xd8\xff": "jpeg"}


def dinh_dang(dau):
    for ky, ten in CHU_KY.items():
        if dau.startswith(ky):
            return ten
    return None


@app.post("/anh-demo")
async def anh_demo(anh: list[UploadFile]):
    if not 1 <= len(anh) <= 3:
        raise HTTPException(status_code=422, detail="gửi từ 1 đến 3 ảnh")
    kq = []
    for f in anh:
        loai = dinh_dang(await f.read(8))
        if loai is None:
            raise HTTPException(status_code=415, detail=f"{f.filename} không phải PNG hay JPEG")
        kq.append({"ten": f.filename, "dinh_dang": loai})
    return kq


if __name__ == "__main__":
    c = TestClient(app)
    png = b"\x89PNG\r\n\x1a\n" + b"\0" * 20
    jpg = b"\xff\xd8\xff\xe0" + b"\0" * 20
    r = c.post("/anh-demo", files=[("anh", ("a.png", png, "image/png")), ("anh", ("b.jpg", jpg, "image/jpeg"))])
    assert r.json() == [{"ten": "a.png", "dinh_dang": "png"}, {"ten": "b.jpg", "dinh_dang": "jpeg"}], r.text
    assert c.post("/anh-demo", files=[("anh", ("gia.png", b"xin chao", "image/png"))]).status_code == 415
    assert c.post("/anh-demo", files=[("anh", (f"{i}.png", png, "image/png")) for i in range(4)]).status_code == 422
    print("OK")
