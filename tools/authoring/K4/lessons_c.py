from common import lesson, ex, fr
from lessons_a import fa, FA

LESSONS = [
lesson("K4", 11, "Xử lý lỗi, cấu hình path operation, jsonable_encoder và cập nhật từng phần", 3.5,
    "Trả lỗi có cấu trúc bằng HTTPException và handler tuỳ chỉnh, gắn tags, summary, deprecated cho endpoint, và cập nhật một phần bản ghi bằng PATCH.",
    ["HTTPException trả mã và detail, có thể kèm header",
     "exception_handler bắt lớp lỗi riêng và lỗi 422 mặc định",
     "tags, summary, description, deprecated hiện trên /docs",
     "jsonable_encoder chuyển datetime và mô hình về kiểu JSON",
     "PATCH: model_dump(exclude_unset=True) rồi model_copy(update=...)"],
    fa("handling-errors", "Handling Errors",
       "Toàn bộ trang Handling Errors, rồi ba trang Path Operation Configuration, JSON Compatible Encoder, Body - Updates (link ở phần đọc mở rộng)."),
    [fr("FastAPI Tutorial: Body - Updates", FA + "body-updates/", "Mục Partial updates with PATCH và hai mục con về exclude_unset và update",
        "Cách cập nhật một phần mà không ghi đè trường client không gửi."),
     fr("FastAPI Tutorial: Path Operation Configuration", FA + "path-operation-configuration/", "Toàn bộ trang; đọc kèm trang JSON Compatible Encoder cùng mục",
        "Tags và summary làm /docs dễ đọc khi app có nhiều endpoint ở bài 16.")],
    [("FastAPI Tutorial: Handling Errors", FA + "handling-errors/", "Làm lại ví dụ UnicornException và handler ghi đè RequestValidationError"),
     ("FastAPI Tutorial: Body - Updates", FA + "body-updates/", "Làm lại ví dụ PATCH và thử gửi body thiếu trường")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Một endpoint PUT /muc/{id} nhận mô hình Muc có ba trường, trong đó gia có mặc định 0. Client chỉ muốn đổi ten nên gửi {\"ten\": \"mới\"}. (a) Với PUT thay toàn bộ, gia của bản ghi sau khi cập nhật là bao nhiêu và vì sao đó là vấn đề? (b) Với PATCH dùng exclude_unset thì gia ra sao? (c) Vì sao phải dùng jsonable_encoder trước khi lưu một mô hình có datetime vào dict giả lập cơ sở dữ liệu JSON?",
       "PUT thay toàn bộ nên trường thiếu nhận giá trị mặc định của mô hình. exclude_unset chỉ giữ trường client gửi. JSON không có kiểu datetime.",
       "(a) gia về 0 vì PUT thay toàn bộ và trường thiếu lấy mặc định; dữ liệu cũ mất. (b) exclude_unset trả về dict chỉ có ten, rồi model_copy(update=...) giữ nguyên gia cũ. (c) datetime không phải kiểu JSON; jsonable_encoder đổi thành chuỗi ISO để json.dumps hoặc kho JSON chấp nhận.",
       "Đúng (a) với lý do mặc định (4 điểm). (b) đúng cơ chế (3 điểm). (c) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Viết API kho sản phẩm demo với tags và summary cho từng endpoint: GET /san-pham/{id} (404 nếu không có, kèm header X-Error: not-found), PATCH /san-pham/{id} cập nhật một phần theo mô hình SanPhamCapNhat (mọi trường tuỳ chọn) bằng exclude_unset và model_copy, và một lớp lỗi riêng HetHangError được handler riêng trả 409 với JSON {\"loi\": \"het_hang\", \"san_pham\": id}. Mô hình có trường cap_nhat_luc kiểu datetime; lưu vào dict bằng jsonable_encoder. Kiểm: PATCH chỉ đổi gia giữ nguyên ten; 404 có header; mua sản phẩm hết hàng trả 409.",
       "@app.exception_handler(HetHangError) nhận (request, exc) và trả JSONResponse. Lưu: KHO[id] = jsonable_encoder(mo_hinh) rồi khi đọc tạo lại mô hình bằng SanPham(**KHO[id]).",
       "Bước 1: mô hình SanPham đầy đủ và SanPhamCapNhat toàn trường tuỳ chọn. Bước 2: GET ném HTTPException(404, headers=...). Bước 3: PATCH: lấy bản cũ, update = body.model_dump(exclude_unset=True), model_copy, đặt cap_nhat_luc mới, lưu qua jsonable_encoder. Bước 4: POST /san-pham/{id}/mua ném HetHangError khi so_luong = 0; handler trả 409. Bước 5: kiểm ba ca và kiểm openapi có tags.",
       "Handler lỗi riêng trả 409 đúng JSON (3 điểm). PATCH giữ trường không gửi (3 điểm). 404 kèm header (2 điểm). jsonable_encoder và datetime lưu được dạng chuỗi (2 điểm).",
       r'''from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class SanPham(BaseModel):
    ten: str
    gia: int
    so_luong: int
    cap_nhat_luc: datetime


class SanPhamCapNhat(BaseModel):
    ten: str | None = None
    gia: int | None = None
    so_luong: int | None = None


class HetHangError(Exception):
    def __init__(self, ma):
        self.ma = ma


BAY_GIO = datetime(2027, 7, 1, tzinfo=timezone.utc)
KHO = {1: jsonable_encoder(SanPham(ten="Áo đội", gia=120000, so_luong=0, cap_nhat_luc=BAY_GIO))}


@app.exception_handler(HetHangError)
def het_hang(request: Request, exc: HetHangError):
    return JSONResponse(status_code=409, content={"loi": "het_hang", "san_pham": exc.ma})


def lay(ma):
    if ma not in KHO:
        raise HTTPException(status_code=404, detail="không có sản phẩm", headers={"X-Error": "not-found"})
    return SanPham(**KHO[ma])


@app.get("/san-pham/{ma}", tags=["san-pham"], summary="Xem một sản phẩm")
def xem(ma: int) -> SanPham:
    return lay(ma)


@app.patch("/san-pham/{ma}", tags=["san-pham"], summary="Cập nhật một phần")
def cap_nhat(ma: int, body: SanPhamCapNhat) -> SanPham:
    cu = lay(ma)
    moi = cu.model_copy(update={**body.model_dump(exclude_unset=True), "cap_nhat_luc": datetime(2027, 7, 2, tzinfo=timezone.utc)})
    KHO[ma] = jsonable_encoder(moi)
    return moi


@app.post("/san-pham/{ma}/mua", tags=["don-hang"], summary="Mua một đơn vị")
def mua(ma: int):
    sp = lay(ma)
    if sp.so_luong == 0:
        raise HetHangError(ma)
    KHO[ma]["so_luong"] -= 1
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.get("/san-pham/9"); assert r.status_code == 404 and r.headers["x-error"] == "not-found"
    r = c.patch("/san-pham/1", json={"gia": 99000})
    assert r.json()["ten"] == "Áo đội" and r.json()["gia"] == 99000 and r.json()["cap_nhat_luc"].startswith("2027-07-02")
    assert isinstance(KHO[1]["cap_nhat_luc"], str)
    assert c.post("/san-pham/1/mua").json() == {"loi": "het_hang", "san_pham": 1} and c.post("/san-pham/1/mua").status_code == 409
    tai_lieu = c.get("/openapi.json").json()
    assert tai_lieu["paths"]["/san-pham/{ma}"]["get"]["tags"] == ["san-pham"]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Ghi đè handler mặc định cho RequestValidationError để lỗi 422 trả về JSON gọn: {\"loi\": \"du_lieu_khong_hop_le\", \"truong\": [danh sách tên trường bị lỗi, nối từ loc bằng dấu chấm, bỏ phần body], \"so_loi\": n}. Đánh dấu một endpoint cũ là deprecated=True và kiểm trên openapi.json. Kiểm handler với body thiếu hai trường.",
       "Import RequestValidationError từ fastapi.exceptions; exc.errors() là list dict có loc. Lọc phần tử loc khác \"body\".",
       "Bước 1: mô hình hai trường bắt buộc. Bước 2: handler tạo JSONResponse 422 với cấu trúc theo đề. Bước 3: endpoint cũ với deprecated=True. Bước 4: gửi body rỗng, kiểm truong gồm hai tên và so_loi = 2; kiểm openapi có deprecated true.",
       "Handler ghi đè đúng cấu trúc (5 điểm). Lọc loc đúng (2 điểm). deprecated hiện trên openapi (3 điểm).",
       r'''from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class DangKy(BaseModel):
    ten: str
    email: str


@app.exception_handler(RequestValidationError)
def loi_gon(request: Request, exc: RequestValidationError):
    truong = [".".join(str(p) for p in e["loc"] if p != "body") for e in exc.errors()]
    return JSONResponse(status_code=422, content={"loi": "du_lieu_khong_hop_le", "truong": truong, "so_loi": len(truong)})


@app.post("/dang-ky")
def dang_ky(dk: DangKy):
    return {"ok": True}


@app.get("/dang-ky-cu", deprecated=True)
def dang_ky_cu():
    return {"thong_bao": "dùng POST /dang-ky"}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.post("/dang-ky", json={})
    assert r.status_code == 422 and r.json() == {"loi": "du_lieu_khong_hop_le", "truong": ["ten", "email"], "so_loi": 2}, r.text
    assert c.post("/dang-ky", json={"ten": "An", "email": "a@b.c"}).json() == {"ok": True}
    assert c.get("/openapi.json").json()["paths"]["/dang-ky-cu"]["get"]["deprecated"] is True
    print("OK")
'''),
    ],
    ["Khi nào viết exception_handler thay vì ném HTTPException?",
     "exclude_unset khác gì exclude_none?",
     "jsonable_encoder giải quyết việc gì?"]),

lesson("K4", 12, "Dependencies: tiêm phụ thuộc", 4,
    "Tách logic dùng chung (phân trang, xác thực, kết nối dữ liệu) thành dependency, dùng lớp làm dependency, dependency lồng nhau và dependency có yield để dọn dẹp.",
    ["Depends gọi hàm phụ thuộc và truyền kết quả vào tham số",
     "Dependency có tham số riêng được đọc như của path operation",
     "Lớp làm dependency gom nhiều tham số",
     "Dependency trong decorator chạy mà không trả giá trị",
     "yield cho phép chạy mã sau khi response gửi xong"],
    fa("dependencies", "Dependencies",
       "Trang Dependencies từ What is Dependency Injection đến Share Annotated dependencies; rồi các trang con Classes as Dependencies, Sub-dependencies, Dependencies in path operation decorators, Dependencies with yield (link ở phần đọc mở rộng và trên menu trái của trang)."),
    [fr("FastAPI Tutorial: Dependencies with yield", FA + "dependencies/dependencies-with-yield/",
        "Mục A database dependency with yield, A dependency with yield and try, và Execution of dependencies with yield",
        "Mẫu mở và đóng session cơ sở dữ liệu dùng ở bài 15."),
     fr("FastAPI Tutorial: Classes as Dependencies", FA + "dependencies/classes-as-dependencies/",
        "Toàn bộ trang; đọc thêm Sub-dependencies và Dependencies in path operation decorators cùng mục Dependencies",
        "Gom tham số phân trang thành một lớp dùng lại ở nhiều endpoint.")],
    [("FastAPI Tutorial: Dependencies", FA + "dependencies/", "Làm lại ví dụ common_parameters và tạo kiểu CommonsDep bằng Annotated")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Dependency phan_trang(trang: int = 1, moi_trang: int = 20) được dùng ở ba endpoint qua Annotated[dict, Depends(phan_trang)]. (a) Client truyền trang và moi_trang ở đâu? (b) Nếu hai dependency khác nhau cùng phụ thuộc vào một dependency thứ ba trong một request, hàm thứ ba chạy mấy lần, và làm sao đổi hành vi đó? (c) Dependency đặt trong dependencies=[...] của decorator khác dependency đặt ở tham số thế nào? (d) Trong dependency có yield, mã sau yield chạy khi nào?",
       "Tham số của dependency được khai báo như của path operation. FastAPI lưu kết quả dependency trong một request (cache) trừ khi use_cache=False.",
       "(a) Trong query string, như tham số truy vấn thường, và hiện trên /docs. (b) Một lần, vì FastAPI lưu kết quả trong phạm vi request; muốn chạy lại thì Depends(ham, use_cache=False). (c) Dependency trong decorator vẫn chạy và có thể ném lỗi nhưng giá trị trả về không được truyền vào hàm; dùng cho kiểm quyền. (d) Sau khi response đã được tạo; theo trang nguồn, với bản mới mã sau yield chạy sau khi response gửi xong, dùng để đóng session, giải phóng tài nguyên.",
       "Đúng (a) và (b) kèm use_cache (5 điểm). (c) đúng (2 điểm). (d) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Viết API danh sách bài nộp với: lớp PhanTrang(trang >= 1, moi_trang 1 đến 50) làm dependency dùng ở GET /bai-nop và GET /doi; dependency kiem_khoa đọc header X-Api-Key và ném 401 nếu sai, đặt trong dependencies của decorator cho POST /bai-nop; dependency nguoi_hien_tai phụ thuộc vào kiem_khoa và trả về tên đội tương ứng khoá, dùng ở GET /toi. Kiểm: phân trang đúng; moi_trang = 0 gây 422; POST thiếu khoá 401; /toi trả tên đội.",
       "Lớp dependency: khai báo __init__ với tham số có Annotated và Query. Dependency lồng: nguoi_hien_tai(khoa: Annotated[str, Depends(kiem_khoa)]).",
       "Bước 1: lớp PhanTrang với __init__ nhận trang, moi_trang có ràng buộc Query. Bước 2: kiem_khoa đọc Header, so với dict KHOA, trả về khoá. Bước 3: nguoi_hien_tai trả KHOA[khoa]. Bước 4: ba endpoint như đề, POST có dependencies=[Depends(kiem_khoa)]. Bước 5: kiểm bốn ca.",
       "Lớp dependency dùng ở hai endpoint (3 điểm). Dependency trong decorator chặn 401 (3 điểm). Dependency lồng nhau (2 điểm). Các ca thử (2 điểm).",
       r'''from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.testclient import TestClient

app = FastAPI()
KHOA = {"rong-1": "Đội Rồng", "ho-2": "Đội Hổ"}
BAI_NOP = [{"id": i, "doi": "Đội Rồng" if i % 2 else "Đội Hổ"} for i in range(1, 13)]


class PhanTrang:
    def __init__(self, trang: Annotated[int, Query(ge=1)] = 1, moi_trang: Annotated[int, Query(ge=1, le=50)] = 5):
        self.trang, self.moi_trang = trang, moi_trang

    def cat(self, ds):
        dau = (self.trang - 1) * self.moi_trang
        return ds[dau:dau + self.moi_trang]


def kiem_khoa(x_api_key: Annotated[str | None, Header()] = None):
    if x_api_key not in KHOA:
        raise HTTPException(status_code=401, detail="thiếu hoặc sai khoá")
    return x_api_key


def nguoi_hien_tai(khoa: Annotated[str, Depends(kiem_khoa)]):
    return KHOA[khoa]


@app.get("/bai-nop")
def ds_bai_nop(pt: Annotated[PhanTrang, Depends()]):
    return {"trang": pt.trang, "muc": pt.cat(BAI_NOP)}


@app.get("/doi")
def ds_doi(pt: Annotated[PhanTrang, Depends()]):
    return pt.cat(sorted(set(KHOA.values())))


@app.post("/bai-nop", status_code=201, dependencies=[Depends(kiem_khoa)])
def them_bai_nop():
    return {"ok": True}


@app.get("/toi")
def toi(doi: Annotated[str, Depends(nguoi_hien_tai)]):
    return {"doi": doi}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.get("/bai-nop", params={"trang": 3, "moi_trang": 5}).json()
    assert r["trang"] == 3 and [m["id"] for m in r["muc"]] == [11, 12]
    assert c.get("/doi").json() == ["Đội Hổ", "Đội Rồng"]
    assert c.get("/bai-nop", params={"moi_trang": 0}).status_code == 422
    assert c.post("/bai-nop").status_code == 401
    assert c.post("/bai-nop", headers={"X-Api-Key": "rong-1"}).status_code == 201
    assert c.get("/toi", headers={"X-Api-Key": "ho-2"}).json() == {"doi": "Đội Hổ"}
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết dependency ghi_nhat_ky có yield: trước yield ghi thời điểm bắt đầu vào một list toàn cục, sau yield (trong finally) ghi dòng kết thúc kèm nhãn thành công hay lỗi. Dùng ở GET /tinh/{n} tính tổng 1 đến n, ném HTTPException 400 khi n < 0. Kiểm: sau hai lời gọi (một thành công, một lỗi 400) nhật ký có 4 dòng theo đúng thứ tự và dòng kết thúc của lời gọi lỗi mang nhãn lỗi.",
       "Trong dependency có yield, bắt ngoại lệ bằng try/except/finally quanh yield; muốn FastAPI vẫn trả lỗi thì raise lại trong except.",
       "Bước 1: NHAT_KY = []; dependency ghi 'bat_dau', yield, except ghi lỗi và raise, else ghi thành công. Bước 2: endpoint dùng dependency trong decorator. Bước 3: gọi /tinh/10 và /tinh/-1, kiểm nhật ký.",
       "Dependency có yield với try/except (4 điểm). Lỗi vẫn truyền ra thành 400 (3 điểm). Nhật ký đúng thứ tự và nhãn (3 điểm).",
       r'''from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
NHAT_KY = []


def ghi_nhat_ky():
    NHAT_KY.append("bat_dau")
    try:
        yield
    except Exception:
        NHAT_KY.append("ket_thuc:loi")
        raise
    else:
        NHAT_KY.append("ket_thuc:thanh_cong")


@app.get("/tinh/{n}", dependencies=[Depends(ghi_nhat_ky)])
def tinh(n: int):
    if n < 0:
        raise HTTPException(status_code=400, detail="n phải không âm")
    return {"tong": n * (n + 1) // 2}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/tinh/10").json() == {"tong": 55}
    assert c.get("/tinh/-1").status_code == 400
    assert NHAT_KY == ["bat_dau", "ket_thuc:thanh_cong", "bat_dau", "ket_thuc:loi"], NHAT_KY
    print("OK")
'''),
    ],
    ["Depends giúp tránh lặp mã ở đâu trong một API?",
     "Vì sao tham số của dependency hiện trên /docs?",
     "Mã sau yield trong dependency dùng để làm gì?"]),

lesson("K4", 13, "Security: OAuth2 với Password, Bearer và JWT", 4.5,
    "Dựng luồng đăng nhập lấy token: băm mật khẩu bằng Argon2, phát JWT có hạn, đọc token từ header Authorization và lấy người dùng hiện tại bằng dependency.",
    ["OAuth2PasswordBearer đọc Bearer token từ header Authorization",
     "Không lưu mật khẩu thô, chỉ lưu băm Argon2 qua pwdlib",
     "JWT gồm payload có sub và exp, ký bằng khoá bí mật",
     "Token sai hoặc hết hạn trả 401 kèm WWW-Authenticate",
     "Khoá bí mật đọc từ biến môi trường, không ghi vào mã"],
    fa("security/oauth2-jwt", "OAuth2 with Password (and hashing), Bearer with JWT tokens",
       "Đọc trước ba trang Security - First Steps, Get Current User, Simple OAuth2 (menu trái mục Security), rồi toàn bộ trang này từ About JWT đến Check it. Mục Advanced usage with scopes đọc lướt.",
       "Trang cài PyJWT để ký token và pwdlib với Argon2 để băm mật khẩu."),
    [fr("FastAPI Tutorial: Security - First Steps", FA + "security/first-steps/", "Mục The password flow và OAuth2PasswordBearer",
        "Hiểu luồng trước khi thêm JWT."),
     fr("PyJWT docs: Usage Examples", "https://pyjwt.readthedocs.io/en/stable/usage.html", "Mục Encoding & Decoding Tokens with HS256 và Expiration Time Claim",
        "Tham chiếu các tham số encode, decode và lỗi ExpiredSignatureError.")],
    [("FastAPI Tutorial: OAuth2 with Password (and hashing), Bearer with JWT tokens", FA + "security/oauth2-jwt/", "Làm lại toàn bộ ví dụ, đăng nhập trên /docs bằng nút Authorize")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao băm mật khẩu bằng Argon2 thay vì SHA-256 như minh hoạ ở bài 9? (b) JWT có được mã hoá không, ai đọc được payload? (c) Điều gì xảy ra khi khoá bí mật bị lộ? (d) Vì sao đặt exp cho token và hậu quả của exp quá dài? (e) Header của response 401 nên có gì theo trang nguồn?",
       "Băm mật khẩu cần chậm và có salt. JWT ký chứ không mã hoá. Ký được thì giả mạo được.",
       "(a) Argon2 chậm có chủ đích và có salt nên khó dò bằng brute force và bảng tra; SHA-256 nhanh nên dễ dò. (b) Không mã hoá; payload chỉ base64, ai có token đều đọc được, chữ ký chỉ chống sửa. (c) Kẻ tấn công tự tạo token hợp lệ cho bất kỳ người dùng nào; phải đổi khoá và mọi token cũ mất hiệu lực. (d) Giới hạn thời gian token bị đánh cắp còn dùng được; exp quá dài thì rủi ro kéo dài. (e) WWW-Authenticate: Bearer.",
       "Mỗi câu 2 điểm, (a) phải nêu chậm và salt, (b) phải nêu ký khác mã hoá."),
    ex("van_dung", "code",
       "Dựng luồng đăng nhập đầy đủ: bảng người dùng giả với mật khẩu đã băm bằng pwdlib (Argon2); POST /token nhận OAuth2PasswordRequestForm, kiểm mật khẩu, trả access_token kiểu bearer có hạn 30 phút; dependency nguoi_hien_tai giải mã JWT bằng PyJWT, ném 401 kèm WWW-Authenticate nếu token sai; GET /toi trả về tên người dùng. Khoá bí mật đọc từ biến môi trường BI_MAT, nếu thiếu thì dùng khoá sinh ngẫu nhiên khi khởi động (chỉ để chạy thử). Kiểm: sai mật khẩu 401; không token 401; token hợp lệ trả tên; token bị sửa một ký tự 401.",
       "pwdlib: PasswordHash.recommended() có hash và verify. jwt.encode(payload, khoa, algorithm=\"HS256\"); jwt.decode(token, khoa, algorithms=[\"HS256\"]) ném jwt.InvalidTokenError khi sai.",
       "Bước 1: băm mật khẩu mẫu lúc khởi động. Bước 2: /token dùng OAuth2PasswordRequestForm (form username và password), verify, tạo JWT với sub và exp. Bước 3: nguoi_hien_tai dùng OAuth2PasswordBearer(tokenUrl=\"token\"), decode, tra người dùng. Bước 4: /toi. Bước 5: kiểm bốn ca; form gửi bằng data=.",
       "Băm bằng Argon2, không lưu mật khẩu thô (2 điểm). /token đúng form và trả bearer (3 điểm). Giải mã token và 401 có header (3 điểm). Khoá từ biến môi trường (2 điểm).",
       r'''import os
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
'''),
    ex("mo_rong", "code",
       "Thêm vào luồng trên: token hết hạn phải bị từ chối với detail \"token hết hạn\" (phân biệt với token sai), và endpoint POST /doi-mat-khau yêu cầu người dùng hiện tại, nhận mật khẩu cũ và mới qua body JSON, kiểm mật khẩu cũ rồi băm lại mật khẩu mới; sau đó mật khẩu cũ không đăng nhập được nữa. Kiểm bằng cách tạo token với exp trong quá khứ.",
       "jwt.ExpiredSignatureError là lớp con của InvalidTokenError nên phải bắt trước. Tạo token hết hạn bằng exp = now - 1 phút.",
       "Bước 1: tách except ExpiredSignatureError trước. Bước 2: mô hình DoiMatKhau(cu, moi) và endpoint dùng dependency nguoi_hien_tai. Bước 3: verify cũ, sai thì 400, đúng thì ghi băm mới. Bước 4: kiểm token hết hạn, đổi mật khẩu, đăng nhập lại bằng cũ thất bại và bằng mới thành công.",
       "Phân biệt token hết hạn và sai (4 điểm). Đổi mật khẩu băm lại (3 điểm). Kiểm đăng nhập sau đổi (3 điểm).",
       r'''import secrets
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
'''),
    ],
    ["Token được gửi ở header nào và theo định dạng gì?",
     "Vì sao không được ghi khoá bí mật vào mã nguồn?",
     "Khác nhau giữa 401 và 403 trong luồng này?"]),

