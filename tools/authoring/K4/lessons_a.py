from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026 (bản lưu cùng ngày)"
FA = "https://fastapi.tiangolo.com/tutorial/"
FA_P = "FastAPI, Tutorial - User Guide (tài liệu chính thức)"
MIT102 = "https://web.mit.edu/6.102/www/sp25/classes/"
MIT102_P = "MIT 6.102 Software Construction (Spring 2025), bài đọc công khai, giấy phép CC BY-SA 4.0"
MDN_P = "MDN Web Docs (Mozilla)"


def fa(slug, title, part, note=""):
    return src(f"FastAPI Tutorial: {title}", FA_P, FA + slug + "/", part,
               f"{OPENED}: trang đọc được toàn bộ, mã ví dụ chạy được với FastAPI 0.170. " + note)


# Khung thử chung cho lời giải: tạo app, gọi bằng TestClient, kiểm bằng assert, in OK ở cuối.
LESSONS = [
lesson("K4", 1, "Đặc tả hàm và đặc tả API: tiền điều kiện, hậu điều kiện", 3,
    "Viết được đặc tả cho một hàm hoặc một endpoint gồm tiền điều kiện, hậu điều kiện và các trường hợp lỗi, rồi kiểm hàm theo đúng đặc tả đó.",
    ["Phân biệt tiền điều kiện và hậu điều kiện",
     "Đặc tả nói về đầu vào, đầu ra, không nói cách cài",
     "Đặc tả mạnh hơn: đòi hỏi ít hơn, hứa nhiều hơn",
     "Tránh trả về null, nói rõ trường hợp rỗng",
     "Ngoại lệ là một phần của đặc tả"],
    src("Reading 4: Specifications", MIT102_P, MIT102 + "04-specifications/",
        "Toàn bộ bài đọc: từ Behavioral equivalence đến Modules. Ví dụ viết bằng TypeScript; khi làm bài tập chuyển sang Python với docstring.",
        OPENED + ": trang công khai, không cần tài khoản, có các câu hỏi tự kiểm xen giữa bài đọc. Mã ví dụ viết bằng TypeScript, không phải Python."),
    [fr("Python Docs: PEP 257 Docstring Conventions", "https://peps.python.org/pep-0257/",
        "Mục What is a Docstring? và Multi-line Docstrings",
        "Quy ước đặt đặc tả của hàm Python vào docstring, để sang bài FastAPI docstring hiện luôn trên trang /docs.")],
    [("Reading 4: Specifications", MIT102 + "04-specifications/", "Các ô reading exercises xen trong bài; nguồn chấm ngay trên trang, không công bố đáp án riêng")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho hai đặc tả của hàm tim_vi_tri(ds, x) trả về chỉ số của x trong list ds. Đặc tả A: yêu cầu ds đã sắp tăng và x có mặt trong ds; trả về một chỉ số i sao cho ds[i] == x. Đặc tả B: không yêu cầu gì về ds; nếu x có mặt thì trả về chỉ số nhỏ nhất i sao cho ds[i] == x, nếu không thì trả về -1. (a) Đặc tả nào mạnh hơn, vì sao? (b) Một hàm cài theo tìm kiếm nhị phân thoả đặc tả nào? (c) Chương trình đang gọi hàm theo đặc tả A, nếu thay bằng hàm thoả đặc tả B thì có an toàn không?",
       "Mạnh hơn nghĩa là tiền điều kiện yếu hơn hoặc bằng và hậu điều kiện mạnh hơn hoặc bằng. Tìm kiếm nhị phân cần gì ở dữ liệu?",
       "Bước 1: B đòi hỏi ít hơn A (không cần ds sắp xếp, không cần x có mặt) và hứa nhiều hơn A (chỉ số nhỏ nhất, có cả trường hợp không tìm thấy), nên B mạnh hơn. Bước 2: tìm kiếm nhị phân chỉ đúng khi ds đã sắp, nên chỉ thoả A; với ds chưa sắp nó có thể trả sai, vi phạm B. Bước 3: thay hàm thoả A bằng hàm thoả B là an toàn, vì mọi lời gọi hợp lệ theo A cũng hợp lệ theo B và kết quả B trả về vẫn thoả hậu điều kiện A. Chiều ngược lại thì không an toàn.",
       "Nêu đúng B mạnh hơn kèm hai lý do (4 điểm). Nhị phân chỉ thoả A và giải thích (3 điểm). Kết luận đúng về việc thay thế và chiều ngược lại (3 điểm)."),
    ex("van_dung", "code",
       "Viết hàm chia_nhom(ten, kich_thuoc) chia list tên thành các nhóm liên tiếp có kich_thuoc người, nhóm cuối có thể ít hơn. Viết đặc tả trong docstring theo ba phần: yêu cầu (tiền điều kiện), hiệu ứng (hậu điều kiện), ném lỗi gì khi nào. Quy định: kich_thuoc phải là số nguyên dương, nếu không thì ném ValueError; list rỗng cho kết quả là list rỗng; không được sửa list đầu vào. Viết ít nhất 5 ca thử bám theo từng mệnh đề của đặc tả.",
       "Mỗi câu trong đặc tả nên có ít nhất một ca thử: trường hợp rỗng, kich_thuoc bằng 1, kich_thuoc lớn hơn độ dài, chia hết, không chia hết, và ca ném lỗi.",
       "Bước 1: docstring ghi rõ: yêu cầu kich_thuoc là int dương; hiệu ứng: trả về list các list, ghép lại theo thứ tự thì bằng ten, mọi nhóm trừ nhóm cuối có đúng kich_thuoc phần tử; ném ValueError nếu kich_thuoc không phải int dương. Bước 2: cài bằng lát cắt ten[i:i+k] để không sửa đầu vào. Bước 3: ca thử bao phủ: rỗng, k=1, k lớn hơn len, chia hết, dư, và k=0 hoặc k=-2 ném lỗi. Bước 4: kiểm thêm đầu vào không bị sửa bằng cách so với bản sao.",
       "Docstring có đủ ba phần và đúng với mã (3 điểm). Hàm đúng và không sửa đầu vào (3 điểm). Từ 5 ca thử, mỗi ca gắn với một mệnh đề đặc tả, có ca ném lỗi (4 điểm).",
       r'''def chia_nhom(ten, kich_thuoc):
    """Chia danh sách tên thành các nhóm liên tiếp.

    Yêu cầu: kich_thuoc là số nguyên dương.
    Hiệu ứng: trả về list các list; nối các nhóm theo thứ tự thì được lại ten;
              mọi nhóm trừ nhóm cuối có đúng kich_thuoc phần tử; ten không bị sửa.
    Ném: ValueError nếu kich_thuoc không phải số nguyên dương.
    """
    if not isinstance(kich_thuoc, int) or isinstance(kich_thuoc, bool) or kich_thuoc <= 0:
        raise ValueError("kich_thuoc phải là số nguyên dương")
    return [ten[i:i + kich_thuoc] for i in range(0, len(ten), kich_thuoc)]


if __name__ == "__main__":
    assert chia_nhom([], 3) == []
    assert chia_nhom(["An"], 1) == [["An"]]
    assert chia_nhom(["An", "Bình"], 5) == [["An", "Bình"]]
    assert chia_nhom(["a", "b", "c", "d"], 2) == [["a", "b"], ["c", "d"]]
    assert chia_nhom(["a", "b", "c", "d", "e"], 2) == [["a", "b"], ["c", "d"], ["e"]]
    goc = ["x", "y", "z"]; ban_sao = list(goc)
    chia_nhom(goc, 2)
    assert goc == ban_sao, "không được sửa đầu vào"
    for xau in (0, -2, 2.5, "3", True):
        try:
            chia_nhom(["a"], xau)
        except ValueError:
            pass
        else:
            raise AssertionError(f"phải ném ValueError với {xau!r}")
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết đặc tả cho endpoint GET /doi/{ma_doi} của một API quản lý đội thi hackathon, theo mẫu của bài đọc nhưng dành cho HTTP: đầu vào (tham số đường dẫn, kiểu, ràng buộc), đầu ra khi thành công (mã trạng thái, các trường trong JSON), các trường hợp lỗi (mã trạng thái và khi nào). Sau đó chỉ ra một chi tiết cài đặt mà đặc tả không được nhắc tới, và giải thích vì sao.",
       "Trong HTTP, mã trạng thái 404 và 422 đóng vai trò như ngoại lệ trong đặc tả hàm. Chi tiết cài đặt là thứ có thể đổi mà người gọi không cần biết.",
       "Mẫu trả lời: đầu vào: ma_doi là chuỗi 4 đến 12 ký tự chữ và số; đầu ra 200 với JSON gồm ma_doi, ten, thanh_vien (list tên, có thể rỗng), diem (số nguyên không âm); lỗi: 404 khi không có đội, 422 khi ma_doi sai định dạng. Chi tiết không nhắc: dữ liệu lưu ở SQLite hay dict trong bộ nhớ, tên bảng, cách sắp thanh_vien trong bộ nhớ. Lý do: người gọi chỉ dựa vào hợp đồng; giấu cài đặt cho phép đổi cơ sở dữ liệu ở bài 15 mà client không phải sửa.",
       "Đủ ba phần, có kiểu và ràng buộc cho tham số (4 điểm). Trường hợp rỗng của thanh_vien được nói rõ (2 điểm). Nêu đúng một chi tiết cài đặt và lý do giấu (4 điểm)."),
    ],
    ["Đặc tả mạnh hơn thì đòi hỏi gì ở tiền điều kiện và hậu điều kiện?",
     "Vì sao bài đọc khuyên tránh trả về null và phải nói rõ trường hợp rỗng?",
     "Trong HTTP, thứ gì đóng vai trò của ngoại lệ trong đặc tả hàm?"],
    prereq=[]),

lesson("K4", 2, "HTTP: phương thức, mã trạng thái, thông điệp", 3,
    "Đọc được một trao đổi HTTP (request và response), chọn đúng phương thức và mã trạng thái cho từng thao tác của một API.",
    ["Cấu trúc request: dòng đầu, header, body",
     "Phân biệt phương thức safe và idempotent",
     "Năm lớp mã trạng thái và các mã hay dùng",
     "Chọn GET, POST, PUT, PATCH, DELETE theo nghĩa của thao tác",
     "Dùng curl hoặc httpx để gửi request từ dòng lệnh"],
    src("Overview of HTTP", MDN_P, "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview",
        "Toàn bộ trang: Components of HTTP-based systems, Basic aspects of HTTP, HTTP flow, HTTP Messages.",
        OPENED + ": trang đọc được toàn bộ, không cần tài khoản. MDN là tài liệu web do Mozilla duy trì; MIT 6.102 Reading 18 có nói về mạng nhưng bằng TypeScript và sâu về message-passing nên để ở phần đọc mở rộng."),
    [fr("MDN: HTTP request methods", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods",
        "Bảng đầu trang đánh dấu phương thức nào safe, idempotent, cacheable",
        "Bảng này là căn cứ để chọn phương thức cho từng endpoint ở các bài sau."),
     fr("MDN: HTTP response status codes", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status",
        "Năm lớp mã trạng thái; đọc kỹ 200, 201, 204, 400, 401, 403, 404, 422, 429, 500, 503",
        "Danh sách đầy đủ để tra khi FastAPI trả về một mã lạ.")],
    [("MDN: Overview of HTTP", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview", "Trang không có bài tập; tự làm theo mục Bài tập tự soạn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Một API quản lý sách của câu lạc bộ có các thao tác: (1) xem danh sách sách; (2) thêm một cuốn mới; (3) sửa riêng số lượng của một cuốn; (4) thay toàn bộ thông tin một cuốn; (5) xoá một cuốn; (6) kiểm tra một cuốn có tồn tại không mà không cần tải nội dung. Với mỗi thao tác, chọn phương thức HTTP, cho biết nó safe không, idempotent không, và mã trạng thái nên trả khi thành công.",
       "Idempotent: gửi lặp nhiều lần cho cùng kết quả trên máy chủ như gửi một lần. Thêm mới lặp lại thì tạo thêm bản ghi, còn xoá lặp lại thì sao?",
       "(1) GET, safe, idempotent, 200. (2) POST, không safe, không idempotent, 201 Created. (3) PATCH, không safe, nói chung không idempotent, 200. (4) PUT, không safe, idempotent, 200 hoặc 204. (5) DELETE, không safe, idempotent (xoá lần hai không đổi thêm gì trên máy chủ, dù mã trả về có thể là 404), 204 hoặc 200. (6) HEAD, safe, idempotent, 200 không kèm body.",
       "Đúng phương thức cho 6 thao tác (3 điểm). Đúng safe và idempotent, có giải thích cho DELETE và POST (4 điểm). Mã trạng thái hợp lý, có 201 cho tạo mới (3 điểm)."),
    ex("van_dung", "code",
       "Viết hàm phan_tich_request(van_ban) nhận một request HTTP thô dạng chuỗi (dòng đầu, các header, một dòng trống, rồi body) và trả về dict gồm method, path, version, headers (dict, tên header viết thường) và body (chuỗi, có thể rỗng). Thử với một request GET không body và một request POST có header Content-Type và body JSON.",
       "Tách phần đầu và body tại chuỗi hai lần xuống dòng đầu tiên. Dòng đầu có đúng ba phần cách nhau bởi dấu cách.",
       "Bước 1: dùng partition với dấu phân cách dòng trống để tách đầu và body. Bước 2: dòng đầu split thành method, path, version. Bước 3: các dòng còn lại partition theo dấu hai chấm, strip hai bên, tên header lower. Bước 4: thử với request GET (body rỗng) và POST (body là JSON, Content-Length khớp độ dài body).",
       "Tách đúng dòng đầu (3 điểm). Header về dict, tên viết thường, giữ nguyên giá trị (3 điểm). Body đúng kể cả khi rỗng và khi có dấu hai chấm bên trong (2 điểm). Có hai ca thử theo đề (2 điểm).",
       r'''def phan_tich_request(van_ban):
    """Phân tích một request HTTP thô. Dòng ngắt là \n hoặc \r\n."""
    van_ban = van_ban.replace("\r\n", "\n")
    dau, _, body = van_ban.partition("\n\n")
    dong = dau.split("\n")
    method, path, version = dong[0].split(" ")
    headers = {}
    for h in dong[1:]:
        if not h.strip():
            continue
        ten, _, gia_tri = h.partition(":")
        headers[ten.strip().lower()] = gia_tri.strip()
    return {"method": method, "path": path, "version": version, "headers": headers, "body": body}


if __name__ == "__main__":
    get = "GET /sach?trang=2 HTTP/1.1\r\nHost: clb.example\r\nAccept: application/json\r\n\r\n"
    r = phan_tich_request(get)
    assert r["method"] == "GET" and r["path"] == "/sach?trang=2" and r["version"] == "HTTP/1.1"
    assert r["headers"] == {"host": "clb.example", "accept": "application/json"} and r["body"] == ""

    body = '{"ten": "Giải tích 1", "ghi_chu": "mượn: 2 tuần"}'
    post = ("POST /sach HTTP/1.1\nHost: clb.example\nContent-Type: application/json\n"
            f"Content-Length: {len(body.encode())}\n\n{body}")
    r = phan_tich_request(post)
    assert r["method"] == "POST" and r["headers"]["content-type"] == "application/json"
    assert r["body"] == body and int(r["headers"]["content-length"]) == len(body.encode())
    print("OK")
'''),
    ex("mo_rong", "code",
       "Dùng thư viện httpx (cài bằng pip install httpx) với MockTransport để dựng một máy chủ giả trả về: 200 kèm JSON cho GET /sach, 201 cho POST /sach, 404 cho mọi đường dẫn khác. Viết hàm goi(client, method, path) trả về (mã trạng thái, JSON hoặc None) và thử đủ ba trường hợp. Mục đích: quen cách đọc status_code, headers và json() của một response trước khi sang FastAPI.",
       "httpx.MockTransport nhận một hàm handler(request) trả về httpx.Response. Client tạo bằng httpx.Client(transport=..., base_url=...).",
       "Bước 1: viết handler đọc request.method và request.url.path, trả Response(200, json=...) hoặc Response(201, json=...) hoặc Response(404, json={'detail': 'không có'}). Bước 2: tạo Client với transport đó. Bước 3: goi() gọi client.request và trả về cặp. Bước 4: assert mã và nội dung từng trường hợp, kiểm thêm header content-type của response JSON.",
       "Dựng được transport giả có ba nhánh (4 điểm). Hàm goi trả đúng cặp (3 điểm). Ba ca thử và kiểm content-type (3 điểm).",
       r'''import httpx

SACH = [{"id": 1, "ten": "Giải tích 1"}, {"id": 2, "ten": "Đại số tuyến tính"}]


def may_chu_gia(request):
    if request.method == "GET" and request.url.path == "/sach":
        return httpx.Response(200, json=SACH)
    if request.method == "POST" and request.url.path == "/sach":
        return httpx.Response(201, json={"id": 3, "ten": "Vật lý 1"})
    return httpx.Response(404, json={"detail": "không có"})


def goi(client, method, path):
    r = client.request(method, path)
    try:
        return r.status_code, r.json()
    except ValueError:
        return r.status_code, None


if __name__ == "__main__":
    client = httpx.Client(transport=httpx.MockTransport(may_chu_gia), base_url="http://thu.local")
    ma, du_lieu = goi(client, "GET", "/sach")
    assert ma == 200 and len(du_lieu) == 2 and du_lieu[0]["ten"] == "Giải tích 1"
    assert goi(client, "POST", "/sach") == (201, {"id": 3, "ten": "Vật lý 1"})
    assert goi(client, "GET", "/khong-co") == (404, {"detail": "không có"})
    assert client.get("/sach").headers["content-type"].startswith("application/json")
    print("OK")
'''),
    ],
    ["Một request HTTP gồm những phần nào, phần nào có thể rỗng?",
     "Vì sao DELETE được coi là idempotent dù lần gọi thứ hai có thể trả 404?",
     "Khác nhau giữa 401 và 403 là gì?"]),

lesson("K4", 3, "FastAPI: First Steps", 3,
    "Chạy được một ứng dụng FastAPI nhỏ bằng lệnh fastapi dev, mở được trang tài liệu tự sinh và giải thích từng dòng của chương trình đầu tiên.",
    ["Cài fastapi và chạy bằng lệnh fastapi dev",
     "Path operation gồm path, operation và hàm xử lý",
     "Trang /docs và /redoc sinh từ OpenAPI ở /openapi.json",
     "Hàm trả về dict, list, kiểu cơ bản đều thành JSON",
     "Dùng TestClient để gọi app không cần bật máy chủ"],
    fa("first-steps", "First Steps",
       "Toàn bộ trang: từ Check it đến Recap. Hai mục về pyproject.toml và tuỳ chọn --entrypoint đọc lướt.",
       "Trang hướng dẫn chạy bằng lệnh fastapi dev; cài fastapi bằng pip install \"fastapi[standard]\" cũng đủ."),
    [fr("FastAPI Tutorial: Testing", FA + "testing/", "Mục Using TestClient",
        "Mọi lời giải của module này kiểm bằng TestClient nên cần biết sớm; bài 17 học kỹ hơn."),
     fr("FastAPI: Deployments Concepts", FA.replace("tutorial/", "deployment/") + "concepts/",
        "Mục Program and Process và Running on Startup",
        "Hiểu máy chủ dev khác máy chủ thật ở đâu trước khi tới bài triển khai.")],
    [("FastAPI Tutorial: First Steps", FA + "first-steps/", "Trang không có bài tập riêng; làm lại ví dụ rồi mở /docs, /redoc, /openapi.json")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Giải thích từng dòng trong chương trình FastAPI nhỏ nhất (import, tạo app, decorator, hàm, return). Sau đó trả lời: (a) muốn thêm endpoint GET /xin-chao/ten trả về lời chào thì sửa ở đâu; (b) đổi tên biến app thành ung_dung thì lệnh chạy có cần đổi không; (c) /docs và /redoc lấy dữ liệu từ đâu.",
       "Decorator gắn một đường dẫn và một phương thức với hàm ngay bên dưới. Lệnh fastapi dev tìm biến tên app.",
       "Import lớp FastAPI; app = FastAPI() tạo ứng dụng; @app.get(\"/\") khai báo path operation GET cho đường dẫn gốc; hàm bên dưới chạy khi có request; giá trị trả về được chuyển thành JSON. (a) Thêm một hàm mới với @app.get(\"/xin-chao/ten\"). (b) fastapi dev tự tìm biến app; đổi tên thì phải chỉ rõ bằng --entrypoint hoặc đặt lại tên theo hướng dẫn trong trang. (c) Cả hai đọc tài liệu OpenAPI tại /openapi.json do FastAPI sinh từ các path operation.",
       "Giải thích đúng 5 thành phần (5 điểm). Ba câu hỏi phụ đúng (5 điểm)."),
    ex("van_dung", "code",
       "Viết ứng dụng FastAPI có ba endpoint: GET / trả về {\"ten_app\": \"bang-diem\", \"phien_ban\": \"0.1\"}; GET /mon-hoc trả về list ba môn (mỗi môn là dict có ma và ten); GET /suc-khoe trả về {\"ok\": true}. Dùng TestClient kiểm cả ba, và kiểm rằng /openapi.json liệt kê đủ ba đường dẫn.",
       "TestClient(app).get(path) trả về response có status_code và json(). Tài liệu OpenAPI là JSON có khoá paths.",
       "Bước 1: tạo app và ba hàm với decorator get. Bước 2: tạo TestClient. Bước 3: assert mã 200 và nội dung từng endpoint. Bước 4: lấy /openapi.json, kiểm set(paths) chứa ba đường dẫn.",
       "Ba endpoint đúng nội dung (4 điểm). Kiểm bằng TestClient (3 điểm). Kiểm /openapi.json có đủ ba đường dẫn (3 điểm).",
       r'''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
MON = [{"ma": "GT1", "ten": "Giải tích 1"}, {"ma": "DSTT", "ten": "Đại số tuyến tính"}, {"ma": "VL1", "ten": "Vật lý 1"}]


@app.get("/")
def goc():
    return {"ten_app": "bang-diem", "phien_ban": "0.1"}


@app.get("/mon-hoc")
def mon_hoc():
    return MON


@app.get("/suc-khoe")
def suc_khoe():
    return {"ok": True}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/").json() == {"ten_app": "bang-diem", "phien_ban": "0.1"}
    r = c.get("/mon-hoc"); assert r.status_code == 200 and [m["ma"] for m in r.json()] == ["GT1", "DSTT", "VL1"]
    assert c.get("/suc-khoe").json() == {"ok": True}
    paths = set(c.get("/openapi.json").json()["paths"])
    assert {"/", "/mon-hoc", "/suc-khoe"} <= paths, paths
    assert c.get("/khong-co").status_code == 404
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết một script kiểm tra tài liệu: nhận một app FastAPI, đọc /openapi.json và trả về danh sách các cặp (phương thức, đường dẫn) chưa có summary hoặc description. Áp dụng cho app có 4 endpoint, trong đó 2 endpoint có docstring. Mục đích: thấy docstring của hàm trở thành description trong OpenAPI.",
       "Trong openapi.json, paths[đường dẫn][phương thức] là một dict; description lấy từ docstring, summary sinh từ tên hàm.",
       "Bước 1: lấy JSON tài liệu qua TestClient. Bước 2: duyệt hai tầng paths và phương thức. Bước 3: thiếu khoá description thì ghi nhận. Bước 4: với app thử, hai hàm có docstring sẽ không bị báo, hai hàm còn lại bị báo.",
       "Đọc đúng cấu trúc paths (4 điểm). Phân biệt được endpoint có và không có docstring (3 điểm). Kết quả đúng với app thử 4 endpoint (3 điểm).",
       r'''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/doi")
def doi():
    """Danh sách đội đã đăng ký."""
    return []


@app.get("/doi/{ma}")
def mot_doi(ma: str):
    return {"ma": ma}


@app.post("/doi")
def them_doi():
    """Thêm một đội mới."""
    return {"ok": True}


@app.delete("/doi/{ma}")
def xoa_doi(ma: str):
    return {"ok": True}


def thieu_mo_ta(ung_dung):
    tai_lieu = TestClient(ung_dung).get("/openapi.json").json()
    thieu = []
    for duong_dan, cac_pt in tai_lieu["paths"].items():
        for pt, thong_tin in cac_pt.items():
            if not thong_tin.get("description"):
                thieu.append((pt.upper(), duong_dan))
    return sorted(thieu)


if __name__ == "__main__":
    kq = thieu_mo_ta(app)
    assert kq == [("DELETE", "/doi/{ma}"), ("GET", "/doi/{ma}")], kq
    print("OK")
'''),
    ],
    ["Lệnh fastapi dev khác gì chạy máy chủ thật?",
     "Trang /docs lấy thông tin từ đâu?",
     "Vì sao kiểm app bằng TestClient mà không cần bật máy chủ?"]),

