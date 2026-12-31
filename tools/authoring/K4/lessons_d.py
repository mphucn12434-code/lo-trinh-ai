from common import lesson, ex, fr, src
from lessons_a import fa, FA, MIT102, MIT102_P, OPENED

ST = "https://docs.streamlit.io/"
ST_P = "Streamlit docs (tài liệu chính thức của Streamlit)"

LESSONS = [
lesson("K4", 16, "Ứng dụng nhiều file, Background Tasks, Static Files và Metadata", 3.5,
    "Chia API thành nhiều module bằng APIRouter, chạy việc nền sau khi trả response, phục vụ tệp tĩnh và đặt thông tin mô tả cho tài liệu.",
    ["APIRouter với prefix, tags và dependencies chung",
     "include_router gắn router vào app chính",
     "BackgroundTasks chạy hàm sau khi response gửi",
     "StaticFiles mount một thư mục tĩnh",
     "title, version, openapi_tags và docs_url của FastAPI()"],
    fa("bigger-applications", "Bigger Applications - Multiple Files",
       "Toàn bộ trang Bigger Applications, rồi ba trang Background Tasks, Metadata and Docs URLs, Static Files (link ở phần đọc mở rộng)."),
    [fr("FastAPI Tutorial: Background Tasks", FA + "background-tasks/", "Mục Using BackgroundTasks, Dependency Injection và Caveat",
        "Trang nói việc nền nặng không cần chung bộ nhớ thì nên dùng công cụ như Celery; BackgroundTasks hợp với việc nhỏ như gửi thông báo."),
     fr("FastAPI Tutorial: Metadata and Docs URLs", FA + "metadata/", "Mục Metadata for API và Metadata for tags; đọc thêm trang Static Files cùng mục",
        "Đặt tên và mô tả cho API trước khi công bố.")],
    [("FastAPI Tutorial: Bigger Applications - Multiple Files", FA + "bigger-applications/", "Làm lại cấu trúc thư mục app/routers và chạy bằng fastapi dev")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Router doi có prefix /doi và router bai_nop có prefix /bai-nop, cả hai được include với dependencies=[Depends(kiem_khoa)]; endpoint nào phải gửi khoá? (b) Một endpoint gửi email xác nhận mất 3 giây; nên dùng BackgroundTasks hay gọi trực tiếp, và client thấy gì khác nhau? (c) Khi nào trang nguồn khuyên dùng Celery thay BackgroundTasks? (d) Mount StaticFiles tại /static với thư mục static, tệp static/logo.png truy cập ở URL nào?",
       "Dependencies ở include_router áp cho mọi endpoint của router. BackgroundTasks chạy sau khi response đã gửi.",
       "(a) Mọi endpoint của cả hai router. (b) BackgroundTasks: client nhận response ngay, email gửi sau; gọi trực tiếp thì client chờ 3 giây. (c) Khi việc nặng, cần chạy trên nhiều tiến trình hay máy khác và không cần chung biến với app. (d) /static/logo.png.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Tổ chức API thành ba phần trong một file để chạy thử (ghi chú cách tách ra thư mục app/routers): router doi (prefix /doi, tags doi) có GET / và GET /{ma}; router bai_nop (prefix /bai-nop) có POST / nhận bài và dùng BackgroundTasks ghi một dòng vào list NHAT_KY sau khi trả 202; app chính có title, version, openapi_tags, và include cả hai router với dependency kiểm header X-Api-Key. Kiểm: thiếu khoá 401 ở cả hai router; POST trả 202 và sau đó NHAT_KY có dòng; openapi.json có title và tags.",
       "TestClient chạy background task trước khi trả về response cho mã kiểm thử nên có thể assert ngay sau lời gọi. include_router(router, dependencies=[Depends(...)]).",
       "Bước 1: hai APIRouter. Bước 2: hàm nền ghi_nhat_ky(ma_doi) append vào NHAT_KY; endpoint nhận background_tasks: BackgroundTasks và add_task. Bước 3: FastAPI(title=..., version=..., openapi_tags=[...]). Bước 4: include hai router với dependencies. Bước 5: kiểm.",
       "Hai router có prefix và tags (3 điểm). BackgroundTasks ghi nhật ký sau 202 (3 điểm). Dependency chung qua include_router (2 điểm). Metadata trong openapi (2 điểm).",
       r'''# Khi tách thư mục: app/main.py, app/routers/doi.py, app/routers/bai_nop.py, app/dependencies.py; main import router từ routers.
from typing import Annotated
from fastapi import APIRouter, BackgroundTasks, Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

NHAT_KY = []
DOI = {1: "Rồng", 2: "Hổ"}


def kiem_khoa(x_api_key: Annotated[str | None, Header()] = None):
    if x_api_key != "demo":
        raise HTTPException(status_code=401, detail="thiếu khoá")


doi_router = APIRouter(prefix="/doi", tags=["doi"])


@doi_router.get("/")
def ds_doi():
    return [{"id": k, "ten": v} for k, v in DOI.items()]


@doi_router.get("/{ma}")
def mot_doi(ma: int):
    if ma not in DOI:
        raise HTTPException(status_code=404, detail="không có đội")
    return {"id": ma, "ten": DOI[ma]}


class BaiNop(BaseModel):
    doi_id: int
    tieu_de: str


def ghi_nhat_ky(doi_id, tieu_de):
    NHAT_KY.append(f"đội {doi_id} nộp: {tieu_de}")


bai_router = APIRouter(prefix="/bai-nop", tags=["bai-nop"])


@bai_router.post("/", status_code=202)
def nop(bai: BaiNop, background_tasks: BackgroundTasks):
    if bai.doi_id not in DOI:
        raise HTTPException(status_code=404, detail="không có đội")
    background_tasks.add_task(ghi_nhat_ky, bai.doi_id, bai.tieu_de)
    return {"da_nhan": True}


app = FastAPI(title="API hackathon", version="0.2.0",
              openapi_tags=[{"name": "doi", "description": "Đội thi"}, {"name": "bai-nop", "description": "Bài nộp"}])
app.include_router(doi_router, dependencies=[Depends(kiem_khoa)])
app.include_router(bai_router, dependencies=[Depends(kiem_khoa)])


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/doi/").status_code == 401 and c.post("/bai-nop/", json={"doi_id": 1, "tieu_de": "v1"}).status_code == 401
    dau = {"X-Api-Key": "demo"}
    assert c.get("/doi/2", headers=dau).json() == {"id": 2, "ten": "Hổ"}
    r = c.post("/bai-nop/", json={"doi_id": 1, "tieu_de": "bản 1"}, headers=dau)
    assert r.status_code == 202 and NHAT_KY == ["đội 1 nộp: bản 1"]
    tl = c.get("/openapi.json").json()
    assert tl["info"]["title"] == "API hackathon" and [t["name"] for t in tl["tags"]] == ["doi", "bai-nop"]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Tạo thư mục tĩnh tạm chứa index.html và style.css, mount vào /static, và đặt docs_url=\"/tai-lieu\", redoc_url=None. Kiểm: GET /static/index.html trả 200 với content-type text/html; GET /static/khong-co.css trả 404; /tai-lieu trả 200 còn /docs và /redoc trả 404.",
       "Dùng tempfile.mkdtemp để tạo thư mục, ghi hai tệp, rồi app.mount(\"/static\", StaticFiles(directory=thu_muc), name=\"static\").",
       "Bước 1: tạo thư mục tạm và hai tệp. Bước 2: FastAPI(docs_url=\"/tai-lieu\", redoc_url=None) và mount. Bước 3: bốn ca kiểm.",
       "Mount và phục vụ tệp đúng content-type (4 điểm). 404 cho tệp không có (2 điểm). Đổi docs_url, tắt redoc (4 điểm).",
       r'''import tempfile
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.testclient import TestClient

thu_muc = Path(tempfile.mkdtemp())
(thu_muc / "index.html").write_text("<!doctype html><title>Demo</title><h1>Đội Rồng</h1>", encoding="utf-8")
(thu_muc / "style.css").write_text("h1 { color: navy }", encoding="utf-8")

app = FastAPI(docs_url="/tai-lieu", redoc_url=None)
app.mount("/static", StaticFiles(directory=thu_muc), name="static")


@app.get("/")
def goc():
    return {"xem": "/static/index.html"}


if __name__ == "__main__":
    c = TestClient(app)
    r = c.get("/static/index.html")
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/html") and "Đội Rồng" in r.text
    assert c.get("/static/style.css").headers["content-type"].startswith("text/css")
    assert c.get("/static/khong-co.css").status_code == 404
    assert c.get("/tai-lieu").status_code == 200 and c.get("/docs").status_code == 404 and c.get("/redoc").status_code == 404
    print("OK")
'''),
    ],
    ["APIRouter giúp gì khi app có hàng chục endpoint?",
     "BackgroundTasks hợp với việc nào, không hợp với việc nào?",
     "Tệp tĩnh phục vụ qua StaticFiles có đi qua path operation không?"]),

lesson("K4", 17, "Kiểm thử: chọn ca thử có hệ thống và TestClient", 4,
    "Chọn ca thử bằng cách chia miền đầu vào thành các phân hoạch, viết test tự động cho API bằng pytest và TestClient, tách test khỏi mã app.",
    ["Test-first: viết đặc tả, viết test, rồi mới cài",
     "Chia miền đầu vào và đầu ra thành phân hoạch, lấy biên",
     "Test đơn vị và test tích hợp khác nhau ở phạm vi",
     "Regression test giữ lỗi cũ không quay lại",
     "pytest tìm hàm test_ và chạy TestClient không cần máy chủ"],
    src("Reading 2: Testing", MIT102_P, MIT102 + "02-testing/",
        "Toàn bộ bài đọc, chú ý các mục Choosing test cases by partitioning, Black box and glass box testing, Coverage và Automated regression testing. Ví dụ viết bằng TypeScript.",
        OPENED + ": trang công khai, không cần tài khoản, có câu hỏi tự kiểm xen trong bài. Dùng làm nguồn chính vì phương pháp chọn ca thử không phụ thuộc ngôn ngữ; cách chạy test cho FastAPI ở phần đọc mở rộng."),
    [fr("FastAPI Tutorial: Testing", FA + "testing/", "Toàn bộ trang: Using TestClient, Separating tests, Testing: extended example, Run it",
        "Cách viết test cho FastAPI bằng pytest và httpx; đọc ngay sau bài đọc của MIT."),
     fr("pytest docs: Get Started", "https://docs.pytest.org/en/stable/getting-started.html", "Mục Create your first test và Run multiple tests",
        "Lệnh pytest và cách đặt tên tệp, hàm để pytest tìm thấy.")],
    [("Reading 2: Testing", MIT102 + "02-testing/", "Các ô reading exercises trong bài, chấm ngay trên trang"),
     ("FastAPI Tutorial: Testing", FA + "testing/", "Làm lại ví dụ tách test_main.py và chạy pytest")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Endpoint GET /xep-loai nhận tham số diem (float) và trả về xếp loại: yếu dưới 5, trung bình từ 5 đến dưới 6,5, khá từ 6,5 đến dưới 8, giỏi từ 8 đến 10; ngoài đoạn 0 đến 10 trả 422. Chia miền đầu vào thành các phân hoạch và liệt kê bộ ca thử nhỏ nhất bao phủ mọi phân hoạch và mọi biên. Ghi rõ ca nào là biên.",
       "Mỗi khoảng xếp loại là một phân hoạch; hai khoảng ngoài đoạn là hai phân hoạch nữa. Biên là các điểm 0, 5, 6,5, 8, 10 và giá trị sát ngoài.",
       "Phân hoạch: âm; 0 đến dưới 5; 5 đến dưới 6,5; 6,5 đến dưới 8; 8 đến 10; trên 10. Ca thử: -0,1 (biên ngoài, 422); 0 (biên, yếu); 4,9 (biên trong, yếu); 5 (biên, trung bình); 6,4 (trung bình); 6,5 (biên, khá); 7,9 (khá); 8 (biên, giỏi); 10 (biên, giỏi); 10,1 (biên ngoài, 422). Có thể thêm một giá trị giữa mỗi khoảng, nhưng bộ trên đã bao phủ mọi phân hoạch và biên.",
       "Liệt kê đủ 6 phân hoạch (4 điểm). Đủ biên hai phía của mỗi ngưỡng (4 điểm). Ghi rõ kết quả mong đợi của từng ca (2 điểm)."),
    ex("van_dung", "code",
       "Viết endpoint /xep-loai theo đặc tả ở bài tập 1 và bộ test pytest trong cùng tệp (các hàm test_...) dùng TestClient, gồm một hàm test tham số hoá bằng pytest.mark.parametrize chạy toàn bộ bộ ca thử biên. Tệp phải chạy được cả bằng pytest lẫn python trực tiếp (khi chạy trực tiếp, tự gọi các hàm test và in OK).",
       "pytest.mark.parametrize(\"diem,mong_doi\", [...]). Khi chạy trực tiếp, lặp qua danh sách ca và gọi hàm test với từng bộ tham số.",
       "Bước 1: endpoint với Query(ge=0, le=10). Bước 2: danh sách CA gồm (điểm, xếp loại) và CA_LOI gồm điểm ngoài đoạn. Bước 3: hai hàm test tham số hoá. Bước 4: khối main gọi lại các hàm test cho từng ca.",
       "Endpoint đúng ngưỡng (3 điểm). Test tham số hoá bao phủ biên (4 điểm). Chạy được bằng cả pytest và python (3 điểm).",
       r'''from typing import Annotated
import pytest
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/xep-loai")
def xep_loai(diem: Annotated[float, Query(ge=0, le=10)]):
    if diem < 5:
        loai = "yeu"
    elif diem < 6.5:
        loai = "trung_binh"
    elif diem < 8:
        loai = "kha"
    else:
        loai = "gioi"
    return {"diem": diem, "xep_loai": loai}


client = TestClient(app)
CA = [(0, "yeu"), (4.9, "yeu"), (5, "trung_binh"), (6.4, "trung_binh"), (6.5, "kha"), (7.9, "kha"), (8, "gioi"), (10, "gioi")]
CA_LOI = [-0.1, 10.1, "abc"]


@pytest.mark.parametrize("diem,mong_doi", CA)
def test_xep_loai(diem, mong_doi):
    r = client.get("/xep-loai", params={"diem": diem})
    assert r.status_code == 200 and r.json()["xep_loai"] == mong_doi


@pytest.mark.parametrize("diem", CA_LOI)
def test_ngoai_doan(diem):
    assert client.get("/xep-loai", params={"diem": diem}).status_code == 422


if __name__ == "__main__":
    for d, m in CA:
        test_xep_loai(d, m)
    for d in CA_LOI:
        test_ngoai_doan(d)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết một regression test cho lỗi sau: endpoint POST /trung-binh nhận list điểm và từng trả 500 khi list rỗng (ZeroDivisionError). Sửa để trả 422 với thông điệp rõ, rồi viết test ghi rõ trong tên và docstring rằng đây là regression test cho lỗi list rỗng. Thêm test glass box cho nhánh làm tròn: trung bình 7,345 phải trả 7,35 (hai chữ số, làm tròn kiểu ngân hàng của Python có thể cho 7,34; chọn một quy ước và test đúng quy ước đó).",
       "Python round(7.345, 2) có thể cho 7.34 vì biểu diễn nhị phân; dùng Decimal với quantize và ROUND_HALF_UP nếu muốn 7,35. Test phải ghi quy ước đã chọn.",
       "Bước 1: endpoint kiểm list rỗng và ném HTTPException 422. Bước 2: làm tròn bằng Decimal ROUND_HALF_UP. Bước 3: test_regression_list_rong và test_lam_tron_half_up. Bước 4: khối main chạy cả hai.",
       "Sửa lỗi và trả 422 (3 điểm). Regression test đặt tên rõ (3 điểm). Làm tròn có quy ước và test đúng (4 điểm).",
       r'''from decimal import ROUND_HALF_UP, Decimal
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def lam_tron_2(x):
    return float(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


@app.post("/trung-binh")
def trung_binh(diem: list[float]):
    if not diem:   # trước đây chia cho 0 và trả 500
        raise HTTPException(status_code=422, detail="danh sách điểm rỗng")
    return {"trung_binh": lam_tron_2(sum(diem) / len(diem))}


client = TestClient(app)


def test_regression_list_rong():
    """Regression: list rỗng từng gây ZeroDivisionError và 500; nay phải là 422 có thông điệp."""
    r = client.post("/trung-binh", json=[])
    assert r.status_code == 422 and "rỗng" in r.json()["detail"]


def test_lam_tron_half_up():
    """Quy ước: làm tròn nửa lên (7,345 thành 7,35), không dùng round() mặc định của Python."""
    assert client.post("/trung-binh", json=[7.345]).json() == {"trung_binh": 7.35}
    assert client.post("/trung-binh", json=[8, 7.5, 9]).json() == {"trung_binh": 8.17}


if __name__ == "__main__":
    test_regression_list_rong()
    test_lam_tron_half_up()
    print("OK")
'''),
    ],
    ["Phân hoạch miền đầu vào giúp chọn ca thử thế nào?",
     "Black box và glass box khác nhau ở đâu?",
     "Vì sao regression test phải giữ lại sau khi lỗi đã sửa?"]),