lesson("K4", 14, "Middleware và CORS", 2.5,
    "Viết middleware đo thời gian xử lý và thêm header cho mọi response; cấu hình CORSMiddleware để trang web ở origin khác gọi được API.",
    ["Middleware bọc mọi request trước và sau path operation",
     "Thứ tự nhiều middleware: cái thêm sau chạy ngoài cùng",
     "Origin là bộ ba giao thức, tên miền và cổng",
     "CORSMiddleware với allow_origins, allow_methods, allow_headers",
     "Preflight OPTIONS do trình duyệt gửi trước request thật"],
    fa("middleware", "Middleware", "Toàn bộ trang Middleware rồi trang CORS (link ở phần đọc mở rộng)."),
    [fr("FastAPI Tutorial: CORS (Cross-Origin Resource Sharing)", FA + "cors/", "Mục Origin, Steps, Wildcards và Use CORSMiddleware",
        "Trang định nghĩa origin là bộ ba giao thức, tên miền và cổng; đây là lý do localhost:3000 và localhost:8000 là hai origin.")],
    [("FastAPI Tutorial: Middleware", FA + "middleware/", "Làm lại ví dụ X-Process-Time và xem header trong tab Network của trình duyệt")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Trang web tĩnh của bạn chạy ở http://localhost:5500, API FastAPI ở http://localhost:8000. (a) Hai địa chỉ có cùng origin không? (b) Khi trang gọi fetch POST với JSON tới API chưa cấu hình CORS, trình duyệt chặn ở bước nào và máy chủ có nhận request không? (c) Cấu hình allow_origins=[\"*\"] kèm allow_credentials=True có được không? (d) Khi đưa web lên GitHub Pages, origin cần thêm là gì?",
       "Origin khác nhau khi khác cổng. POST JSON là request không đơn giản nên có preflight OPTIONS.",
       "(a) Không, khác cổng là khác origin. (b) Trình duyệt gửi OPTIONS preflight; máy chủ không trả header cho phép nên trình duyệt không gửi request thật và báo lỗi CORS; với request đơn giản máy chủ vẫn nhận nhưng trình duyệt chặn đọc response. (c) Không: trang nguồn ghi khi cho phép credentials thì phải liệt kê origin rõ ràng, không dùng dấu sao. (d) https://<tên-tài-khoản>.github.io, không kèm đường dẫn.",
       "(a) và (d) đúng (4 điểm). (b) nêu được preflight (3 điểm). (c) đúng với lý do (3 điểm)."),
    ex("van_dung", "code",
       "Viết middleware đếm số request và thêm hai header X-Request-Id (số thứ tự) và X-Process-Time cho mọi response; thêm CORSMiddleware cho phép origin http://localhost:5500 và https://doi-rong.github.io, phương thức GET và POST, header Content-Type. Kiểm bằng TestClient: hai lời gọi liên tiếp có X-Request-Id 1 và 2; request OPTIONS preflight từ origin được phép trả về header access-control-allow-origin; từ origin lạ thì không có header đó.",
       "Preflight giả lập: client.options(path, headers={\"Origin\": ..., \"Access-Control-Request-Method\": \"POST\"}). Middleware viết bằng @app.middleware(\"http\") với hàm async nhận request và call_next.",
       "Bước 1: biến đếm trong closure hoặc toàn cục. Bước 2: middleware đo time.perf_counter, gọi call_next, gắn header. Bước 3: add_middleware(CORSMiddleware, ...). Bước 4: ba ca thử.",
       "Middleware gắn hai header (4 điểm). CORS cấu hình đúng danh sách (3 điểm). Kiểm preflight hai trường hợp (3 điểm).",
       r'''import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
DEM = {"n": 0}


@app.middleware("http")
async def danh_so(request: Request, call_next):
    DEM["n"] += 1
    so = DEM["n"]
    bat_dau = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Request-Id"] = str(so)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - bat_dau:.6f}"
    return response


app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5500", "https://doi-rong.github.io"],
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


@app.get("/ping")
def ping():
    return {"pong": True}


if __name__ == "__main__":
    c = TestClient(app)
    a, b = c.get("/ping"), c.get("/ping")
    assert a.headers["x-request-id"] == "1" and b.headers["x-request-id"] == "2" and float(a.headers["x-process-time"]) >= 0
    pre = c.options("/ping", headers={"Origin": "http://localhost:5500", "Access-Control-Request-Method": "POST"})
    assert pre.status_code == 200 and pre.headers["access-control-allow-origin"] == "http://localhost:5500"
    la = c.options("/ping", headers={"Origin": "http://ke-la.example", "Access-Control-Request-Method": "POST"})
    assert "access-control-allow-origin" not in la.headers
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hai middleware: một chặn request có header X-Block: 1 bằng cách trả 403 ngay không gọi call_next; một ghi thứ tự vào list để chứng minh middleware thêm sau chạy trước (ngoài cùng). Kiểm: request bình thường ghi nhật ký theo thứ tự ngoài vào trong rồi trong ra ngoài; request bị chặn không chạy path operation.",
       "Thêm middleware A rồi B thì B bọc ngoài A: B trước, A, hàm, A sau, B sau. Trả Response trực tiếp từ middleware để chặn.",
       "Bước 1: NHAT_KY list. Bước 2: middleware trong (thêm trước) ghi 'trong:vao' và 'trong:ra'. Bước 3: middleware ngoài (thêm sau) ghi 'ngoai:vao', kiểm X-Block, ghi 'ngoai:ra'. Bước 4: path operation ghi 'ham'. Bước 5: kiểm thứ tự và ca bị chặn.",
       "Chặn bằng Response trực tiếp (3 điểm). Chứng minh thứ tự bằng nhật ký (5 điểm). Path operation không chạy khi bị chặn (2 điểm).",
       r'''from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()
NHAT_KY = []


@app.middleware("http")
async def trong(request: Request, call_next):
    NHAT_KY.append("trong:vao")
    r = await call_next(request)
    NHAT_KY.append("trong:ra")
    return r


@app.middleware("http")
async def ngoai(request: Request, call_next):
    NHAT_KY.append("ngoai:vao")
    if request.headers.get("x-block") == "1":
        NHAT_KY.append("ngoai:chan")
        return JSONResponse(status_code=403, content={"detail": "bị chặn"})
    r = await call_next(request)
    NHAT_KY.append("ngoai:ra")
    return r


@app.get("/")
def goc():
    NHAT_KY.append("ham")
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/").status_code == 200
    assert NHAT_KY == ["ngoai:vao", "trong:vao", "ham", "trong:ra", "ngoai:ra"], NHAT_KY
    NHAT_KY.clear()
    assert c.get("/", headers={"X-Block": "1"}).status_code == 403
    assert NHAT_KY == ["ngoai:vao", "ngoai:chan"], NHAT_KY
    print("OK")
'''),
    ],
    ["Middleware chạy ở đâu so với dependency và path operation?",
     "Vì sao localhost:5500 và localhost:8000 là hai origin?",
     "Preflight là gì và khi nào trình duyệt gửi?"]),

lesson("K4", 15, "Cơ sở dữ liệu SQL với SQLModel", 4.5,
    "Lưu dữ liệu vào SQLite qua SQLModel: định nghĩa bảng, tạo engine, session làm dependency, CRUD với mô hình tách riêng cho tạo, xem và cập nhật.",
    ["SQLModel vừa là mô hình Pydantic vừa là bảng SQLAlchemy",
     "Engine tạo một lần, session tạo mỗi request qua dependency có yield",
     "Tạo bảng khi khởi động bằng lifespan",
     "Tách HeroBase, Hero, HeroPublic, HeroCreate, HeroUpdate theo mẫu nguồn",
     "select, session.get, add, commit, refresh, delete"],
    fa("sql-databases", "SQL (Relational) Databases",
       "Toàn bộ trang: Create the App with a Single Model rồi Update the App with Multiple Models.",
       "Trang dùng SQLite trong tệp database.db; cài bằng pip install sqlmodel. Lời giải dùng SQLite trong bộ nhớ để chạy thử không để lại tệp."),
    [fr("SQLModel docs: Tutorial - User Guide", "https://sqlmodel.tiangolo.com/tutorial/", "Mục Create a Table with SQLModel và Read Data; đọc thêm Filter Data khi cần where",
        "Tài liệu gốc của SQLModel, cùng tác giả với FastAPI, cho các truy vấn ngoài phạm vi trang FastAPI.")],
    [("FastAPI Tutorial: SQL (Relational) Databases", FA + "sql-databases/", "Làm lại toàn bộ ví dụ Hero, mở /docs tạo vài bản ghi rồi mở tệp database.db bằng một trình xem SQLite")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao trang nguồn tách Hero (table=True) khỏi HeroPublic, HeroCreate, HeroUpdate thay vì dùng một lớp? (b) Vì sao engine tạo một lần còn session tạo mỗi request? (c) SQLite với connect_args check_same_thread=False để làm gì và vì sao chỉ cần với SQLite? (d) Sau session.add và session.commit, vì sao cần session.refresh trước khi trả về?",
       "Mỗi mô hình có mục đích: nhập (không có id), xem (có id, không lộ trường mật), cập nhật (mọi trường tuỳ chọn). Sau commit, SQLModel làm hết hạn thuộc tính để tránh dữ liệu cũ.",
       "(a) Mô hình tạo không có id và có thể có trường mật; mô hình xem có id và bỏ trường mật; mô hình cập nhật mọi trường tuỳ chọn; một lớp không thể vừa bắt buộc vừa tuỳ chọn. (b) Engine giữ kết nối và cấu hình dùng chung; session là đơn vị công việc ngắn, mỗi request một session để cô lập và dọn dẹp. (c) FastAPI có thể xử lý một request trên nhiều thread; SQLite mặc định chỉ cho một thread dùng kết nối; tuỳ chọn này nới lỏng; các hệ khác không có giới hạn đó. (d) Sau commit các thuộc tính hết hạn, refresh nạp lại từ cơ sở dữ liệu để có id tự sinh và giá trị mặc định.",
       "Mỗi câu 2,5 điểm; (a) phải nêu được ba mục đích khác nhau."),
    ex("van_dung", "code",
       "Dựng API đội thi lưu bằng SQLModel trên SQLite trong bộ nhớ: bảng Doi (id, ten, truong, so_thanh_vien, ghi_chu_noi_bo), tách DoiBase, DoiTao, DoiXem (không có ghi_chu_noi_bo), DoiCapNhat; session là dependency có yield; tạo bảng trong lifespan. Endpoint: POST /doi 201, GET /doi với offset và limit (limit tối đa 100), GET /doi/{id}, PATCH /doi/{id}, DELETE /doi/{id} 204. Kiểm: tạo ba đội, phân trang, PATCH giữ trường không gửi, response không lộ ghi_chu_noi_bo, xoá rồi GET 404.",
       "SQLite trong bộ nhớ dùng chung giữa các session: create_engine(\"sqlite://\", connect_args={\"check_same_thread\": False}, poolclass=StaticPool). Cập nhật: doi.sqlmodel_update(body.model_dump(exclude_unset=True)).",
       "Bước 1: các mô hình theo mẫu nguồn. Bước 2: engine StaticPool, hàm get_session có yield, lifespan gọi SQLModel.metadata.create_all. Bước 3: năm endpoint. Bước 4: kiểm năm ca. TestClient dùng dạng with để lifespan chạy.",
       "Mô hình tách đúng và DoiXem không lộ trường nội bộ (3 điểm). Session dependency và lifespan (2 điểm). CRUD đủ năm endpoint (3 điểm). Kiểm phân trang và PATCH (2 điểm).",
       r'''from contextlib import asynccontextmanager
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
'''),
    ex("mo_rong", "code",
       "Thêm bảng BaiNop (id, doi_id khoá ngoại tới Doi, tieu_de, diem có thể None) với quan hệ Relationship hai chiều; endpoint POST /doi/{id}/bai-nop, GET /doi/{id}/bai-nop, và GET /bang-xep-hang trả về các đội kèm điểm cao nhất, sắp giảm dần, đội chưa có điểm xếp cuối. Kiểm: bài nộp cho đội không có trả 404; bảng xếp hạng đúng thứ tự với ba đội.",
       "Field(foreign_key=\"doi.id\"); Relationship(back_populates=...). Tính điểm cao nhất bằng Python sau khi nạp doi.bai_nop để đơn giản; sắp bằng key với None xếp cuối.",
       "Bước 1: hai bảng với Relationship. Bước 2: POST kiểm đội tồn tại rồi thêm bài. Bước 3: GET liệt kê. Bước 4: bảng xếp hạng duyệt mọi đội, điểm cao nhất của list điểm không None, sắp xếp giảm dần với None cuối. Bước 5: kiểm.",
       "Khoá ngoại và Relationship (3 điểm). 404 khi đội không có (2 điểm). Bảng xếp hạng đúng, None xếp cuối (5 điểm).",
       r'''from contextlib import asynccontextmanager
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
'''),
    ],
    ["Vì sao session tạo mỗi request bằng dependency có yield?",
     "Mô hình nào không được có trường mật?",
     "Khi đưa lên máy chủ thật, trang nguồn khuyên đổi SQLite sang gì?"]),
]
