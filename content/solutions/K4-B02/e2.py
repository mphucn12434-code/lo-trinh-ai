def phan_tich_request(van_ban):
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