lesson("K4", 18, "Gỡ lỗi và đo hiệu năng", 3.5,
    "Tái hiện lỗi, khoanh vùng bằng phương pháp khoa học, dùng logging thay print, chạy debugger với FastAPI, và đo thời gian từng phần bằng profiler.",
    ["Làm lỗi không thể xảy ra trước, rồi mới làm lỗi dễ tìm",
     "Tái hiện lỗi bằng một ca thử nhỏ nhất trước khi sửa",
     "logging có mức, định dạng và nơi ghi; print thì không",
     "Chạy uvicorn từ mã để đặt breakpoint trong IDE",
     "cProfile và timeit đo trước khi tối ưu"],
    src("Reading 13: (Avoiding) Debugging", MIT102_P, MIT102 + "13-debugging/",
        "Toàn bộ bài đọc: từ First defense: make bugs impossible đến Fix the bug.",
        OPENED + ": trang công khai, không cần tài khoản. Video Missing Semester về debugging và profiling ở phần đọc mở rộng là bài giảng MIT, có nhúng YouTube."),
    [fr("Missing Semester: Debugging and Profiling", "https://missing.csail.mit.edu/2020/debugging-profiling/",
        "Video bài giảng và các mục Printf debugging and Logging, Debuggers, Profilers; mục Exercises cuối trang",
        "Bài giảng MIT CSAIL có video YouTube (mã l812pUnKxME ghi trên trang) về logging, pdb, cProfile và các công cụ đo."),
     fr("FastAPI Tutorial: Debugging", FA + "debugging/", "Mục Call uvicorn và Run your code with your debugger",
        "Cách chạy app bằng uvicorn.run trong khối main để đặt breakpoint trong VS Code hoặc PyCharm.")],
    [("Reading 13: (Avoiding) Debugging", MIT102 + "13-debugging/", "Các ô reading exercises trong bài"),
     ("Missing Semester: Debugging and Profiling", "https://missing.csail.mit.edu/2020/debugging-profiling/", "Mục Exercises: phần Debugging và Profiling; nguồn không công bố lời giải")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Người dùng báo: API đôi khi trả 500 khi lọc bài nộp theo ngày. (a) Theo bài đọc, bước đầu tiên là gì và vì sao không sửa ngay? (b) Nêu ba giả thuyết có thể và cách kiểm từng giả thuyết bằng một ca thử hay một dòng log. (c) Sau khi sửa, cần làm gì để lỗi không quay lại? (d) Vì sao bài đọc xếp assert và kiểu tĩnh vào hàng phòng thủ thứ nhất?",
       "Tái hiện trước, giả thuyết, thí nghiệm, kết luận. Phòng thủ thứ nhất là làm cho lỗi không thể viết ra được.",
       "(a) Tái hiện lỗi bằng một ca nhỏ nhất, vì chưa tái hiện được thì không biết sửa có trúng không. (b) Ví dụ: ngày gửi sai định dạng không được kiểm (test gửi 31/02); múi giờ None so với có múi giờ (log kiểu của hai giá trị trước phép so sánh); bản ghi có ngày None (test thêm bản ghi thiếu ngày). (c) Thêm regression test cho đúng ca đã tái hiện. (d) Vì chúng chặn lỗi ngay lúc viết hoặc lúc chạy sớm, trước khi lan ra xa nơi gây ra.",
       "(a) đúng (2 điểm). Ba giả thuyết có cách kiểm (4 điểm). (c) regression test (2 điểm). (d) đúng (2 điểm)."),
    ex("van_dung", "code",
       "Endpoint GET /loc nhận tham số ngay (chuỗi) và lọc list bài nộp có trường ngay_nop (một số là None). Mã hiện tại so sánh chuỗi trực tiếp và gây lỗi khi gặp None. Hãy: (1) viết một ca thử tái hiện lỗi 500 trên bản cũ (giữ bản cũ trong hàm loc_cu để test chứng minh), (2) sửa bằng kiểu date và bỏ qua bản ghi None, (3) thay print bằng logging với logger tên theo module, ghi mức DEBUG số bản ghi bị bỏ qua, (4) kiểm rằng log có dòng đó bằng logging handler bắt vào bộ nhớ.",
       "Dùng logging.getLogger(__name__) và một Handler tuỳ chỉnh có emit lưu record vào list. Bản cũ ném TypeError khi so None với chuỗi bằng >=? Thực ra so sánh == với None không ném; bản cũ nên dùng .startswith để tái hiện AttributeError.",
       "Bước 1: dữ liệu có một ngay_nop None. Bước 2: loc_cu dùng b[\"ngay_nop\"].startswith(ngay) nên None gây AttributeError; test gọi hàm và bắt AttributeError (hoặc qua TestClient với raise_server_exceptions=False để thấy 500). Bước 3: endpoint mới parse date, bỏ qua None, logger.debug số bỏ qua. Bước 4: handler bộ nhớ, đặt mức DEBUG, kiểm có dòng chứa 'bỏ qua 1'.",
       "Tái hiện lỗi bằng test (3 điểm). Sửa đúng với kiểu date (3 điểm). logging thay print với mức và tên logger (2 điểm). Kiểm log bằng handler (2 điểm).",
       r'''import logging
from datetime import date
from fastapi import FastAPI
from fastapi.testclient import TestClient

logger = logging.getLogger(__name__)
BAI = [{"id": 1, "ngay_nop": "2027-07-01"}, {"id": 2, "ngay_nop": None}, {"id": 3, "ngay_nop": "2027-07-02"}]


def loc_cu(ngay):   # bản cũ: giữ lại để chứng minh lỗi
    return [b for b in BAI if b["ngay_nop"].startswith(ngay)]


app = FastAPI()


@app.get("/loc")
def loc(ngay: date):
    bo_qua = 0
    kq = []
    for b in BAI:
        if b["ngay_nop"] is None:
            bo_qua += 1
            continue
        if date.fromisoformat(b["ngay_nop"]) == ngay:
            kq.append(b["id"])
    logger.debug("lọc ngày %s: %d khớp, bỏ qua %d bản ghi thiếu ngày", ngay, len(kq), bo_qua)
    return {"ids": kq}


class BatLog(logging.Handler):
    def __init__(self):
        super().__init__(); self.dong = []

    def emit(self, record):
        self.dong.append(self.format(record))


if __name__ == "__main__":
    try:
        loc_cu("2027-07-01")
    except AttributeError:
        pass
    else:
        raise AssertionError("bản cũ phải lỗi với None")
    bat = BatLog(); bat.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
    logger.addHandler(bat); logger.setLevel(logging.DEBUG)
    c = TestClient(app)
    assert c.get("/loc", params={"ngay": "2027-07-01"}).json() == {"ids": [1]}
    assert c.get("/loc", params={"ngay": "31/02/2027"}).status_code == 422
    assert any("bỏ qua 1" in d and d.startswith("DEBUG") for d in bat.dong), bat.dong
    print("OK")
'''),
    ex("mo_rong", "code",
       "Có hàm tim_trung(ds) trả về các phần tử xuất hiện từ hai lần, cài bằng hai vòng lặp lồng nhau. Dùng cProfile hoặc time.perf_counter đo thời gian với 20 000 phần tử, viết bản dùng Counter, đo lại, và in tỉ lệ tăng tốc. Test khẳng định hai bản cho cùng kết quả trên nhiều đầu vào (kể cả rỗng và toàn trùng) và bản mới nhanh hơn ít nhất 10 lần trên đầu vào lớn.",
       "collections.Counter đếm một lượt. Đo bằng perf_counter quanh lời gọi; so sánh kết quả dưới dạng set hoặc sorted list.",
       "Bước 1: bản chậm O(n²). Bước 2: bản Counter O(n). Bước 3: random với seed cố định tạo 20 000 số trong khoảng nhỏ để có trùng. Bước 4: đo, assert bằng nhau và tỉ lệ >= 10.",
       "Hai bản cùng kết quả trên 4 đầu vào (3 điểm). Đo thời gian đúng cách (3 điểm). Tỉ lệ tăng tốc được kiểm (2 điểm). Có dùng cProfile hoặc nêu cách đọc kết quả của nó trong chú thích (2 điểm).",
       r'''import cProfile
import io
import pstats
import random
import time
from collections import Counter


def tim_trung_cham(ds):
    kq = []
    for i, x in enumerate(ds):
        if x in kq:
            continue
        for y in ds[i + 1:]:
            if x == y:
                kq.append(x)
                break
    return sorted(kq)


def tim_trung_nhanh(ds):
    return sorted(x for x, n in Counter(ds).items() if n >= 2)


def do(ham, ds):
    t = time.perf_counter(); kq = ham(ds); return kq, time.perf_counter() - t


if __name__ == "__main__":
    for ca in ([], [1, 1, 1], [1, 2, 3], [3, 1, 3, 2, 1, 5]):
        assert tim_trung_cham(ca) == tim_trung_nhanh(ca), ca
    random.seed(7)
    lon = [random.randint(1, 3000) for _ in range(20000)]
    kq1, t1 = do(tim_trung_cham, lon)
    kq2, t2 = do(tim_trung_nhanh, lon)
    assert kq1 == kq2 and len(kq1) > 0
    assert t1 / max(t2, 1e-9) >= 10, (t1, t2)
    # cProfile: cột cumtime cho biết hàm nào chiếm thời gian; ở bản chậm phần lớn nằm trong tim_trung_cham.
    pr = cProfile.Profile(); pr.enable(); tim_trung_nhanh(lon); pr.disable()
    bo_dem = io.StringIO(); pstats.Stats(pr, stream=bo_dem).sort_stats("cumulative").print_stats(3)
    assert "tim_trung_nhanh" in bo_dem.getvalue()
    print(f"chậm {t1:.3f}s, nhanh {t2:.4f}s, gấp {t1 / max(t2, 1e-9):.0f} lần")
    print("OK")
'''),
    ],
    ["Vì sao phải tái hiện lỗi trước khi sửa?",
     "logging hơn print ở điểm nào khi app chạy trên máy chủ?",
     "Vì sao phải đo trước khi tối ưu?"]),

