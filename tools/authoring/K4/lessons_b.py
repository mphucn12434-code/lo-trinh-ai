from common import lesson, ex, fr
from lessons_a import fa, FA

LESSONS = [
lesson("K4", 6, "Kiểm tra dữ liệu với Annotated: Query và Path", 3.5,
    "Thêm ràng buộc độ dài, biểu thức chính quy, giới hạn số và siêu dữ liệu cho tham số truy vấn và đường dẫn bằng Annotated, Query và Path.",
    ["Annotated gắn ràng buộc vào kiểu mà không đổi mặc định",
     "Query: min_length, max_length, pattern, alias, description",
     "Path: ge, gt, le, lt cho số",
     "Tham số dạng list nhận nhiều giá trị cùng tên",
     "Ràng buộc hiện trên /docs và sinh lỗi 422 có loc rõ"],
    fa("query-params-str-validations", "Query Parameters and String Validations",
       "Từ Additional validation đến Query parameter list / multiple values with defaults, rồi Alias parameters. Mục Custom Validation đọc lướt. Sau đó đọc trang Path Parameters and Numeric Validations (link ở phần đọc mở rộng).",
       "Trang ghi cách viết Annotated được khuyên dùng và được hỗ trợ từ FastAPI 0.95.0; cách cũ đặt Query làm giá trị mặc định chỉ cần nhận ra khi đọc mã người khác."),
    [fr("FastAPI Tutorial: Path Parameters and Numeric Validations", FA + "path-params-numeric-validations/",
        "Mục Better with Annotated và ba mục Number validations",
        "Nửa sau của bài: ràng buộc số cho tham số đường dẫn.")],
    [("FastAPI Tutorial: Query Parameters and String Validations", FA + "query-params-str-validations/", "Làm lại ví dụ q với min_length và pattern, xem lỗi 422 trả về khi vi phạm")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho khai báo q: Annotated[str | None, Query(min_length=3, max_length=20, pattern=\"^[a-z0-9-]+$\")] = None và ma: Annotated[int, Path(ge=1, le=9999)]. Với mỗi request, nói kết quả là 200 hay 422 và vì sao: (a) /muc/0?q=abc; (b) /muc/15; (c) /muc/15?q=AB; (d) /muc/15?q=giai-tich-1; (e) /muc/15?q=giải-tích.",
       "Xét từng ràng buộc theo thứ tự: tham số có bắt buộc không, độ dài, mẫu. Mẫu chỉ cho chữ thường không dấu, số và gạch nối.",
       "(a) 422 vì ma = 0 vi phạm ge=1. (b) 200, q là None vì tuỳ chọn. (c) 422: AB ngắn hơn 3 và có chữ hoa, hai lỗi cùng lúc. (d) 200. (e) 422 vì chữ có dấu không khớp mẫu.",
       "Đúng 5 kết luận (5 điểm). Nêu đúng ràng buộc bị vi phạm ở mỗi ca 422 (5 điểm)."),
    ex("van_dung", "code",
       "Viết endpoint GET /doi/{ma}/thanh-vien với ma: int trong đoạn 1 đến 999 (Path), tham số truy vấn tuỳ chọn ten có độ dài 2 đến 30 và chỉ gồm chữ cái, dấu cách và dấu tiếng Việt (dùng pattern với \\p nếu re hỗ trợ, nếu không thì kiểm bằng hàm riêng), và tham số vai_tro là list chuỗi (có thể truyền nhiều lần). Trả về dict echo lại ba giá trị đã chuẩn hoá. Kiểm: ma = 0 gây 422; vai_tro truyền hai lần thành list hai phần tử; ten dài 1 ký tự gây 422.",
       "Pattern của Pydantic dùng bộ máy regex của Rust, không hỗ trợ \\p{L}; thay bằng kiểm tra bằng str.isalpha trong một field_validator hoặc một hàm phụ thuộc. Với list dùng Annotated[list[str], Query()] = [].",
       "Bước 1: Path(ge=1, le=999) cho ma. Bước 2: Query(min_length=2, max_length=30) cho ten; kiểm ký tự bằng hàm riêng và ném HTTPException 422 nếu có ký tự không phải chữ hoặc dấu cách. Bước 3: vai_tro là list với mặc định rỗng. Bước 4: thử các ca.",
       "Path có ràng buộc số (2 điểm). Query độ dài đúng (2 điểm). List nhận nhiều giá trị (3 điểm). Kiểm ký tự chữ tiếng Việt hoạt động (3 điểm).",
       r'''from typing import Annotated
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
'''),
    ex("mo_rong", "code",
       "Viết endpoint GET /bao-cao nhận tham số truy vấn tu_ngay và den_ngay kiểu date (bắt buộc), alias trên URL là from và to, kèm description hiện trên /docs. Trả 422 với thông điệp riêng nếu den_ngay trước tu_ngay, và trả về số ngày trong khoảng (tính cả hai đầu). Kiểm: khoảng 01/03 đến 03/03/2027 cho 3 ngày; ngược thứ tự trả 422; thiếu to trả 422; kiểm /openapi.json có tên tham số from và to.",
       "Alias đặt trong Query(alias=\"from\") vì from là từ khoá Python. Kiểu date của datetime được FastAPI đọc từ chuỗi ISO yyyy-mm-dd.",
       "Bước 1: hai tham số Annotated[date, Query(alias=..., description=...)] không có mặc định. Bước 2: so sánh hai ngày, ném HTTPException 422 nếu ngược. Bước 3: số ngày = (den - tu).days + 1. Bước 4: thử bốn ca; đọc openapi.json, lấy danh sách name của parameters.",
       "Alias đúng cho hai tham số (3 điểm). Kiểu date và tính số ngày đúng (3 điểm). Lỗi ngược thứ tự có thông điệp riêng (2 điểm). Kiểm openapi có from và to (2 điểm).",
       r'''from datetime import date
from typing import Annotated
from fastapi import FastAPI, HTTPException, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/bao-cao")
def bao_cao(tu_ngay: Annotated[date, Query(alias="from", description="Ngày đầu, dạng yyyy-mm-dd")],
            den_ngay: Annotated[date, Query(alias="to", description="Ngày cuối, tính cả ngày này")]):
    if den_ngay < tu_ngay:
        raise HTTPException(status_code=422, detail="to phải không trước from")
    return {"tu": tu_ngay.isoformat(), "den": den_ngay.isoformat(), "so_ngay": (den_ngay - tu_ngay).days + 1}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/bao-cao", params={"from": "2027-03-01", "to": "2027-03-03"}).json()["so_ngay"] == 3
    r = c.get("/bao-cao", params={"from": "2027-03-05", "to": "2027-03-03"})
    assert r.status_code == 422 and "không trước" in r.text
    assert c.get("/bao-cao", params={"from": "2027-03-01"}).status_code == 422
    assert c.get("/bao-cao", params={"from": "01/03/2027", "to": "2027-03-03"}).status_code == 422
    ps = c.get("/openapi.json").json()["paths"]["/bao-cao"]["get"]["parameters"]
    assert sorted(p["name"] for p in ps) == ["from", "to"] and all(p["required"] for p in ps)
    print("OK")
'''),
    ],
    ["Annotated thay đổi gì so với đặt Query làm giá trị mặc định?",
     "Làm sao để một tham số truy vấn nhận nhiều giá trị?",
     "Vì sao cần alias cho tham số tên from?"]),

lesson("K4", 7, "Body: nhiều tham số, Field và mô hình lồng nhau", 3.5,
    "Nhận nhiều mô hình trong một body, thêm ràng buộc cho từng trường bằng Field, và khai báo mô hình lồng nhau với list và set.",
    ["Nhiều tham số mô hình: body có khoá theo tên tham số",
     "Body() cho giá trị đơn và embed=True cho mô hình duy nhất",
     "Field ràng buộc và mô tả từng trường trong mô hình",
     "list[Model] và set[str] làm trường của mô hình",
     "Mô hình lồng nhiều tầng vẫn được kiểm từng tầng"],
    fa("body-multiple-params", "Body - Multiple Parameters",
       "Toàn bộ trang Body - Multiple Parameters, rồi hai trang Body - Fields và Body - Nested Models (link ở phần đọc mở rộng)."),
    [fr("FastAPI Tutorial: Body - Fields", FA + "body-fields/", "Toàn bộ trang, 3 mục chính",
        "Field là cách đặt ràng buộc bên trong mô hình, tương ứng với Query và Path ở bài trước."),
     fr("FastAPI Tutorial: Body - Nested Models", FA + "body-nested-models/", "Từ List fields đến Attributes with lists of submodels; mục Bodies of arbitrary dicts đọc lướt",
        "Mô hình lồng nhau là dạng dữ liệu thật của một bài nộp hackathon: đội có nhiều thành viên, mỗi thành viên có nhiều kỹ năng.")],
    [("FastAPI Tutorial: Body - Multiple Parameters", FA + "body-multiple-params/", "Làm lại ví dụ item và user cùng body, xem JSON mẫu trên /docs"),
     ("FastAPI Tutorial: Body - Nested Models", FA + "body-nested-models/", "Làm lại ví dụ Image lồng trong Item")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Hàm xử lý khai báo (doi: DoiTao, mentor: NguoiTao, uu_tien: Annotated[int, Body()]). (a) Viết JSON body mà client phải gửi. (b) Nếu hàm chỉ còn (doi: DoiTao) thì body đổi thế nào, và làm sao để giữ nguyên dạng có khoá doi? (c) Vì sao uu_tien không được đọc từ query string dù là số nguyên?",
       "Khi có từ hai tham số body, FastAPI dùng tên tham số làm khoá. Body() ép một giá trị đơn vào body. embed=True giữ khoá cho mô hình duy nhất.",
       "(a) {\"doi\": {...các trường của DoiTao}, \"mentor\": {...}, \"uu_tien\": 2}. (b) Body chỉ còn các trường của DoiTao ở tầng ngoài cùng; muốn giữ khoá doi thì khai báo doi: Annotated[DoiTao, Body(embed=True)]. (c) Vì đã bọc bằng Body(), FastAPI đọc nó trong JSON thay vì mặc định coi số nguyên đơn là tham số truy vấn.",
       "JSON đúng cấu trúc ba khoá (4 điểm). Giải thích embed (3 điểm). Giải thích Body() cho giá trị đơn (3 điểm)."),
    ex("van_dung", "code",
       "Viết API nộp bài hackathon: POST /nop nhận body gồm doi (mô hình Doi: ten có 2 đến 40 ký tự; thanh_vien là list từ 2 đến 5 mô hình ThanhVien gồm ten và ky_nang là set[str]) và san_pham (mô hình SanPham: ten; link_demo kiểu HttpUrl của Pydantic; mo_ta tối đa 300 ký tự). Dùng Field cho mọi ràng buộc. Trả về tổng số kỹ năng khác nhau của cả đội và số thành viên. Kiểm: body hợp lệ; đội 1 người gây 422; link_demo không phải URL gây 422; kỹ năng trùng giữa thành viên chỉ đếm một lần.",
       "Field(min_length=2, max_length=5) áp dụng được cho list. HttpUrl import từ pydantic. Hợp các set bằng set().union(*...).",
       "Bước 1: ba mô hình với Field. Bước 2: endpoint nhận hai tham số mô hình nên body có khoá doi và san_pham. Bước 3: tính tập hợp kỹ năng bằng union. Bước 4: thử bốn ca.",
       "Ba mô hình với Field đúng ràng buộc (4 điểm). Body hai khoá (2 điểm). Đếm kỹ năng bằng set (2 điểm). Các ca 422 đúng (2 điểm).",
       r'''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI()


class ThanhVien(BaseModel):
    ten: str = Field(min_length=2, max_length=40)
    ky_nang: set[str] = Field(default_factory=set)


class Doi(BaseModel):
    ten: str = Field(min_length=2, max_length=40, description="Tên đội")
    thanh_vien: list[ThanhVien] = Field(min_length=2, max_length=5)


class SanPham(BaseModel):
    ten: str = Field(min_length=1)
    link_demo: HttpUrl
    mo_ta: str = Field(default="", max_length=300)


@app.post("/nop")
def nop(doi: Doi, san_pham: SanPham):
    ky_nang = set().union(*(tv.ky_nang for tv in doi.thanh_vien))
    return {"doi": doi.ten, "so_thanh_vien": len(doi.thanh_vien), "so_ky_nang": len(ky_nang), "demo": str(san_pham.link_demo)}


if __name__ == "__main__":
    c = TestClient(app)
    doi = {"ten": "Rồng", "thanh_vien": [{"ten": "An", "ky_nang": ["python", "sql"]}, {"ten": "Bình", "ky_nang": ["python", "ui"]}]}
    sp = {"ten": "Bảng điểm", "link_demo": "https://example.org/demo"}
    r = c.post("/nop", json={"doi": doi, "san_pham": sp})
    assert r.status_code == 200 and r.json()["so_ky_nang"] == 3 and r.json()["so_thanh_vien"] == 2, r.text
    assert c.post("/nop", json={"doi": {"ten": "Rồng", "thanh_vien": doi["thanh_vien"][:1]}, "san_pham": sp}).status_code == 422
    assert c.post("/nop", json={"doi": doi, "san_pham": {"ten": "x", "link_demo": "khong-phai-url"}}).status_code == 422
    assert c.post("/nop", json={"doi": doi, "san_pham": {**sp, "mo_ta": "a" * 301}}).status_code == 422
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết endpoint PATCH /doi/{ma}/uu-tien nhận một giá trị đơn uu_tien (int từ 1 đến 5) trong body dạng {\"uu_tien\": 3} (một giá trị đơn duy nhất cũng cần embed=True để có khoá bao ngoài), và endpoint POST /doi/{ma}/ghi-chu nhận mô hình GhiChu duy nhất nhưng body phải có khoá ghi_chu bao ngoài. Kiểm cả hai dạng body, và kiểm rằng gửi mô hình GhiChu không bao khoá thì bị 422.",
       "Giá trị đơn có khoá: Annotated[int, Body(ge=1, le=5, embed=True)]; không có embed thì body chỉ là số 3 trần. Mô hình duy nhất có khoá: Annotated[GhiChu, Body(embed=True)].",
       "Bước 1: endpoint PATCH với Body(ge, le, embed=True). Bước 2: mô hình GhiChu(noi_dung: str, cong_khai: bool = False) với embed=True. Bước 3: thử: uu_tien = 3 được; uu_tien = 9 bị 422; body {\"ghi_chu\": {...}} được; body {...} trần bị 422.",
       "Body() cho giá trị đơn kèm ràng buộc (4 điểm). embed=True (3 điểm). Bốn ca thử (3 điểm).",
       r'''from typing import Annotated
from fastapi import Body, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class GhiChu(BaseModel):
    noi_dung: str
    cong_khai: bool = False


@app.patch("/doi/{ma}/uu-tien")
def dat_uu_tien(ma: int, uu_tien: Annotated[int, Body(ge=1, le=5, embed=True)]):
    return {"ma": ma, "uu_tien": uu_tien}


@app.post("/doi/{ma}/ghi-chu")
def them_ghi_chu(ma: int, ghi_chu: Annotated[GhiChu, Body(embed=True)]):
    return {"ma": ma, "ghi_chu": ghi_chu.model_dump()}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.patch("/doi/3/uu-tien", json={"uu_tien": 3}).json() == {"ma": 3, "uu_tien": 3}
    assert c.patch("/doi/3/uu-tien", json={"uu_tien": 9}).status_code == 422
    r = c.post("/doi/3/ghi-chu", json={"ghi_chu": {"noi_dung": "nộp sớm"}})
    assert r.json() == {"ma": 3, "ghi_chu": {"noi_dung": "nộp sớm", "cong_khai": False}}
    assert c.post("/doi/3/ghi-chu", json={"noi_dung": "nộp sớm"}).status_code == 422
    print("OK")
'''),
    ],
    ["Khi hàm có hai tham số mô hình, body JSON có dạng gì?",
     "Field khác Query ở chỗ nào?",
     "Vì sao dùng set[str] cho danh sách kỹ năng?"]),

lesson("K4", 8, "Dữ liệu ví dụ, kiểu dữ liệu thêm, Cookie và Header", 3,
    "Khai báo ví dụ cho mô hình để hiện trên /docs, dùng các kiểu UUID, datetime, Decimal, và đọc cookie, header từ request.",
    ["json_schema_extra hoặc Field(examples=...) đưa ví dụ vào tài liệu",
     "UUID, datetime, date, timedelta, Decimal được kiểm và chuyển tự động",
     "Cookie() và Header() đọc giá trị theo tên tham số",
     "Header đổi gạch dưới thành gạch nối",
     "Header trùng tên đọc thành list"],
    fa("schema-extra-example", "Declare Request Example Data",
       "Toàn bộ trang Declare Request Example Data; rồi ba trang Extra Data Types, Cookie Parameters, Header Parameters (link ở phần đọc mở rộng).",
       "Trang ví dụ còn mục Technical Details về OpenAPI 3.1, chỉ cần đọc lướt."),
    [fr("FastAPI Tutorial: Extra Data Types", FA + "extra-data-types/", "Danh sách kiểu ở mục Other data types và ví dụ",
        "Dùng datetime và UUID đúng kiểu thay vì chuỗi tự phân tích."),
     fr("FastAPI Tutorial: Header Parameters", FA + "header-params/", "Mục Automatic conversion và Duplicate headers; đọc thêm trang Cookie Parameters cùng mục",
        "Header là nơi đặt token ở bài 13 và cookie là nơi đặt phiên đăng nhập.")],
    [("FastAPI Tutorial: Declare Request Example Data", FA + "schema-extra-example/", "Làm lại ví dụ và nhìn mục Example Value trên /docs"),
     ("FastAPI Tutorial: Header Parameters", FA + "header-params/", "Làm lại ví dụ user_agent và thử gửi header X-Token hai lần")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Hàm khai báo (user_agent: Annotated[str | None, Header()] = None, x_token: Annotated[list[str] | None, Header()] = None, phien: Annotated[str | None, Cookie()] = None). (a) Client phải đặt tên header gì để x_token nhận giá trị? (b) Gửi X-Token hai lần thì x_token là gì? (c) phien đọc từ đâu, nếu client không gửi thì sao? (d) Muốn header giữ gạch dưới nguyên dạng thì làm gì và vì sao trang nguồn không khuyên?",
       "Mặc định Header đổi gạch dưới thành gạch nối khi tìm header. Tham số có mặc định None là tuỳ chọn.",
       "(a) X-Token (không phân biệt hoa thường). (b) List hai chuỗi theo thứ tự gửi. (c) Từ header Cookie với tên phien; không gửi thì bằng None. (d) Đặt convert_underscores=False; trang nguồn nói một số proxy và máy chủ không chấp nhận header có gạch dưới.",
       "Đúng 4 câu (8 điểm). Nêu lý do về proxy (2 điểm)."),
    ex("van_dung", "code",
       "Viết API đặt lịch mentor: POST /lich nhận mô hình Lich gồm ma: UUID, bat_dau: datetime, keo_dai: timedelta, chi_phi: Decimal (hai chữ số thập phân). Khai báo một ví dụ hiện trên /docs bằng model_config json_schema_extra. Trả về thời điểm kết thúc và chi phí dạng chuỗi. Kiểm: body hợp lệ; ma không phải UUID gây 422; kiểm /openapi.json có mục examples hoặc example cho mô hình Lich.",
       "timedelta nhận số giây hoặc chuỗi ISO 8601 như PT1H30M. Decimal trả về JSON dạng chuỗi hoặc số tuỳ cấu hình; so sánh bằng str().",
       "Bước 1: mô hình với 4 kiểu và model_config = {\"json_schema_extra\": {\"examples\": [{...}]}}. Bước 2: endpoint tính ket_thuc = bat_dau + keo_dai. Bước 3: thử ba ca; đọc components.schemas.Lich trong openapi.json.",
       "Bốn kiểu dữ liệu đúng (4 điểm). Ví dụ xuất hiện trong schema (3 điểm). Tính kết thúc đúng và 422 cho UUID sai (3 điểm).",
       r'''from datetime import datetime, timedelta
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
'''),
    ex("mo_rong", "code",
       "Viết endpoint GET /toi đọc header X-Api-Key (bắt buộc; thiếu thì 422) và cookie ngon_ngu (mặc định \"vi\"); trả về 401 nếu khoá không nằm trong tập hợp lệ, còn hợp lệ thì trả về lời chào theo ngôn ngữ vi hoặc en và user agent đã gửi. Kiểm: thiếu header 422; sai khoá 401; đúng khoá và cookie en trả lời chào tiếng Anh.",
       "TestClient nhận headers=... và cookies=... trong lời gọi get. Header bắt buộc là tham số Header() không có mặc định.",
       "Bước 1: x_api_key: Annotated[str, Header()]; ngon_ngu: Annotated[str, Cookie()] = \"vi\"; user_agent tuỳ chọn. Bước 2: so với tập KHOA; sai thì HTTPException 401. Bước 3: trả lời chào theo ngôn ngữ. Bước 4: ba ca thử.",
       "Header bắt buộc gây 422 khi thiếu (3 điểm). 401 cho khoá sai (2 điểm). Cookie với mặc định (3 điểm). Lời chào đúng ngôn ngữ (2 điểm).",
       r'''from typing import Annotated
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
'''),
    ],
    ["Ví dụ khai báo trong mô hình hiện ở đâu trên /docs?",
     "Vì sao tham số user_agent đọc được header User-Agent?",
     "Khác nhau giữa header thiếu và header sai giá trị về mã trạng thái?"]),

lesson("K4", 9, "Response Model, nhiều mô hình và mã trạng thái trả về", 4,
    "Khai báo kiểu trả về để FastAPI lọc, kiểm và ghi tài liệu cho response; tách mô hình vào, ra và lưu trữ; đặt mã trạng thái cho từng path operation.",
    ["Kiểu trả về của hàm hoặc response_model quyết định dữ liệu gửi đi",
     "Dữ liệu ngoài mô hình trả về bị lọc bỏ, ví dụ mật khẩu",
     "Tách mô hình In, Out, InDB và kế thừa từ mô hình gốc",
     "response_model_exclude_unset bỏ trường không được đặt",
     "status_code trên decorator và module status của FastAPI"],
    fa("response-model", "Response Model - Return Type",
       "Toàn bộ trang Response Model, rồi hai trang Extra Models và Response Status Code (link ở phần đọc mở rộng)."),
    [fr("FastAPI Tutorial: Extra Models", FA + "extra-models/", "Mục Multiple models và Reduce duplication",
        "Cách tránh lặp trường giữa mô hình nhập, xuất và lưu."),
     fr("FastAPI Tutorial: Response Status Code", FA + "response-status-code/", "Toàn bộ trang, ngắn",
        "Đặt đúng 201 cho tạo mới, 204 cho xoá không nội dung.")],
    [("FastAPI Tutorial: Response Model - Return Type", FA + "response-model/", "Làm lại ví dụ UserIn và UserOut, xác nhận mật khẩu không xuất hiện trong response")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Endpoint POST /nguoi-dung khai báo kiểu trả về là NguoiDungOut (không có trường mat_khau) nhưng trong thân hàm return một đối tượng NguoiDungIn có mat_khau. (a) Client có nhận được mat_khau không, vì sao? (b) Nếu bỏ khai báo kiểu trả về thì sao? (c) Khi nào cần dùng response_model thay vì chú thích kiểu trả về? (d) Mã trạng thái phù hợp cho endpoint này và cách đặt.",
       "FastAPI dùng mô hình trả về để lọc dữ liệu trước khi gửi. Chú thích kiểu trả về còn được trình soạn thảo kiểm; response_model dùng khi hai thứ đó phải khác nhau.",
       "(a) Không, FastAPI lọc theo NguoiDungOut nên mat_khau bị bỏ. (b) Toàn bộ đối tượng được chuyển thành JSON, kể cả mat_khau, nên lộ mật khẩu. (c) Khi hàm trả về kiểu khác với kiểu muốn ghi tài liệu, ví dụ trả về dict hoặc đối tượng ORM nhưng muốn lọc theo mô hình, hoặc khi muốn tắt kiểm bằng response_model=None. (d) 201, đặt bằng status_code=status.HTTP_201_CREATED trên decorator.",
       "Đúng (a) và (b) với lý do lọc (4 điểm). (c) hợp lý (3 điểm). (d) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Thiết kế ba mô hình cho tài khoản thành viên: TaiKhoanGoc (email: EmailStr nếu có email-validator, nếu không thì str; ho_ten: str), TaiKhoanTao kế thừa thêm mat_khau, TaiKhoanLuu kế thừa thêm mat_khau_bam, TaiKhoanXem kế thừa gốc thêm id. POST /tai-khoan nhận TaiKhoanTao, băm mật khẩu bằng hashlib.sha256 (chỉ để minh hoạ, bài 13 dùng thư viện đúng), lưu TaiKhoanLuu, trả về TaiKhoanXem với 201. GET /tai-khoan/{id} trả về TaiKhoanXem, 404 nếu không có. Kiểm: response không chứa mat_khau hay mat_khau_bam; mã 201; 404.",
       "Mỗi mô hình kế thừa TaiKhoanGoc. Tạo TaiKhoanLuu bằng TaiKhoanLuu(**tao.model_dump(exclude={\"mat_khau\"}), mat_khau_bam=..., id=...).",
       "Bước 1: bốn mô hình kế thừa. Bước 2: POST với status_code=201 và kiểu trả về TaiKhoanXem; băm rồi lưu. Bước 3: GET tìm theo id. Bước 4: kiểm tập khoá của response đúng bằng {id, email, ho_ten}.",
       "Kế thừa đúng, không lặp trường (3 điểm). Lọc response, không lộ mật khẩu (4 điểm). 201 và 404 đúng (3 điểm).",
       r'''import hashlib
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
'''),
    ex("mo_rong", "code",
       "Viết GET /cau-hinh/{ten} trả về mô hình CauHinh có nhiều trường mặc định (mau: str = \"xanh\", kich_thuoc: int = 10, ghi_chu: str | None = None). Dữ liệu lưu là dict chỉ chứa các trường người dùng đã đặt. Dùng response_model_exclude_unset để response chỉ chứa trường đã đặt, và một endpoint thứ hai /cau-hinh-day-du/{ten} trả về đầy đủ. Thêm DELETE /cau-hinh/{ten} trả 204 không body. Kiểm cả ba.",
       "Tạo mô hình từ dict bằng CauHinh(**du_lieu); exclude_unset dựa vào trường nào đã được truyền khi tạo. 204 thì return None và TestClient thấy content rỗng.",
       "Bước 1: mô hình và dict dữ liệu hai mục, một mục chỉ có mau, một mục có cả ba. Bước 2: endpoint với response_model=CauHinh, response_model_exclude_unset=True. Bước 3: endpoint đầy đủ không có tuỳ chọn đó. Bước 4: DELETE với status_code=204. Bước 5: kiểm tập khoá và body rỗng.",
       "exclude_unset đúng (4 điểm). Endpoint đầy đủ trả đủ trường mặc định (2 điểm). 204 không body (2 điểm). 404 cho tên không có (2 điểm).",
       r'''from fastapi import FastAPI, HTTPException, Response, status
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
DU_LIEU = {"nen": {"mau": "trắng"}, "nut": {"mau": "đỏ", "kich_thuoc": 14, "ghi_chu": "nút chính"}}


class CauHinh(BaseModel):
    mau: str = "xanh"
    kich_thuoc: int = 10
    ghi_chu: str | None = None


def lay(ten):
    if ten not in DU_LIEU:
        raise HTTPException(status_code=404, detail="không có cấu hình")
    return CauHinh(**DU_LIEU[ten])


@app.get("/cau-hinh/{ten}", response_model=CauHinh, response_model_exclude_unset=True)
def cau_hinh(ten: str):
    return lay(ten)


@app.get("/cau-hinh-day-du/{ten}", response_model=CauHinh)
def cau_hinh_day_du(ten: str):
    return lay(ten)


@app.delete("/cau-hinh/{ten}", status_code=status.HTTP_204_NO_CONTENT)
def xoa(ten: str):
    if ten not in DU_LIEU:
        raise HTTPException(status_code=404, detail="không có cấu hình")
    del DU_LIEU[ten]
    return Response(status_code=204)


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/cau-hinh/nen").json() == {"mau": "trắng"}
    assert c.get("/cau-hinh-day-du/nen").json() == {"mau": "trắng", "kich_thuoc": 10, "ghi_chu": None}
    assert set(c.get("/cau-hinh/nut").json()) == {"mau", "kich_thuoc", "ghi_chu"}
    r = c.delete("/cau-hinh/nen"); assert r.status_code == 204 and r.content == b""
    assert c.get("/cau-hinh/nen").status_code == 404
    print("OK")
'''),
    ],
    ["Vì sao khai báo kiểu trả về giúp tránh lộ dữ liệu?",
     "Khi nào tách mô hình In, Out và lưu trữ?",
     "Mã nào dùng cho tạo mới và cho xoá không trả nội dung?"]),

lesson("K4", 10, "Form Data và Request Files", 3,
    "Nhận dữ liệu từ biểu mẫu HTML và tệp tải lên, phân biệt bytes với UploadFile, xử lý nhiều tệp.",
    ["Form() đọc trường từ body dạng form thay vì JSON",
     "Cần cài python-multipart cho Form và File",
     "UploadFile đọc dần, không giữ toàn bộ tệp trong bộ nhớ",
     "UploadFile có filename, content_type và phương thức read",
     "Không trộn Form và body JSON trong cùng một request"],
    fa("request-forms", "Form Data", "Toàn bộ trang Form Data rồi trang Request Files (link ở phần đọc mở rộng), đến mục Multiple File Uploads.",
       "Trang ghi phải cài python-multipart; với fastapi[standard] gói này đã có sẵn."),
    [fr("FastAPI Tutorial: Request Files", FA + "request-files/", "Mục File Parameters with UploadFile, Optional File Upload và Multiple File Uploads",
        "Trang nói UploadFile dùng tệp tạm trong bộ nhớ tới một ngưỡng rồi chuyển ra đĩa, nên hợp với tệp lớn.")],
    [("FastAPI Tutorial: Request Files", FA + "request-files/", "Làm lại ví dụ hai endpoint bytes và UploadFile, so sánh kích thước nhận được")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Một endpoint khai báo cả tham số Form và một tham số mô hình Pydantic đọc từ JSON; điều gì xảy ra và vì sao? (b) Tệp 2 GB nên nhận bằng bytes hay UploadFile? (c) Trình duyệt gửi form có tệp với Content-Type gì, và khác gì form không có tệp? (d) Nếu quên cài python-multipart thì FastAPI báo khi nào?",
       "Một request chỉ có một body với một kiểu mã hoá. Hai kiểu form: application/x-www-form-urlencoded và multipart/form-data.",
       "(a) Không được: body chỉ có một kiểu mã hoá, hoặc là form hoặc là JSON; FastAPI báo lỗi khi khởi tạo hoặc dữ liệu không đọc được. (b) UploadFile, vì bytes đọc hết vào bộ nhớ. (c) multipart/form-data; form không tệp dùng application/x-www-form-urlencoded. (d) Khi khởi động ứng dụng có khai báo Form hoặc File, FastAPI báo thiếu gói và chỉ cách cài.",
       "Đúng (a) với lý do một body (3 điểm). (b) và (c) đúng (4 điểm). (d) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Viết POST /nop-bao-cao nhận Form: ma_doi (str) và tieu_de (str, 5 đến 80 ký tự), cùng một tệp bao_cao (UploadFile) chỉ chấp nhận content_type text/markdown hoặc text/plain, kích thước tối đa 50 KB. Trả về tên tệp, số dòng và số từ. Kiểm bằng TestClient: tệp hợp lệ; tệp PDF giả bị 415; tiêu đề quá ngắn bị 422; tệp lớn hơn 50 KB bị 413.",
       "TestClient gửi form bằng data={...} và tệp bằng files={\"bao_cao\": (tên, nội dung bytes, content_type)}. Đọc nội dung bằng await bao_cao.read() trong hàm async.",
       "Bước 1: khai báo Form và UploadFile. Bước 2: kiểm content_type, ném 415 Unsupported Media Type. Bước 3: đọc bytes, kiểm độ dài, ném 413. Bước 4: giải mã utf-8, đếm dòng và từ. Bước 5: bốn ca thử.",
       "Form và File cùng endpoint (3 điểm). Kiểm loại tệp 415 và kích thước 413 (4 điểm). Đếm đúng (1 điểm). Ràng buộc tiêu đề 422 (2 điểm).",
       r'''from typing import Annotated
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
'''),
    ex("mo_rong", "code",
       "Viết POST /anh-demo nhận nhiều tệp (list[UploadFile]) với tên trường anh, tối đa 3 tệp, mỗi tệp phải là PNG hoặc JPEG kiểm bằng chữ ký byte đầu tệp (PNG bắt đầu bằng 89 50 4E 47, JPEG bằng FF D8 FF) chứ không tin content_type. Trả về list gồm tên và định dạng nhận ra. Kiểm: hai tệp hợp lệ; tệp khai PNG nhưng nội dung là văn bản bị 415; bốn tệp bị 422.",
       "Đọc 8 byte đầu bằng await f.read(8). Số lượng kiểm bằng len(anh) rồi ném HTTPException 422.",
       "Bước 1: tham số anh: list[UploadFile]. Bước 2: kiểm số lượng. Bước 3: đọc đầu tệp, so khớp chữ ký, sai thì 415. Bước 4: ba ca thử với files là list các tuple cùng tên trường.",
       "Nhận list tệp (3 điểm). Kiểm chữ ký byte, không tin content_type (4 điểm). Giới hạn số lượng (3 điểm).",
       r'''from fastapi import FastAPI, HTTPException, UploadFile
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
'''),
    ],
    ["Vì sao không khai báo Form và body JSON trong cùng một hàm?",
     "UploadFile khác bytes ở điểm nào khi tệp lớn?",
     "Vì sao không nên tin content_type do client gửi?"]),
]
