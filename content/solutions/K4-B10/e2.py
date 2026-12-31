from typing import Annotated
from fastapi import FastAPI, Form, HTTPException, UploadFile
from fastapi.testclient import TestClient

app = FastAPI()
TOI_DA = 50 * 1024


@app.post("/nop-bao-cao")
async def nop_bao_cao(ma_doi: Annotated[str, Form()],
                      tieu_de: Annotated[str, Form(min_length=5, max_length=80)],
                      bao_cao: UploadFile):
    if bao_cao.content_type not in ("text/markdown", "text/plain"):
        raise HTTPException(status_code=415, detail="chỉ nhận .md hoặc .txt")
    noi_dung = await bao_cao.read()
    if len(noi_dung) > TOI_DA:
        raise HTTPException(status_code=413, detail="tệp quá 50 KB")
    van_ban = noi_dung.decode("utf-8")
    return {"ma_doi": ma_doi, "tieu_de": tieu_de, "ten_tep": bao_cao.filename,
            "so_dong": len(van_ban.splitlines()), "so_tu": len(van_ban.split())}


if __name__ == "__main__":
    c = TestClient(app)
    md = "# Báo cáo\n\nĐội Rồng làm bảng điểm.\nXong.\n".encode()
    r = c.post("/nop-bao-cao", data={"ma_doi": "rong", "tieu_de": "Báo cáo tuần 1"}, files={"bao_cao": ("bc.md", md, "text/markdown")})
    assert r.status_code == 200 and r.json()["so_dong"] == 4 and r.json()["so_tu"] == 9 and r.json()["ten_tep"] == "bc.md", r.text
    assert c.post("/nop-bao-cao", data={"ma_doi": "rong", "tieu_de": "Báo cáo tuần 1"}, files={"bao_cao": ("bc.pdf", b"%PDF-1.4", "application/pdf")}).status_code == 415
    assert c.post("/nop-bao-cao", data={"ma_doi": "rong", "tieu_de": "Bc"}, files={"bao_cao": ("bc.md", md, "text/markdown")}).status_code == 422
    lon = b"a" * (TOI_DA + 1)
    assert c.post("/nop-bao-cao", data={"ma_doi": "rong", "tieu_de": "Báo cáo tuần 1"}, files={"bao_cao": ("bc.txt", lon, "text/plain")}).status_code == 413
    print("OK")