lesson("K4", 19, "Streamlit: khái niệm cơ bản và ứng dụng đầu tiên", 4,
    "Dựng giao diện dữ liệu bằng Streamlit: luồng chạy lại từ đầu mỗi tương tác, widget, bố cục, caching, session state, và một ứng dụng nhiều trang.",
    ["Streamlit chạy lại toàn bộ script sau mỗi tương tác",
     "Widget trả về giá trị hiện tại, không cần callback",
     "st.cache_data cho dữ liệu, st.cache_resource cho kết nối",
     "st.session_state giữ giá trị qua các lần chạy lại",
     "st.navigation và st.Page cho ứng dụng nhiều trang"],
    src("Basic concepts of Streamlit", ST_P, ST + "get-started/fundamentals/main-concepts",
        "Toàn bộ trang Basic concepts (Development flow, Data flow, Display and style data, Widgets, Layout), rồi trang Advanced concepts (Caching, Session State, Connections) và hai tutorial Create an app, Create a multipage app (link ở phần đọc mở rộng).",
        OPENED + ": trang đọc được toàn bộ, không cần tài khoản. Cài bằng pip install streamlit, chạy bằng streamlit run ten_tep.py. MIT không có khoá công khai về Streamlit nên dùng tài liệu chính thức."),
    [fr("Streamlit docs: Create an app", ST + "get-started/tutorials/create-an-app", "Toàn bộ tutorial, từ Fetch some data đến Use a button to toggle data",
        "Tutorial dựng app với dữ liệu Uber NYC, có caching, histogram, bản đồ và slider."),
     fr("Streamlit docs: Create a multipage app", ST + "get-started/tutorials/create-a-multipage-app", "Mục Create multiple pages và Create the entrypoint file",
        "Trang dùng st.navigation với st.Page trong tệp đầu vào streamlit_app.py.")],
    [("Streamlit docs: Create an app", ST + "get-started/tutorials/create-an-app", "Làm lại toàn bộ tutorial rồi đổi bộ dữ liệu sang notebook của K3"),
     ("Streamlit docs: Advanced concepts", ST + "get-started/fundamentals/advanced-concepts", "Làm lại ví dụ counter với session_state")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Trong Streamlit, biến dem = 0 khai báo ở đầu script rồi tăng khi bấm nút; vì sao dem không bao giờ vượt quá 1 và sửa thế nào? (b) Hàm đọc CSV 200 MB nên bọc bằng st.cache_data hay st.cache_resource, còn kết nối cơ sở dữ liệu thì sao? (c) Vì sao Streamlit hợp với demo hackathon hơn FastAPI kèm HTML tự viết, và khi nào vẫn cần FastAPI?",
       "Mỗi tương tác chạy lại script từ đầu. cache_data cho giá trị có thể sao chép, cache_resource cho đối tượng dùng chung.",
       "(a) Mỗi lần bấm nút script chạy lại từ đầu và dem được gán lại 0; dùng st.session_state để giữ giá trị giữa các lần chạy. (b) CSV: cache_data vì kết quả là dữ liệu sao chép được; kết nối: cache_resource vì là tài nguyên dùng chung không nên sao chép. (c) Streamlit dựng giao diện bằng vài dòng Python, hợp để trình bày nhanh; vẫn cần FastAPI khi có client khác gọi (app di động, trang web riêng), cần xác thực token hay cần API cho máy gọi.",
       "(a) đúng cơ chế chạy lại và session_state (4 điểm). (b) đúng hai loại cache (3 điểm). (c) có hai vế (3 điểm)."),
    ex("van_dung", "code",
       "Viết app Streamlit bảng điểm: tạo DataFrame mẫu bằng hàm có st.cache_data, một selectbox chọn môn, một slider ngưỡng điểm, hiển thị số sinh viên đạt bằng st.metric và bảng lọc bằng st.dataframe, một nút Thêm lượt xem tăng bộ đếm trong session_state. Kiểm bằng streamlit.testing.v1.AppTest (chạy không cần trình duyệt): đổi slider thì metric đổi; bấm nút hai lần thì bộ đếm bằng 2.",
       "AppTest.from_string(ma_nguon).run(); at.slider[0].set_value(x).run(); at.button[0].click().run(); at.metric[0].value; at.session_state[\"khoa\"].",
       "Bước 1: viết mã app thành chuỗi APP. Bước 2: hàm tai_du_lieu có cache_data trả DataFrame 6 dòng. Bước 3: selectbox môn, slider ngưỡng, lọc, metric, dataframe, nút với session_state. Bước 4: AppTest: run, kiểm metric; set slider; click nút hai lần.",
       "App có cache_data, widget, metric, dataframe (4 điểm). session_state giữ bộ đếm (2 điểm). Kiểm bằng AppTest hai hành vi (4 điểm).",
       r'''from streamlit.testing.v1 import AppTest

APP = """
import pandas as pd
import streamlit as st

@st.cache_data
def tai_du_lieu():
    return pd.DataFrame({
        "ten": ["An", "Bình", "Chi", "Dũng", "Em", "Giang"],
        "mon": ["GT1", "GT1", "GT1", "VL1", "VL1", "VL1"],
        "diem": [8.5, 6.0, 4.5, 9.0, 7.0, 5.5]})

st.title("Bảng điểm")
df = tai_du_lieu()
mon = st.selectbox("Môn", sorted(df["mon"].unique()))
nguong = st.slider("Điểm tối thiểu", 0.0, 10.0, 5.0, 0.5)
loc = df[(df["mon"] == mon) & (df["diem"] >= nguong)]
st.metric("Số sinh viên đạt", len(loc))
st.dataframe(loc)
if "luot_xem" not in st.session_state:
    st.session_state["luot_xem"] = 0
if st.button("Thêm lượt xem"):
    st.session_state["luot_xem"] += 1
st.caption(f"Lượt xem: {st.session_state['luot_xem']}")
"""

if __name__ == "__main__":
    at = AppTest.from_string(APP).run()
    assert not at.exception
    assert at.selectbox[0].value == "GT1" and at.metric[0].value == "2"
    at.slider[0].set_value(8.0).run()
    assert at.metric[0].value == "1"
    at.selectbox[0].select("VL1").run()
    assert at.metric[0].value == "1" and at.dataframe[0].value.iloc[0]["ten"] == "Dũng"
    at.button[0].click().run(); at.button[0].click().run()
    assert at.session_state["luot_xem"] == 2 and "Lượt xem: 2" in at.caption[0].value
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết app nhiều trang bằng st.navigation và st.Page với hai trang là hai hàm Python: Tổng quan (hiện tổng số bài nộp từ session_state) và Nộp bài (form có text_input tiêu đề và number_input điểm, nút Nộp thêm vào list trong session_state; tiêu đề rỗng thì st.error). Kiểm bằng AppTest: trang Nộp bài chạy khi switch_page; nộp hợp lệ tăng list; tiêu đề rỗng hiện error.",
       "AppTest.from_string với mã gọi st.navigation([...]).run(). Chuyển trang trong AppTest bằng at.switch_page(đường dẫn) hoặc bằng cách khởi tạo trang mặc định; nếu switch_page không nhận hàm, viết mỗi trang ra tệp tạm và dùng AppTest.from_file.",
       "Bước 1: ghi hai tệp trang và một tệp đầu vào vào thư mục tạm. Bước 2: tệp đầu vào tạo st.navigation với default là trang Nộp bài để AppTest chạy thẳng trang đó. Bước 3: trong trang Nộp bài, form với text_input, number_input, nút; kiểm rỗng. Bước 4: AppTest.from_file(tệp đầu vào): nộp hợp lệ, kiểm session_state; nộp rỗng, kiểm at.error.",
       "Cấu trúc st.navigation với st.Page (3 điểm). Form với kiểm rỗng (3 điểm). AppTest kiểm hai hành vi qua session_state (4 điểm).",
       r'''import tempfile
from pathlib import Path
from streamlit.testing.v1 import AppTest

TONG_QUAN = """
import streamlit as st
st.title("Tổng quan")
st.metric("Số bài nộp", len(st.session_state.get("bai_nop", [])))
"""
NOP_BAI = """
import streamlit as st
st.title("Nộp bài")
st.session_state.setdefault("bai_nop", [])
tieu_de = st.text_input("Tiêu đề")
diem = st.number_input("Điểm tự đánh giá", 0.0, 10.0, 7.0)
if st.button("Nộp"):
    if not tieu_de.strip():
        st.error("Tiêu đề không được rỗng")
    else:
        st.session_state["bai_nop"].append({"tieu_de": tieu_de.strip(), "diem": diem})
        st.success("Đã nộp")
st.write(f"Đã có {len(st.session_state['bai_nop'])} bài")
"""
DAU_VAO = """
import streamlit as st
trang = st.navigation([st.Page("tong_quan.py", title="Tổng quan"), st.Page("nop_bai.py", title="Nộp bài", default=True)])
trang.run()
"""

if __name__ == "__main__":
    tm = Path(tempfile.mkdtemp())
    (tm / "tong_quan.py").write_text(TONG_QUAN, encoding="utf-8")
    (tm / "nop_bai.py").write_text(NOP_BAI, encoding="utf-8")
    (tm / "streamlit_app.py").write_text(DAU_VAO, encoding="utf-8")
    at = AppTest.from_file(str(tm / "streamlit_app.py")).run()
    assert not at.exception and at.title[0].value == "Nộp bài"
    at.button[0].click().run()
    assert at.error and "rỗng" in at.error[0].value and at.session_state["bai_nop"] == []
    at.text_input[0].input("Bản demo 1").run()
    at.number_input[0].set_value(8.5).run()
    at.button[0].click().run()
    assert at.session_state["bai_nop"] == [{"tieu_de": "Bản demo 1", "diem": 8.5}] and at.success
    print("OK")
'''),
    ],
    ["Điều gì xảy ra với biến thường khi người dùng bấm một nút?",
     "Khi nào dùng cache_data, khi nào cache_resource?",
     "st.Page nhận gì làm nội dung trang?"]),

lesson("K4", 20, "Triển khai lên Streamlit Community Cloud và sản phẩm K4", 5,
    "Đưa app Streamlit lên Streamlit Community Cloud từ repo GitHub với requirements.txt và secrets, kiểm tra app chạy từ link công khai, hoàn thành sản phẩm K4.",
    ["Community Cloud miễn phí, triển khai từ repo GitHub",
     "requirements.txt liệt kê đúng thư viện app dùng",
     "Secrets đặt trong giao diện, không commit secrets.toml",
     "Đường dẫn tệp tính từ gốc repo khi chạy trên cloud",
     "Kiểm app từ link công khai trên máy khác và điện thoại"],
    src("Prep and deploy your app on Community Cloud", ST_P, ST + "deploy/streamlit-community-cloud/deploy-your-app",
        "Toàn bộ trang và bốn trang con: File organization, App dependencies, Secrets management, Deploy!. Đọc trước trang Streamlit Community Cloud (link ở phần đọc mở rộng) để biết giới hạn.",
        OPENED + ": trang đọc được toàn bộ. Dịch vụ miễn phí theo trang nguồn; cần tài khoản Streamlit Community Cloud miễn phí và repo GitHub (K2 đã có). Phần triển khai FastAPI riêng không bắt buộc trong K4; nếu cần API công khai xem R6 về container.",
        requires_account=True),
    [fr("Streamlit docs: Streamlit Community Cloud", ST + "deploy/streamlit-community-cloud", "Mục Get started và Status and limitations",
        "Trang tổng quan ghi dịch vụ miễn phí và kết nối với repo GitHub công khai hoặc riêng tư; mục giới hạn cho biết tài nguyên được cấp."),
     fr("FastAPI: Deployments Concepts", "https://fastapi.tiangolo.com/deployment/concepts/", "Mục Security - HTTPS, Restarts, Replication",
        "Những khái niệm cần biết nếu sau này triển khai API riêng thay vì chỉ Streamlit.")],
    [("Streamlit docs: Prep and deploy your app on Community Cloud", ST + "deploy/streamlit-community-cloud/deploy-your-app", "Làm theo bốn trang con để đưa app của bài 19 lên; nguồn không có bài tập, kết quả là link công khai")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Trước khi bấm Deploy, kiểm danh sách sau và giải thích từng mục: (a) tệp đầu vào ở đâu và Community Cloud chạy lệnh gì; (b) vì sao thiếu requirements.txt thì app lỗi ImportError dù máy mình chạy được; (c) khoá API đặt ở đâu và vì sao không được commit .streamlit/secrets.toml; (d) đọc tệp dữ liệu bằng đường dẫn tương đối thì tính từ đâu; (e) app vào trạng thái ngủ khi nào theo mục Status and limitations.",
       "Mỗi mục tương ứng một trang con của nguồn. Với (e), đọc đúng con số trên trang nguồn ngày bạn đọc; nếu không thấy thì ghi không tìm thấy.",
       "(a) Tệp đầu vào do bạn chọn khi tạo app, Community Cloud chạy streamlit run tệp đó từ gốc repo. (b) Môi trường cloud là máy mới, chỉ cài thư viện liệt kê trong requirements.txt (hoặc tệp phụ thuộc khác); máy mình có sẵn nên không lỗi. (c) Trong mục Secrets của giao diện quản lý app, đọc bằng st.secrets; secrets.toml commit lên repo là lộ khoá cho mọi người thấy repo. (d) Từ gốc repo, theo trang File organization. (e) Trang nguồn mô tả app công khai không có người dùng trong một khoảng thời gian sẽ được đưa vào trạng thái ngủ và khởi động lại khi có người mở; con số cụ thể lấy từ trang vào ngày đọc.",
       "Mỗi mục 2 điểm; (c) phải nêu rủi ro lộ khoá; (e) chấp nhận ghi không tìm thấy nếu trang không nêu số."),
    ex("van_dung", "code",
       "Viết script kiem_tra_repo(thu_muc) kiểm tra một repo trước khi triển khai: có streamlit_app.py ở gốc; có requirements.txt chứa dòng streamlit; không có .streamlit/secrets.toml được theo dõi (kiểm bằng sự tồn tại tệp và .gitignore có dòng loại trừ nó); mọi tệp .py không chứa chuỗi giống khoá (sk-, AIza, ghp_); mọi đường dẫn mở tệp trong mã dùng đường dẫn tương đối không bắt đầu bằng / hay C:. Trả về list lỗi; test với một repo tạm tốt và một repo tạm có ba lỗi.",
       "Tạo repo tạm bằng tempfile và ghi tệp. Tìm chuỗi khoá bằng re.search. Tìm đường dẫn tuyệt đối trong lời gọi open( hoặc read_csv( bằng regex đơn giản.",
       "Bước 1: hàm nhận Path, gom lỗi vào list. Bước 2: năm kiểm tra theo đề. Bước 3: repo tốt: streamlit_app.py đọc data/diem.csv, requirements có streamlit và pandas, .gitignore có secrets.toml. Bước 4: repo xấu: thiếu requirements, có secrets.toml không bị ignore, mã có 'AIza...' và open('/home/an/du_lieu.csv'). Bước 5: assert số lỗi.",
       "Năm kiểm tra đủ (5 điểm). Repo tốt không lỗi (2 điểm). Repo xấu bắt đúng ba lỗi trở lên (3 điểm).",
       r'''import re
import tempfile
from pathlib import Path

MAU_KHOA = re.compile(r"(sk-[A-Za-z0-9]{10,}|AIza[0-9A-Za-z_-]{20,}|ghp_[0-9A-Za-z]{20,})")
MAU_DUONG_DAN = re.compile(r"""(open|read_csv|read_excel|Path)\(\s*['"](/|[A-Za-z]:\\)""")


def kiem_tra_repo(thu_muc):
    thu_muc = Path(thu_muc)
    loi = []
    if not (thu_muc / "streamlit_app.py").exists():
        loi.append("thiếu streamlit_app.py ở gốc")
    req = thu_muc / "requirements.txt"
    if not req.exists() or not any(d.strip().lower().startswith("streamlit") for d in req.read_text(encoding="utf-8").splitlines()):
        loi.append("requirements.txt thiếu hoặc không có streamlit")
    secrets = thu_muc / ".streamlit" / "secrets.toml"
    gi = thu_muc / ".gitignore"
    bi_bo_qua = gi.exists() and any(d.strip() in (".streamlit/secrets.toml", "secrets.toml", ".streamlit/") for d in gi.read_text(encoding="utf-8").splitlines())
    if secrets.exists() and not bi_bo_qua:
        loi.append(".streamlit/secrets.toml có trong repo mà không bị .gitignore loại trừ")
    for py in thu_muc.rglob("*.py"):
        ma = py.read_text(encoding="utf-8")
        if MAU_KHOA.search(ma):
            loi.append(f"{py.name}: có chuỗi giống khoá API")
        if MAU_DUONG_DAN.search(ma):
            loi.append(f"{py.name}: mở tệp bằng đường dẫn tuyệt đối")
    return loi


def tao_repo(tot):
    tm = Path(tempfile.mkdtemp())
    (tm / "streamlit_app.py").write_text(
        'import pandas as pd\nimport streamlit as st\ndf = pd.read_csv("data/diem.csv")\nst.dataframe(df)\n' if tot else
        'import streamlit as st\nKHOA = "AIzaSyD-vi-du-khong-that-0123456789abc"\nf = open("/home/an/du_lieu.csv")\n', encoding="utf-8")
    if tot:
        (tm / "requirements.txt").write_text("streamlit>=1.40\npandas\n", encoding="utf-8")
        (tm / ".gitignore").write_text(".streamlit/secrets.toml\n", encoding="utf-8")
    (tm / ".streamlit").mkdir()
    (tm / ".streamlit" / "secrets.toml").write_text('khoa = "x"\n', encoding="utf-8")
    return tm


if __name__ == "__main__":
    assert kiem_tra_repo(tao_repo(True)) == []
    loi = kiem_tra_repo(tao_repo(False))
    assert len(loi) >= 3 and any("requirements" in l for l in loi) and any("secrets" in l for l in loi) and any("khoá" in l for l in loi) and any("tuyệt đối" in l for l in loi), loi
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Sản phẩm K4: hoàn thiện web app có link công khai. Viết bản kế hoạch một trang gồm: (1) app làm gì trong một câu và người dùng là ai; (2) sơ đồ các trang Streamlit và dữ liệu mỗi trang dùng; (3) nếu có API FastAPI riêng thì liệt kê endpoint với phương thức, mã trạng thái, và lý do cần API thay vì chỉ Streamlit; (4) danh sách kiểm trước khi deploy lấy từ bài tập 2; (5) ba ca thử thủ công bạn sẽ làm trên điện thoại sau khi có link; (6) link công khai và commit tương ứng trên repo.",
       "Nếu app không cần máy khác gọi thì không cần FastAPI riêng; ghi rõ lý do bỏ qua cũng được điểm. Ca thử trên điện thoại chú ý bảng rộng và slider.",
       "Mẫu: (1) App xem bảng điểm và nộp bài của đội, cho thành viên và mentor. (2) Tổng quan (DataFrame điểm từ CSV trong repo), Nộp bài (session_state), Bảng xếp hạng (tính từ bài nộp). (3) Không có API riêng vì chỉ có một giao diện; sẽ thêm ở K5 khi cần phục vụ mô hình. (4) Danh sách năm mục. (5) Mở trang trên điện thoại ở mạng di động; kéo slider; nộp bài với tiêu đề rỗng. (6) Link dạng https://<tên>.streamlit.app và mã commit.",
       "Đủ sáu mục (3 điểm). Sơ đồ trang và dữ liệu rõ (2 điểm). Quyết định có hay không API được giải thích (2 điểm). Link công khai mở được (3 điểm).")
    ],
    ["Community Cloud lấy mã từ đâu và cài thư viện theo tệp nào?",
     "Vì sao khoá API không được nằm trong repo?",
     "Sau khi deploy, cần kiểm những gì trên một máy khác?"]),
]
