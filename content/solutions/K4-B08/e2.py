from datetime import datetime, timedelta
from decimal import Decimal
from uuid import UUID
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Lich(BaseModel):
    ma: UUID
    bat_dau: datetime
    keo_dai: timedelta
    chi_phi: Decimal
    model_config = {"json_schema_extra": {"examples": [{
        "ma": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "bat_dau": "2027-07-10T14:00:00",
        "keo_dai": "PT1H30M", "chi_phi": "150000.00"}]}}


@app.post("/lich")
def dat_lich(lich: Lich):
    return {"ma": str(lich.ma), "ket_thuc": (lich.bat_dau + lich.keo_dai).isoformat(), "chi_phi": str(lich.chi_phi)}


if __name__ == "__main__":
    c = TestClient(app)
    body = {"ma": "3fa85f64-5717-4562-b3fc-2c963f66afa6", "bat_dau": "2027-07-10T14:00:00", "keo_dai": 5400, "chi_phi": "150000.00"}
    r = c.post("/lich", json=body)
    assert r.status_code == 200 and r.json()["ket_thuc"] == "2027-07-10T15:30:00" and r.json()["chi_phi"] == "150000.00", r.text
    assert c.post("/lich", json={**body, "ma": "khong-phai-uuid"}).status_code == 422
    schema = c.get("/openapi.json").json()["components"]["schemas"]["Lich"]
    assert "examples" in schema or "example" in schema, schema.keys()
    print("OK")
