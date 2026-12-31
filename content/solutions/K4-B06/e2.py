from typing import Annotated
from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.testclient import TestClient

app = FastAPI()


def chi_chu_va_cach(s):
    return all(ch.isalpha() or ch == " " for ch in s)


@app.get("/doi/{ma}/thanh-vien")
def thanh_vien(ma: Annotated[int, Path(ge=1, le=999)],
               ten: Annotated[str | None, Query(min_length=2, max_length=30)] = None,
               vai_tro: Annotated[list[str], Query()] = []):
    if ten is not None and not chi_chu_va_cach(ten):
        raise HTTPException(status_code=422, detail="ten chỉ gồm chữ cái và dấu cách")
    return {"ma": ma, "ten": ten.strip().title() if ten else None, "vai_tro": sorted(set(vai_tro))}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/doi/0/thanh-vien").status_code == 422
    assert c.get("/doi/1000/thanh-vien").status_code == 422
    r = c.get("/doi/12/thanh-vien", params=[("vai_tro", "dev"), ("vai_tro", "pm"), ("vai_tro", "dev")])
    assert r.json() == {"ma": 12, "ten": None, "vai_tro": ["dev", "pm"]}
    assert c.get("/doi/12/thanh-vien", params={"ten": "a"}).status_code == 422
    assert c.get("/doi/12/thanh-vien", params={"ten": "nguyễn an"}).json()["ten"] == "Nguyễn An"
    assert c.get("/doi/12/thanh-vien", params={"ten": "an1"}).status_code == 422
    print("OK")
