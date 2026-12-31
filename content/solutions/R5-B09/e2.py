import ipaddress
from urllib.parse import urljoin, urlparse
import httpx

CHO_PHEP = {"docs.example.org", "api.example.org"}
DNS_GIA = {"docs.example.org": ["93.184.216.10"], "api.example.org": ["93.184.216.20"], "noi-bo.example.org": ["10.0.0.7"], "lap-lo.example.org": ["93.184.216.30", "127.0.0.1"]}
LOG = []


def phan_giai_va_kiem(url, dns=DNS_GIA):
    u = urlparse(url); host = u.hostname or ""
    if u.scheme != "https":
        return False, "chỉ cho phép https"
    if host not in CHO_PHEP:
        return False, "tên miền ngoài danh sách cho phép"
    for dia_chi in dns.get(host, []):
        ip = ipaddress.ip_address(dia_chi)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            return False, f"tên miền trỏ về địa chỉ không được phép ({dia_chi})"
    return True, "ok"


def tai_an_toan(url, transport, toi_da_byte=10_000, toi_da_chuyen_huong=3, dns=DNS_GIA):
    with httpx.Client(transport=transport, follow_redirects=False, timeout=5) as c:
        for buoc in range(toi_da_chuyen_huong + 1):
            ok, ly_do = phan_giai_va_kiem(url, dns); LOG.append((url, ly_do))
            if not ok:
                return None, ly_do
            r = c.get(url)
            if r.status_code in (301, 302, 303, 307, 308):
                url = urljoin(url, r.headers.get("location", "")); continue
            if len(r.content) > toi_da_byte:
                return None, "phản hồi vượt giới hạn kích thước"
            return r.content, "ok"
    return None, "quá số lần chuyển hướng"


def may_chu(req):
    duong = req.url.path
    if duong == "/chuyen-noi-bo":
        return httpx.Response(302, headers={"location": "https://noi-bo.example.org/admin"})
    if duong == "/chuyen-hop-le":
        return httpx.Response(302, headers={"location": "https://api.example.org/du-lieu"})
    if duong == "/to":
        return httpx.Response(200, content=b"x" * 20_000)
    if duong == "/vong":
        return httpx.Response(302, headers={"location": "https://docs.example.org/vong"})
    return httpx.Response(200, content=b"noi dung hop le")


if __name__ == "__main__":
    t = httpx.MockTransport(may_chu)
    assert tai_an_toan("https://docs.example.org/tai-lieu", t)[0] == b"noi dung hop le"
    assert tai_an_toan("https://docs.example.org/chuyen-hop-le", t)[0] == b"noi dung hop le"
    assert tai_an_toan("http://docs.example.org/", t)[1] == "chỉ cho phép https"
    assert "ngoài danh sách" in tai_an_toan("https://evil.example.net/", t)[1]
    assert phan_giai_va_kiem("https://noi-bo.example.org/", DNS_GIA)[0] is False
    noi_dung, ly_do = tai_an_toan("https://docs.example.org/chuyen-noi-bo", t); assert noi_dung is None and ly_do != "ok"   # chuyển hướng tới host nội bộ bị chặn
    assert phan_giai_va_kiem("https://lap-lo.example.org/", DNS_GIA)[0] is False   # host không trong danh sách
    assert "không được phép" in phan_giai_va_kiem("https://api.example.org/", {**DNS_GIA, "api.example.org": ["93.184.216.20", "127.0.0.1"]})[1]   # DNS rebinding: host hợp lệ trỏ thêm về loopback
    assert tai_an_toan("https://docs.example.org/to", t)[1] == "phản hồi vượt giới hạn kích thước"
    assert tai_an_toan("https://docs.example.org/vong", t)[1] == "quá số lần chuyển hướng"
    print(f"{len(LOG)} lần kiểm đích đã ghi log"); print("OK")
