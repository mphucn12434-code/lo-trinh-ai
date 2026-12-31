from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Relationship, Session, SQLModel, create_engine, select


class Doi(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    ten: str
    bai_nop: list["BaiNop"] = Relationship(back_populates="doi")


class BaiNop(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    doi_id: int = Field(foreign_key="doi.id")
    tieu_de: str
    diem: float | None = None
    doi: Doi = Relationship(back_populates="bai_nop")


class BaiNopTao(SQLModel):
    tieu_de: str
    diem: float | None = None


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)


def get_session():
    with Session(engine) as s:
        yield s


SessionDep = Annotated[Session, Depends(get_session)]


@asynccontextmanager
async def lifespan(app):
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        for ten in ("Rồng", "Hổ", "Phượng"):
            s.add(Doi(ten=ten))
        s.commit()
    yield


app = FastAPI(lifespan=lifespan)


def lay_doi(ma, session):
    doi = session.get(Doi, ma)
    if not doi:
        raise HTTPException(status_code=404, detail="không có đội")
    return doi


@app.post("/doi/{ma}/bai-nop", status_code=201)
def them_bai(ma: int, body: BaiNopTao, session: SessionDep):
    lay_doi(ma, session)
    bai = BaiNop(doi_id=ma, **body.model_dump())
    session.add(bai); session.commit(); session.refresh(bai)
    return {"id": bai.id, "doi_id": bai.doi_id, "tieu_de": bai.tieu_de, "diem": bai.diem}


@app.get("/doi/{ma}/bai-nop")
def ds_bai(ma: int, session: SessionDep):
    doi = lay_doi(ma, session)
    return [{"tieu_de": b.tieu_de, "diem": b.diem} for b in doi.bai_nop]


@app.get("/bang-xep-hang")
def bang_xep_hang(session: SessionDep):
    hang = []
    for doi in session.exec(select(Doi)).all():
        diem = [b.diem for b in doi.bai_nop if b.diem is not None]
        hang.append({"doi": doi.ten, "diem_cao_nhat": max(diem) if diem else None})
    return sorted(hang, key=lambda h: (h["diem_cao_nhat"] is None, -(h["diem_cao_nhat"] or 0)))


if __name__ == "__main__":
    with TestClient(app) as c:
        assert c.post("/doi/9/bai-nop", json={"tieu_de": "x"}).status_code == 404
        c.post("/doi/1/bai-nop", json={"tieu_de": "v1", "diem": 7.5}); c.post("/doi/1/bai-nop", json={"tieu_de": "v2", "diem": 8.0})
        c.post("/doi/2/bai-nop", json={"tieu_de": "v1", "diem": 9.0}); c.post("/doi/3/bai-nop", json={"tieu_de": "nháp"})
        assert len(c.get("/doi/1/bai-nop").json()) == 2
        assert [h["doi"] for h in c.get("/bang-xep-hang").json()] == ["Hổ", "Rồng", "Phượng"]
    print("OK")
