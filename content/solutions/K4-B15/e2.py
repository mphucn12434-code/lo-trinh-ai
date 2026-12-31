from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Query, Response
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine, select


class DoiBase(SQLModel):
    ten: str = Field(index=True)
    truong: str
    so_thanh_vien: int = 1


class Doi(DoiBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    ghi_chu_noi_bo: str | None = None


class DoiTao(DoiBase):
    ghi_chu_noi_bo: str | None = None


class DoiXem(DoiBase):
    id: int


class DoiCapNhat(SQLModel):
    ten: str | None = None
    truong: str | None = None
    so_thanh_vien: int | None = None


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/doi", response_model=DoiXem, status_code=201)
def tao(doi: DoiTao, session: SessionDep):
    db = Doi.model_validate(doi)
    session.add(db); session.commit(); session.refresh(db)
    return db


@app.get("/doi", response_model=list[DoiXem])
def danh_sach(session: SessionDep, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    return session.exec(select(Doi).offset(offset).limit(limit)).all()


@app.get("/doi/{ma}", response_model=DoiXem)
def xem(ma: int, session: SessionDep):
    doi = session.get(Doi, ma)
    if not doi:
        raise HTTPException(status_code=404, detail="không có đội")
    return doi


@app.patch("/doi/{ma}", response_model=DoiXem)
def cap_nhat(ma: int, body: DoiCapNhat, session: SessionDep):
    doi = session.get(Doi, ma)
    if not doi:
        raise HTTPException(status_code=404, detail="không có đội")
    doi.sqlmodel_update(body.model_dump(exclude_unset=True))
    session.add(doi); session.commit(); session.refresh(doi)
    return doi


@app.delete("/doi/{ma}", status_code=204)
def xoa(ma: int, session: SessionDep):
    doi = session.get(Doi, ma)
    if not doi:
        raise HTTPException(status_code=404, detail="không có đội")
    session.delete(doi); session.commit()
    return Response(status_code=204)


if __name__ == "__main__":
    with TestClient(app) as c:
        for ten in ("Rồng", "Hổ", "Phượng"):
            r = c.post("/doi", json={"ten": ten, "truong": "HUCE", "so_thanh_vien": 3, "ghi_chu_noi_bo": "bí mật"})
            assert r.status_code == 201 and "ghi_chu_noi_bo" not in r.json() and "bí mật" not in r.text
        assert [d["ten"] for d in c.get("/doi", params={"offset": 1, "limit": 1}).json()] == ["Hổ"]
        assert c.get("/doi", params={"limit": 101}).status_code == 422
        r = c.patch("/doi/2", json={"so_thanh_vien": 4}).json()
        assert r["ten"] == "Hổ" and r["so_thanh_vien"] == 4 and r["truong"] == "HUCE"
        assert c.delete("/doi/3").status_code == 204 and c.get("/doi/3").status_code == 404
        assert len(c.get("/doi").json()) == 2
    print("OK")