lesson("K4", 4, "Path Parameters và Query Parameters", 3.5,
    "Khai báo tham số đường dẫn và tham số truy vấn có kiểu, hiểu cách FastAPI chuyển đổi, kiểm tra và báo lỗi 422.",
    ["Tham số đường dẫn khai báo trong ngoặc nhọn và trong hàm",
     "Kiểu chú thích quyết định chuyển đổi và kiểm tra",
     "Thứ tự khai báo đường dẫn cố định trước đường dẫn có tham số",
     "Enum giới hạn giá trị cho phép",
     "Tham số truy vấn có mặc định là tuỳ chọn, không có là bắt buộc"],
    fa("path-params", "Path Parameters",
       "Toàn bộ trang Path Parameters, rồi trang Query Parameters (link ở phần đọc mở rộng) từ Defaults đến Required query parameters.",
       "Mục Path parameters containing paths chỉ cần biết có tồn tại."),
    [fr("FastAPI Tutorial: Query Parameters", FA + "query-params/", "Toàn bộ trang, 5 mục",
        "Nửa sau của bài này; đọc ngay sau Path Parameters.")],
    [("FastAPI Tutorial: Path Parameters", FA + "path-params/", "Làm lại ví dụ Enum và ví dụ Order matters, mở /docs xem dropdown"),
     ("FastAPI Tutorial: Query Parameters", FA + "query-params/", "Làm lại ví dụ skip và limit, thử bỏ tham số bắt buộc để thấy lỗi 422")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho endpoint GET /sinh-vien/{ma_sv} với ma_sv: int và endpoint GET /sinh-vien/toi khai báo sau nó. (a) Gọi /sinh-vien/toi thì nhận gì, vì sao? (b) Sửa thế nào? (c) Gọi /sinh-vien/12a thì mã trạng thái là bao nhiêu và body có khoá gì?",
       "FastAPI khớp đường dẫn theo thứ tự khai báo. Lỗi kiểm tra dữ liệu trả về 422 với khoá detail.",
       "(a) Nhận 422 vì đường dẫn khớp với /sinh-vien/{ma_sv} trước, và \"toi\" không chuyển được thành int. (b) Khai báo /sinh-vien/toi trước /sinh-vien/{ma_sv}. (c) 422 Unprocessable Entity (một số phiên bản ghi Unprocessable Content), body có khoá detail là list các lỗi, mỗi lỗi có loc, msg, type.",
       "Giải thích đúng nguyên nhân thứ tự (4 điểm). Cách sửa (2 điểm). Mã 422 và cấu trúc detail (4 điểm)."),
    ex("van_dung", "code",
       "Viết API tra cứu bảng điểm: GET /diem/{ma_sv} trả về điểm của sinh viên (ma_sv: int), 404 nếu không có; GET /diem nhận hai tham số truy vấn tuỳ chọn mon (chuỗi) và toi_thieu (float, mặc định 0) để lọc danh sách; GET /xep-loai/{loai} chỉ nhận một trong ba giá trị gioi, kha, trung_binh qua Enum. Kiểm bằng TestClient: lọc đúng, Enum sai trả 422, ma_sv không phải số trả 422.",
       "Dùng class XepLoai(str, Enum). Tham số truy vấn có giá trị mặc định thì không bắt buộc. Trả 404 bằng HTTPException(status_code=404).",
       "Bước 1: dữ liệu mẫu là list dict có ma_sv, mon, diem. Bước 2: /diem/{ma_sv} lọc theo ma_sv, rỗng thì ném HTTPException 404. Bước 3: /diem lọc theo mon nếu có và theo diem >= toi_thieu. Bước 4: Enum ba giá trị, endpoint trả ngưỡng điểm của loại. Bước 5: thử các ca theo đề.",
       "Ba endpoint đúng (4 điểm). Lọc tuỳ chọn hoạt động khi thiếu tham số (2 điểm). Enum và kiểu int gây 422 đúng chỗ (2 điểm). 404 khi không có sinh viên (2 điểm).",
       r'''from enum import Enum
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
DIEM = [{"ma_sv": 1001, "mon": "GT1", "diem": 8.5}, {"ma_sv": 1001, "mon": "VL1", "diem": 6.0},
        {"ma_sv": 1002, "mon": "GT1", "diem": 5.5}]


class XepLoai(str, Enum):
    gioi = "gioi"
    kha = "kha"
    trung_binh = "trung_binh"


NGUONG = {XepLoai.gioi: 8.0, XepLoai.kha: 6.5, XepLoai.trung_binh: 5.0}


@app.get("/diem/{ma_sv}")
def diem_cua(ma_sv: int):
    kq = [d for d in DIEM if d["ma_sv"] == ma_sv]
    if not kq:
        raise HTTPException(status_code=404, detail="không có sinh viên")
    return kq


@app.get("/diem")
def loc_diem(mon: str | None = None, toi_thieu: float = 0):
    return [d for d in DIEM if (mon is None or d["mon"] == mon) and d["diem"] >= toi_thieu]


@app.get("/xep-loai/{loai}")
def xep_loai(loai: XepLoai):
    return {"loai": loai, "tu_diem": NGUONG[loai]}


if __name__ == "__main__":
    c = TestClient(app)
    assert len(c.get("/diem/1001").json()) == 2
    assert c.get("/diem/9999").status_code == 404
    assert c.get("/diem/abc").status_code == 422
    assert len(c.get("/diem").json()) == 3
    assert [d["ma_sv"] for d in c.get("/diem", params={"mon": "GT1", "toi_thieu": 6}).json()] == [1001]
    assert c.get("/xep-loai/gioi").json() == {"loai": "gioi", "tu_diem": 8.0}
    assert c.get("/xep-loai/xuat-sac").status_code == 422
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết endpoint GET /tim nhận tham số truy vấn bắt buộc q (chuỗi) và hai tham số tuỳ chọn trang (int, mặc định 1) và moi_trang (int, mặc định 5). Trả về dict gồm tong (số kết quả khớp), trang, và ket_qua là lát cắt tương ứng từ danh sách 23 tên môn giả lập chứa q (không phân biệt hoa thường). Kiểm: thiếu q thì 422; trang vượt quá thì ket_qua rỗng nhưng vẫn 200; moi_trang là chuỗi thì 422.",
       "Tham số không có mặc định là bắt buộc. Lát cắt trang: bắt đầu tại (trang - 1) * moi_trang.",
       "Bước 1: tạo 23 tên dạng Môn 01 đến Môn 23, xen vài tên có chữ AI. Bước 2: lọc theo q.lower() in ten.lower(). Bước 3: tính lát cắt và trả về. Bước 4: thử bốn ca theo đề, kiểm tổng số và nội dung trang 2.",
       "q bắt buộc (2 điểm). Phân trang đúng cả trang vượt quá (4 điểm). 422 đúng ca (2 điểm). Lọc không phân biệt hoa thường (2 điểm).",
       r'''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
MON = [f"Môn {i:02d}" for i in range(1, 21)] + ["Nhập môn AI", "AI cho dữ liệu", "Đạo đức ai"]


@app.get("/tim")
def tim(q: str, trang: int = 1, moi_trang: int = 5):
    khop = [m for m in MON if q.lower() in m.lower()]
    dau = (trang - 1) * moi_trang
    return {"tong": len(khop), "trang": trang, "ket_qua": khop[dau:dau + moi_trang]}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.get("/tim").status_code == 422
    r = c.get("/tim", params={"q": "môn"}).json()
    assert r["tong"] == 21 and len(r["ket_qua"]) == 5 and r["trang"] == 1
    assert c.get("/tim", params={"q": "môn", "trang": 2, "moi_trang": 10}).json()["ket_qua"][0] == "Môn 11"
    r = c.get("/tim", params={"q": "môn", "trang": 99})
    assert r.status_code == 200 and r.json()["ket_qua"] == []
    assert c.get("/tim", params={"q": "ai"}).json()["tong"] == 3
    assert c.get("/tim", params={"q": "x", "moi_trang": "nhiều"}).status_code == 422
    print("OK")
'''),
    ],
    ["Khi nào một tham số truy vấn là bắt buộc?",
     "Vì sao phải khai báo đường dẫn cố định trước đường dẫn có tham số?",
     "Enum giúp gì cho trang /docs?"]),

lesson("K4", 5, "Request Body với Pydantic", 3.5,
    "Nhận dữ liệu JSON gửi lên bằng mô hình Pydantic, phân biệt tham số đường dẫn, truy vấn và body trong cùng một hàm.",
    ["Khai báo mô hình kế thừa BaseModel với kiểu từng trường",
     "Tham số kiểu mô hình được đọc từ body JSON",
     "Trường có mặc định là tuỳ chọn, trường không có là bắt buộc",
     "Dùng model_dump để lấy dict từ mô hình",
     "Trộn path, query và body trong một hàm theo quy tắc của FastAPI"],
    fa("body", "Request Body", "Toàn bộ trang: từ Import Pydantic's BaseModel đến Request body + path + query parameters. Mục Without Pydantic đọc lướt."),
    [fr("Pydantic docs: Models", "https://docs.pydantic.dev/latest/concepts/models/", "Mục Basic model usage và Model methods and properties",
        "Pydantic là thư viện FastAPI dùng để kiểm dữ liệu; biết model_dump, model_validate để dùng ở các bài sau.")],
    [("FastAPI Tutorial: Request Body", FA + "body/", "Làm lại ví dụ Item và thử gửi JSON thiếu trường bắt buộc trên /docs")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho mô hình Doi(BaseModel) với ten: str, so_thanh_vien: int, truong_nhom: str | None = None, co_mentor: bool = False. Với mỗi body JSON sau, cho biết FastAPI chấp nhận hay trả 422 và giá trị mô hình nhận được: (a) {\"ten\": \"Rồng\", \"so_thanh_vien\": \"4\"}; (b) {\"ten\": \"Rồng\"}; (c) {\"ten\": \"Rồng\", \"so_thanh_vien\": 4, \"co_mentor\": \"yes\"}; (d) {\"ten\": \"Rồng\", \"so_thanh_vien\": 4, \"mau_ao\": \"xanh\"}.",
       "Pydantic ở chế độ mặc định chuyển \"4\" thành 4 nhưng không chuyển \"yes\" thành bool. Trường thừa mặc định bị bỏ qua.",
       "(a) Chấp nhận, so_thanh_vien = 4, truong_nhom = None, co_mentor = False. (b) 422 vì thiếu so_thanh_vien. (c) 422 vì \"yes\" không phải bool hợp lệ (Pydantic chỉ nhận true/false, 1/0 và vài chuỗi như \"true\", \"yes\" không nằm trong đó ở bản 2; nếu không chắc, chạy thử). (d) Chấp nhận, trường mau_ao bị bỏ qua.",
       "Đúng 4 kết luận (6 điểm). Giải thích chuyển kiểu của Pydantic và trường thừa (4 điểm)."),
    ex("van_dung", "code",
       "Viết API đăng ký đội thi: POST /doi nhận body theo mô hình DoiTao (ten: str, so_thanh_vien: int, truong_nhom: str | None = None), lưu vào dict trong bộ nhớ với id tự tăng, trả về 201 và bản ghi kèm id. PUT /doi/{id} nhận body cùng mô hình và tham số truy vấn tuỳ chọn ghi_chu, trả về bản ghi đã thay kèm ghi_chu. Kiểm: tạo hai đội có id 1 và 2; thiếu trường trả 422; PUT đội không có trả 404.",
       "Mã trạng thái mặc định đổi bằng tham số status_code của decorator. Dùng model_dump() để lấy dict rồi thêm id.",
       "Bước 1: mô hình DoiTao. Bước 2: POST với status_code=201, id = len(kho) + 1. Bước 3: PUT kiểm id có trong kho, thay toàn bộ, gắn ghi_chu nếu có. Bước 4: thử theo đề.",
       "Mô hình đúng với trường tuỳ chọn (2 điểm). POST trả 201 và id tự tăng (3 điểm). PUT trộn path, body, query đúng (3 điểm). 422 và 404 đúng ca (2 điểm).",
       r'''from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
KHO: dict[int, dict] = {}


class DoiTao(BaseModel):
    ten: str
    so_thanh_vien: int
    truong_nhom: str | None = None


@app.post("/doi", status_code=201)
def tao_doi(doi: DoiTao):
    ma = len(KHO) + 1
    KHO[ma] = {"id": ma, **doi.model_dump()}
    return KHO[ma]


@app.put("/doi/{ma}")
def thay_doi(ma: int, doi: DoiTao, ghi_chu: str | None = None):
    if ma not in KHO:
        raise HTTPException(status_code=404, detail="không có đội")
    KHO[ma] = {"id": ma, **doi.model_dump()}
    kq = dict(KHO[ma])
    if ghi_chu is not None:
        kq["ghi_chu"] = ghi_chu
    return kq


if __name__ == "__main__":
    c = TestClient(app)
    r = c.post("/doi", json={"ten": "Rồng", "so_thanh_vien": 4})
    assert r.status_code == 201 and r.json() == {"id": 1, "ten": "Rồng", "so_thanh_vien": 4, "truong_nhom": None}
    assert c.post("/doi", json={"ten": "Hổ", "so_thanh_vien": 3, "truong_nhom": "An"}).json()["id"] == 2
    assert c.post("/doi", json={"ten": "Thiếu"}).status_code == 422
    r = c.put("/doi/2", params={"ghi_chu": "đổi tên"}, json={"ten": "Hổ Trắng", "so_thanh_vien": 3})
    assert r.json() == {"id": 2, "ten": "Hổ Trắng", "so_thanh_vien": 3, "truong_nhom": None, "ghi_chu": "đổi tên"}
    assert c.put("/doi/7", json={"ten": "x", "so_thanh_vien": 1}).status_code == 404
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết endpoint POST /diem/tinh nhận body là mô hình BangDiem gồm ten: str và cac_diem: list[float]; trả về trung bình làm tròn 2 chữ số và xếp loại theo ngưỡng 8,0 / 6,5 / 5,0. Thêm kiểm tra bằng field_validator của Pydantic: mọi điểm phải trong đoạn 0 đến 10, list không rỗng; vi phạm thì trả 422 với thông điệp của bạn. Kiểm: body hợp lệ; list rỗng; có điểm 11.",
       "Trong Pydantic 2 dùng @field_validator(\"cac_diem\") trên một classmethod; ném ValueError với thông điệp riêng thì FastAPI đưa thông điệp vào detail của 422.",
       "Bước 1: mô hình với validator kiểm rỗng và khoảng điểm. Bước 2: endpoint tính trung bình bằng sum/len, làm tròn, xếp loại. Bước 3: thử ba ca và kiểm thông điệp lỗi xuất hiện trong detail.",
       "Mô hình với list[float] (2 điểm). Validator ném ValueError đúng hai luật (4 điểm). Tính và xếp loại đúng (2 điểm). Kiểm thông điệp lỗi trong 422 (2 điểm).",
       r'''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, field_validator

app = FastAPI()


class BangDiem(BaseModel):
    ten: str
    cac_diem: list[float]

    @field_validator("cac_diem")
    @classmethod
    def kiem_diem(cls, v):
        if not v:
            raise ValueError("cần ít nhất một điểm")
        if any(not 0 <= d <= 10 for d in v):
            raise ValueError("điểm phải trong đoạn 0 đến 10")
        return v


def xep_loai(tb):
    return "gioi" if tb >= 8 else "kha" if tb >= 6.5 else "trung_binh" if tb >= 5 else "yeu"


@app.post("/diem/tinh")
def tinh(bang: BangDiem):
    tb = round(sum(bang.cac_diem) / len(bang.cac_diem), 2)
    return {"ten": bang.ten, "trung_binh": tb, "xep_loai": xep_loai(tb)}


if __name__ == "__main__":
    c = TestClient(app)
    assert c.post("/diem/tinh", json={"ten": "An", "cac_diem": [8, 7.5, 9]}).json() == {"ten": "An", "trung_binh": 8.17, "xep_loai": "gioi"}
    r = c.post("/diem/tinh", json={"ten": "An", "cac_diem": []})
    assert r.status_code == 422 and "ít nhất một điểm" in r.text
    r = c.post("/diem/tinh", json={"ten": "An", "cac_diem": [11]})
    assert r.status_code == 422 and "0 đến 10" in r.text
    print("OK")
'''),
    ],
    ["FastAPI dựa vào đâu để biết một tham số của hàm đọc từ body?",
     "Trường nào của mô hình là bắt buộc?",
     "Khi body sai kiểu, client nhận mã gì và thông tin gì?"]),
]
