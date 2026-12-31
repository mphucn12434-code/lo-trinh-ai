import httpx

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
